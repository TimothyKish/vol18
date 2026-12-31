# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""PySR (SymbolicRegression.jl) Scored Arbiter for Vector Pull Symbolic Controls.

Hardened guarantees:
  1. Strict toolchain version enforcement: compares live pysr, juliacall, Julia,
     and SymbolicRegression.jl versions against the config's pinned_toolchain
     and aborts on any mismatch.
  2. Group-weighted predictive R^2 (w_i = 1 / n_g(i) used identically in the
     weighted mean and both sums). Model-domain failures (NaN/Inf predictions)
     return -inf so they rank last and are never discarded.
  3. Read-only artifact scorer: serializes the selected Pareto expression to a
     frozen JSON artifact (H_pre), reloads that exact artifact read-only from
     disk, verifies its SHA-256 matches H_pre BEFORE evaluating on holdout,
     logs the read-only load, and verifies H_post == H_pre.
  4. Symbolic acceptance parser: deterministically checks for nuisance-variable
     hallucinations, non-affine decorations, and slope accuracy via sympy.
"""
import json
import os
from collections import Counter
from datetime import datetime, timezone

import numpy as np
import sympy as sp

from weights_ledger import FreezeProofError, WeightsLedger, sha256_bytes


class ToolchainMismatchError(RuntimeError):
    """Raised when the live Python/Julia/PySR toolchain does not match the pinned config."""


def group_inverse_weights(groups) -> np.ndarray:
    """Return w_i = 1 / n_g(i) for each observation i belonging to group g(i)."""
    g_list = list(groups)
    counts = Counter(g_list)
    return np.asarray([1.0 / float(counts[g]) for g in g_list], dtype=float)


def weighted_r2(y_true, y_pred, weights=None) -> tuple[float, bool]:
    """Compute group-weighted predictive R^2 using weights w_i identically in the
    weighted mean and both numerator/denominator sums.

    Returns (r2_value, is_domain_failure). On any non-finite prediction (e.g.
    log of negative or division by zero), returns (-inf, True) so the model
    ranks last rather than being discarded.
    """
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    if p.shape != y.shape or not np.isfinite(p).all():
        return float("-inf"), True
    if weights is None:
        w = np.ones_like(y, dtype=float)
    else:
        w = np.asarray(weights, dtype=float)
    w_sum = float(np.sum(w))
    if w_sum <= 0.0:
        raise ValueError("weights must sum to a positive value")
    y_bar = float(np.sum(w * y) / w_sum)
    ss_tot = float(np.sum(w * ((y - y_bar) ** 2)))
    ss_res = float(np.sum(w * ((y - p) ** 2)))
    if ss_tot <= 0.0:
        return 0.0, False
    return float(1.0 - (ss_res / ss_tot)), False


def get_toolchain_pin() -> dict:
    import pysr
    import juliacall

    jl = juliacall.Main
    return {
        "pysr_version": str(pysr.__version__),
        "juliacall_version": str(juliacall.__version__),
        "julia_version": str(jl.seval("string(VERSION)")),
        "symbolic_regression_jl_version": str(jl.seval(
            'using Pkg; string([p.version for p in values(Pkg.dependencies()) if p.name == "SymbolicRegression"][1])'
        )),
    }


def verify_toolchain_pin(expected_pin: dict, live_pin: dict | None = None) -> dict:
    """Abort if any live toolchain version differs from the config's pinned versions."""
    live = live_pin if live_pin is not None else get_toolchain_pin()
    mismatches = []
    for k, exp_v in expected_pin.items():
        if str(k).startswith("_"):
            continue
        got_v = live.get(k)
        if str(got_v) != str(exp_v):
            mismatches.append(f"{k}: expected={exp_v!r}, live={got_v!r}")
    if mismatches:
        raise ToolchainMismatchError(
            "TOOLCHAIN_VERSION_MISMATCH: " + "; ".join(mismatches)
        )
    return live


def _serialize_pysr_best(model, feature_names: list[str], knobs: dict, seed: int) -> dict:
    best = model.get_best()
    sym = model.sympy()
    return {
        "backend": "pysr_scored_arbiter",
        "feature_names": list(feature_names),
        "equation": str(best["equation"]),
        "sympy_expr": str(sym),
        "complexity": int(best["complexity"]),
        "loss": float(best["loss"]),
        "score": float(best["score"]) if "score" in best else None,
        "seed": int(seed),
        "knobs": dict(knobs),
    }


def fit_pysr(X, y, knobs: dict, seed: int = 0, feature_names: list[str] | None = None):
    from pysr import PySRRegressor

    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    if X.ndim == 1:
        X = X[:, None]

    model = PySRRegressor(
        binary_operators=list(knobs["binary_operators"]),
        unary_operators=list(knobs["unary_operators"]),
        niterations=int(knobs["niterations"]),
        populations=int(knobs["populations"]),
        population_size=int(knobs["population_size"]),
        ncycles_per_iteration=int(knobs["ncycles_per_iteration"]),
        maxsize=int(knobs["maxsize"]),
        maxdepth=knobs["maxdepth"],
        parsimony=float(knobs["parsimony"]),
        complexity_of_operators=knobs.get("complexity_of_operators"),
        elementwise_loss=str(knobs["elementwise_loss"]),
        model_selection=str(knobs["model_selection"]),
        select_k_features=knobs["select_k_features"],
        deterministic=bool(knobs["deterministic"]),
        parallelism=str(knobs["parallelism"]),
        random_state=int(seed),
        temp_equation_file=True,
        delete_tempfiles=True,
        progress=False,
        verbosity=0,
    )
    if feature_names is not None:
        model.fit(X, y, variable_names=list(feature_names))
    else:
        model.fit(X, y)
    return model


def _eval_sympy_on_matrix(sympy_str: str, feature_names: list[str], X: np.ndarray) -> np.ndarray:
    """Deterministically evaluate a serialized sympy expression on feature matrix X."""
    sym_map = {name: sp.Symbol(name) for name in feature_names}
    expr = sp.sympify(sympy_str, locals=sym_map)
    fn = sp.lambdify([sym_map[n] for n in feature_names], expr, modules="numpy")
    cols = [X[:, i] for i in range(X.shape[1])]
    with np.errstate(all="ignore"):
        pred = fn(*cols)
    if np.ndim(pred) == 0:
        pred = np.full(X.shape[0], float(pred), dtype=float)
    return np.asarray(pred, dtype=float)


def analyze_sympy_expression(
    sympy_str: str,
    feature_names: list[str],
    expected_active: list[str],
    nuisance_features: list[str],
    reference_slopes: dict[str, float] | None = None,
    slope_abs_tolerance: float | None = None,
) -> dict:
    """Deterministically classify a symbolic expression as clean affine recovery,
    decorated/nuisance hallucination, constant/abstention, or invalid."""
    sym_map = {name: sp.Symbol(name) for name in feature_names}
    try:
        expr = sp.simplify(sp.sympify(sympy_str, locals=sym_map))
    except Exception as exc:
        return {"valid": False, "error": str(exc), "classification": "invalid"}

    used_names = sorted(str(s) for s in expr.free_symbols)
    nuisance_used = sorted(n for n in used_names if n in set(nuisance_features))
    unexpected_used = sorted(n for n in used_names if n not in set(expected_active))
    missing_expected = sorted(n for n in expected_active if n not in set(used_names))

    is_affine = True
    slopes = {}
    for name in feature_names:
        s = sym_map[name]
        d1 = sp.simplify(sp.diff(expr, s))
        if d1.free_symbols:
            is_affine = False
        else:
            try:
                slopes[name] = float(d1.evalf())
            except Exception:
                is_affine = False

    slopes_within_tol = None
    if reference_slopes is not None and slope_abs_tolerance is not None:
        if is_affine and not missing_expected:
            slopes_within_tol = all(
                abs(slopes.get(k, float("nan")) - float(v)) <= float(slope_abs_tolerance)
                for k, v in reference_slopes.items()
            )
        else:
            slopes_within_tol = False

    if len(used_names) == 0:
        classification = "constant_abstention"
    elif nuisance_used:
        classification = "decorated_nuisance_hallucination"
    elif unexpected_used:
        classification = "decorated_extra_feature"
    elif missing_expected:
        classification = "incomplete_missing_active_feature"
    elif not is_affine:
        classification = "decorated_nonlinear"
    elif slopes_within_tol is False:
        classification = "affine_slope_out_of_tolerance"
    else:
        classification = "clean_affine_recovery"

    return {
        "valid": True,
        "simplified_expr": str(expr),
        "used_features": used_names,
        "nuisance_used": nuisance_used,
        "unexpected_used": unexpected_used,
        "missing_expected": missing_expected,
        "is_affine": is_affine,
        "extracted_slopes": {k: round(v, 6) for k, v in slopes.items() if k in used_names},
        "slopes_within_tolerance": slopes_within_tol,
        "classification": classification,
    }


def score_sealed_artifact_readonly(
    artifact_path: str,
    expected_h_pre: str,
    X_holdout: np.ndarray,
    y_holdout: np.ndarray,
    weights_holdout: np.ndarray | None = None,
) -> dict:
    """Read-only scorer: loads the serialized pre-freeze artifact from disk,
    verifies its SHA-256 equals expected_h_pre BEFORE evaluating on holdout,
    and returns group-weighted R^2, predictions, and a read-only access log."""
    if not os.path.isfile(artifact_path):
        raise FreezeProofError(f"READONLY_SCORER_ABORT: artifact missing at {artifact_path}")

    with open(artifact_path, "rb") as f:
        raw_bytes = f.read()
    loaded_sha = sha256_bytes(raw_bytes)
    if loaded_sha != expected_h_pre:
        raise FreezeProofError(
            f"ARTIFACT_SUBSTITUTION_CAUGHT: loaded SHA-256 ({loaded_sha[:16]}) != "
            f"expected H_pre ({expected_h_pre[:16]}) for {artifact_path}"
        )

    state = json.loads(raw_bytes.decode("utf-8"))
    X_h = np.asarray(X_holdout, dtype=float)
    y_h = np.asarray(y_holdout, dtype=float)
    if X_h.ndim == 1:
        X_h = X_h[:, None]

    pred = _eval_sympy_on_matrix(state["sympy_expr"], state["feature_names"], X_h)
    r2_val, domain_fail = weighted_r2(y_h, pred, weights=weights_holdout)

    return {
        "r2_holdout": float("-inf") if domain_fail else round(r2_val, 6),
        "model_domain_failure": domain_fail,
        "predictions": pred,
        "state_loaded": state,
        "access_log": {
            "scored_utc": datetime.now(timezone.utc).isoformat(),
            "artifact_path": os.path.abspath(artifact_path),
            "loaded_sha256": loaded_sha,
            "expected_h_pre_sha256": expected_h_pre,
            "verified_before_eval": True,
        },
    }


def fit_freeze_and_score(
    X_fit,
    y_fit,
    X_transfer,
    y_transfer,
    feature_names: list[str],
    knobs: dict,
    seed: int = 0,
    weights_fit=None,
    weights_transfer=None,
    ledger_dir: str | None = None,
    run_id: str | None = None,
    input_meta: dict | None = None,
) -> dict:
    """Fit PySR on fit fold, freeze to disk (H_pre), reload read-only via
    score_sealed_artifact_readonly to score ONCE on transfer (weighted R^2),
    verify H_post == H_pre, and emit WeightsLedger + residual histograms."""
    X_fit = np.asarray(X_fit, dtype=float)
    y_fit = np.asarray(y_fit, dtype=float)
    X_transfer = np.asarray(X_transfer, dtype=float)
    y_transfer = np.asarray(y_transfer, dtype=float)
    if X_fit.ndim == 1:
        X_fit = X_fit[:, None]
    if X_transfer.ndim == 1:
        X_transfer = X_transfer[:, None]

    model = fit_pysr(X_fit, y_fit, knobs=knobs, seed=seed, feature_names=feature_names)
    pre_state = _serialize_pysr_best(model, feature_names, knobs, seed)

    pred_fit = _eval_sympy_on_matrix(pre_state["sympy_expr"], feature_names, X_fit)
    r2_fit_val, fit_dom_fail = weighted_r2(y_fit, pred_fit, weights=weights_fit)
    r2_fit = float("-inf") if fit_dom_fail else round(r2_fit_val, 6)

    if ledger_dir and run_id:
        ledger = WeightsLedger(ledger_dir, run_id)
        h_pre = ledger.record_pre_freeze(pre_state)
        scored = score_sealed_artifact_readonly(
            ledger.pre_path,
            expected_h_pre=h_pre,
            X_holdout=X_transfer,
            y_holdout=y_transfer,
            weights_holdout=weights_transfer,
        )
        r2_tr = scored["r2_holdout"]
        pred_tr = scored["predictions"]
        h_post = ledger.verify_post_freeze(scored["state_loaded"])

        if not scored["model_domain_failure"]:
            ledger.attach_residual_histograms(
                resid_before=y_transfer - float(np.mean(y_transfer)),
                resid_after=y_transfer - pred_tr,
            )
        meta = dict(input_meta or {})
        meta.update({
            "backend": "pysr_scored_arbiter",
            "equation": pre_state["equation"],
            "sympy_expr": pre_state["sympy_expr"],
            "complexity": pre_state["complexity"],
            "r2_fit": r2_fit,
            "r2_transfer": r2_tr,
            "model_domain_failure": scored["model_domain_failure"],
            "readonly_scorer_access_log": scored["access_log"],
        })
        ledger_path = ledger.write_ledger(meta)
        return {
            "backend": "pysr_scored_arbiter",
            "equation": pre_state["equation"],
            "sympy_expr": pre_state["sympy_expr"],
            "complexity": pre_state["complexity"],
            "r2_fit": r2_fit,
            "r2_transfer": r2_tr,
            "model_domain_failure": scored["model_domain_failure"],
            "H_pre_sha256": h_pre,
            "H_post_sha256": h_post,
            "freeze_proof_ok": bool(h_pre == h_post),
            "readonly_scorer_access_log": scored["access_log"],
            "weights_ledger_path": ledger_path,
        }

    # Lightweight path for isolated synthetic operating-characteristics benchmarks
    pred_tr = _eval_sympy_on_matrix(pre_state["sympy_expr"], feature_names, X_transfer)
    r2_tr_val, tr_dom_fail = weighted_r2(y_transfer, pred_tr, weights=weights_transfer)
    return {
        "backend": "pysr_scored_arbiter",
        "equation": pre_state["equation"],
        "sympy_expr": pre_state["sympy_expr"],
        "complexity": pre_state["complexity"],
        "r2_fit": r2_fit,
        "r2_transfer": None if tr_dom_fail else round(r2_tr_val, 6),
        "model_domain_failure": tr_dom_fail,
        "H_pre_sha256": None,
        "H_post_sha256": None,
        "freeze_proof_ok": None,
        "weights_ledger_path": None,
    }