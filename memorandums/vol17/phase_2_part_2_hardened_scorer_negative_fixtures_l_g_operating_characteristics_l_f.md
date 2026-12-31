# Symbolic Recovery Controls (`vol17`) — Phase 2 Part 2: Hardened Scorer (`L-G`), Null Engine (`L-E`), & Operating Characteristics (`L-F`)

**Hard Rule Maintained:** Zero live PySR scoring on `C1`–`C4`. The DOI wall stays closed (`doi_sealed: false`).  
Everything below runs strictly on **isolated synthetic fixtures** (`L-F`) and **negative-fixture refusal tests** (`L-G`), leaving all four sealed science/control lakes completely untouched.

---

## 1. Hardened PySR Arbiter: `engine_vectorpull\symbolic_collapse_pysr.py`

Replaces `engine_vectorpull\symbolic_collapse_pysr.py` with:
* **Strict toolchain version enforcement** (`verify_toolchain_pin`): rejects any mismatch against `pinned_toolchain` in config (not just unrecorded versions).
* **Read-only artifact scorer** (`score_sealed_artifact_readonly`): loads the frozen model state from disk, verifies its SHA-256 against `H_pre` *before* evaluating on holdout (catching $A \to B \to A$ or substituted artifacts), evaluates via compiled `sympy` expression, logs the load path and hash, and verifies `H_post == H_pre`.
* **Deterministic symbolic acceptance parser** (`analyze_sympy_expression`): inspects the selected `sympy` expression to detect any nuisance variable (`nuis_1`, `nuis_2`), verify affine form vs. extra decorations, and extract exact linear slopes.

```python
# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""PySR (SymbolicRegression.jl) Scored Arbiter for Vector Pull Symbolic Controls.

Hardened guarantees:
  1. Strict toolchain version enforcement: compares live pysr, juliacall, Julia,
     and SymbolicRegression.jl versions against the config's pinned_toolchain
     and aborts on any mismatch.
  2. Read-only artifact scorer: serializes the selected Pareto expression to a
     frozen JSON artifact (H_pre), reloads that exact artifact read-only from
     disk, verifies its SHA-256 matches H_pre BEFORE evaluating on holdout,
     logs the read-only load, and verifies H_post == H_pre.
  3. Symbolic acceptance parser: deterministically checks for nuisance-variable
     hallucinations, non-affine decorations, and slope accuracy via sympy.
"""
import hashlib
import json
import os
from datetime import datetime, timezone

import numpy as np
import sympy as sp

from weights_ledger import FreezeProofError, WeightsLedger, canonical_json_bytes, sha256_bytes


class ToolchainMismatchError(RuntimeError):
    """Raised when the live Python/Julia/PySR toolchain does not match the pinned config."""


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

    # Check if expression is affine in all used symbols (all 2nd partial derivatives == 0)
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
) -> dict:
    """Read-only scorer: loads the serialized pre-freeze artifact from disk,
    verifies its SHA-256 equals expected_h_pre BEFORE evaluating on holdout,
    and returns R^2, predictions, and a read-only access log."""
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
    if not np.isfinite(pred).all():
        r2 = float("nan")
    else:
        v = float(np.var(y_h))
        r2 = 0.0 if v == 0.0 else float(1.0 - np.var(y_h - pred) / v)

    return {
        "r2_holdout": round(r2, 6) if np.isfinite(r2) else None,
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
    ledger_dir: str | None = None,
    run_id: str | None = None,
    input_meta: dict | None = None,
) -> dict:
    """Fit PySR on fit fold, freeze to disk (H_pre), reload read-only via
    score_sealed_artifact_readonly to score ONCE on transfer, verify H_post == H_pre,
    and emit WeightsLedger + before/after residual histograms."""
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
    v_fit = float(np.var(y_fit))
    r2_fit = 0.0 if v_fit == 0.0 else float(1.0 - np.var(y_fit - pred_fit) / v_fit)

    if ledger_dir and run_id:
        ledger = WeightsLedger(ledger_dir, run_id)
        h_pre = ledger.record_pre_freeze(pre_state)
        scored = score_sealed_artifact_readonly(
            ledger.pre_path, expected_h_pre=h_pre, X_holdout=X_transfer, y_holdout=y_transfer
        )
        r2_tr = scored["r2_holdout"]
        pred_tr = scored["predictions"]
        h_post = ledger.verify_post_freeze(scored["state_loaded"])

        if np.isfinite(pred_tr).all():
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
            "r2_fit": round(r2_fit, 6),
            "r2_transfer": r2_tr,
            "readonly_scorer_access_log": scored["access_log"],
        })
        ledger_path = ledger.write_ledger(meta)
        return {
            "backend": "pysr_scored_arbiter",
            "equation": pre_state["equation"],
            "sympy_expr": pre_state["sympy_expr"],
            "complexity": pre_state["complexity"],
            "r2_fit": round(r2_fit, 6),
            "r2_transfer": r2_tr,
            "H_pre_sha256": h_pre,
            "H_post_sha256": h_post,
            "freeze_proof_ok": bool(h_pre == h_post),
            "readonly_scorer_access_log": scored["access_log"],
            "weights_ledger_path": ledger_path,
        }

    # Lightweight path for synthetic operating-characteristics benchmarks (no disk ledger)
    pred_tr = _eval_sympy_on_matrix(pre_state["sympy_expr"], feature_names, X_transfer)
    v_tr = float(np.var(y_transfer))
    r2_tr = None if not np.isfinite(pred_tr).all() else (0.0 if v_tr == 0.0 else round(float(1.0 - np.var(y_transfer - pred_tr) / v_tr), 6))
    return {
        "backend": "pysr_scored_arbiter",
        "equation": pre_state["equation"],
        "sympy_expr": pre_state["sympy_expr"],
        "complexity": pre_state["complexity"],
        "r2_fit": round(r2_fit, 6),
        "r2_transfer": r2_tr,
        "H_pre_sha256": None,
        "H_post_sha256": None,
        "freeze_proof_ok": None,
        "weights_ledger_path": None,
    }
```

---

## 2. Hardened Score-Once Harness & Negative Fixtures (`L-E`, `L-G`): `scripts_vectorpull\run_symbolic_controls.py`

Save as `scripts_vectorpull\run_symbolic_controls.py`. Implements:
* **Atomic single-use run-ID lock** (`os.O_CREAT | os.O_EXCL`) claimed *before* any holdout read, recording attempt timestamp, PID, and strict crash policy (`NO_SECOND_LOOK_AFTER_HOLDOUT_ACCESS`).
* **Per-lake frozen null algorithms** (`L-E`):
  * **C1 & C2:** `permute_rows_within_fit_only` (independent stars / galaxies, strictly inside `fit`).
  * **C3:** `permute_whole_group_vectors_within_equal_size_strata_fit_only` (groups planets by `hostname`, permutes whole response vectors across hosts of identical planet multiplicity within `fit` only; single-host strata stay unpermuted or fall back to host-order block permutation).
  * **C4:** `permute_galaxy_blocks_within_fit_only` (randomly permutes the order of the 55 fit galaxies, concatenates their intact radial `y` blocks, and maps onto the unpermuted `X` rows — preserving within-galaxy autocorrelation and exact marginal distribution strictly inside `fit`).
* **Separate null-abstention reporting:** counts how many of the 100 null fixtures pass the same acceptance pipeline (clean recovery with no nuisance hallucination).
* **`--run-negative-fixtures`:** Executes all **5 refusal tests** (false `doi_sealed`, tampered lake CSV, substituted frozen model artifact, duplicate single-use run-ID invocation, and toolchain version mismatch) and writes `runs/symbolic_control_negative_fixtures.receipt.json`.

```python
#!/usr/bin/env python3
# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""
Score-once symbolic-regression control harness (C1-C4) with:
  - DOI seal wall (hard block until doi_sealed == true and doi_record populated)
  - Atomic single-use run-ID lock claimed BEFORE any holdout access
  - Pinned toolchain version enforcement
  - Read-only artifact scorer with SHA-256 verification before evaluation
  - Per-lake exchangeable-unit null permutation algorithms (reps=100, p=(1+b)/101)
  - Separate null-abstention rate reporting
  - Five negative-fixture refusal tests (--run-negative-fixtures)

    python scripts_vectorpull/run_symbolic_controls.py --run-negative-fixtures
    python scripts_vectorpull/run_symbolic_controls.py --control C1_Cepheid_Leavitt_Control
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
import uuid
from datetime import datetime, timezone

import numpy as np
import pandas as pd

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(REPO, "engine_vectorpull"))

from config_loader import Config, ConfigError                   # noqa: E402
from run_pipeline_vectorpull import verify_sealed               # noqa: E402
from symbolic_collapse_pysr import (                            # noqa: E402
    ToolchainMismatchError,
    analyze_sympy_expression,
    fit_freeze_and_score,
    fit_pysr,
    get_toolchain_pin,
    score_sealed_artifact_readonly,
    verify_toolchain_pin,
)
from weights_ledger import FreezeProofError, WeightsLedger      # noqa: E402

DEFAULT_CFG = os.path.join(REPO, "configs_vectorpull", "symbolic_recovery_control.json")


class DuplicateRunLockError(RuntimeError):
    """Raised when a single-use control run-ID lock already exists."""


def assert_sealed(cfg: Config):
    gate = cfg.require("run_gate")
    blocking = [k for k, v in gate.items() if not str(k).startswith("_") and v is not True]
    doi = cfg._d.get("doi_record")
    if not doi:
        blocking.append("doi_record")
    if blocking:
        raise ConfigError("SCORED RUN BLOCKED until sealed: " + ", ".join(blocking))
    return True


def claim_single_use_run_lock(lock_path: str, control_name: str, config_sha: str) -> dict:
    """Atomically claim a single-use run-ID lock BEFORE any holdout data is read."""
    os.makedirs(os.path.dirname(lock_path), exist_ok=True)
    record = {
        "run_id": f"{control_name}__{uuid.uuid4().hex[:12]}",
        "control": control_name,
        "claimed_utc": datetime.now(timezone.utc).isoformat(),
        "pid": os.getpid(),
        "config_sha256": config_sha,
        "status": "CLAIMED_IN_PROGRESS",
        "crash_recovery_policy": (
            "If process crashes BEFORE holdout access, archive failed lock with reason and "
            "issue a documented new run_id. If holdout was accessed, NO second look is permitted."
        ),
    }
    try:
        fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError as exc:
        raise DuplicateRunLockError(
            f"DUPLICATE_INVOCATION_BLOCKED: single-use lock already exists at {lock_path}"
        ) from exc
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(record, f, indent=2)
    return record


def permute_fit_targets(df_fit: pd.DataFrame, target_col: str, group_col: str, algo: str, rng: np.random.Generator) -> np.ndarray:
    """Frozen per-lake exchangeable-unit permutation on FIT partition ONLY."""
    y = df_fit[target_col].to_numpy(float).copy()

    if algo == "permute_rows_within_fit_only":
        return rng.permutation(y)

    if algo == "permute_whole_group_vectors_within_equal_size_strata_fit_only":
        # Group row indices by host; stratify hosts by exact planet multiplicity k
        groups = {}
        for idx, g in enumerate(df_fit[group_col].tolist()):
            groups.setdefault(g, []).append(idx)
        strata = {}
        for g, idxs in groups.items():
            strata.setdefault(len(idxs), []).append(idxs)

        y_perm = np.empty_like(y)
        for k, idx_lists in strata.items():
            n_g = len(idx_lists)
            order = rng.permutation(n_g)
            for dst_i, src_i in enumerate(order):
                y_perm[idx_lists[dst_i]] = y[idx_lists[src_i]]
        return y_perm

    if algo == "permute_galaxy_blocks_within_fit_only":
        # Randomly permute galaxy order, concatenate intact galaxy y-blocks, assign to fit rows
        gals = df_fit[group_col].unique().tolist()
        perm_gals = rng.permutation(gals)
        blocks = [df_fit.loc[df_fit[group_col] == g, target_col].to_numpy(float) for g in perm_gals]
        return np.concatenate(blocks)

    raise ConfigError(f"Unknown null_algorithm: {algo}")


def run_negative_fixtures(cfg: Config):
    """Execute all 5 required negative-fixture refusal tests without touching science lakes."""
    results = {}
    tmp_root = tempfile.mkdtemp(prefix="kish_neg_fixtures_")
    try:
        # 1. False doi_sealed refused
        try:
            assert_sealed(cfg)
            results["1_false_doi_sealed"] = {"status": "FAIL_NOT_BLOCKED"}
        except ConfigError as exc:
            results["1_false_doi_sealed"] = {"status": "PASS_REFUSED", "message": str(exc)}

        # 2. Tampered input CSV refused by verify_sealed
        c1_src = os.path.join(REPO, "lakes_vectorpull", "C1_Cepheid_Leavitt_Control", "lake", "sealed")
        c1_copy = os.path.join(tmp_root, "c1_tampered")
        shutil.copytree(c1_src, c1_copy)
        csv_copy = os.path.join(c1_copy, "C1_cepheid_control_lake.csv")
        with open(csv_copy, "ab") as f:
            f.write(b"\n")  # 1-byte tamper
        ok, _, problems = verify_sealed(c1_copy)
        results["2_wrong_or_tampered_input"] = {
            "status": "PASS_REFUSED" if not ok else "FAIL_NOT_BLOCKED",
            "problems": problems,
        }

        # 3. Substituted / mutated frozen model artifact refused by read-only scorer
        wl = WeightsLedger(os.path.join(tmp_root, "ledger"), "NEG_SUB")
        h_pre = wl.record_pre_freeze({
            "backend": "pysr_scored_arbiter",
            "feature_names": ["x0"],
            "sympy_expr": "2.0*x0 + 1.0",
            "equation": "2.0 * x0 + 1.0",
            "complexity": 5,
        })
        # Overwrite frozen artifact on disk with a different expression (A -> B substitution)
        with open(wl.pre_path, "w", encoding="utf-8") as f:
            json.dump({"backend": "pysr_scored_arbiter", "feature_names": ["x0"], "sympy_expr": "9.9*x0"}, f)
        try:
            score_sealed_artifact_readonly(wl.pre_path, h_pre, np.array([[1.0], [2.0]]), np.array([3.0, 5.0]))
            results["3_substituted_model_artifact"] = {"status": "FAIL_NOT_BLOCKED"}
        except FreezeProofError as exc:
            results["3_substituted_model_artifact"] = {"status": "PASS_REFUSED", "message": str(exc)}

        # 4. Duplicate invocation refused by atomic single-use run-ID lock
        lock_file = os.path.join(tmp_root, "C1.run_lock.json")
        claim_single_use_run_lock(lock_file, "C1_TEST", cfg.hash())
        try:
            claim_single_use_run_lock(lock_file, "C1_TEST", cfg.hash())
            results["4_duplicate_invocation"] = {"status": "FAIL_NOT_BLOCKED"}
        except DuplicateRunLockError as exc:
            results["4_duplicate_invocation"] = {"status": "PASS_REFUSED", "message": str(exc)}

        # 5. Toolchain version mismatch refused
        fake_live = dict(cfg.require("pinned_toolchain"))
        fake_live["pysr_version"] = "9.9.9-tampered"
        try:
            verify_toolchain_pin(cfg.require("pinned_toolchain"), live_pin=fake_live)
            results["5_toolchain_version_mismatch"] = {"status": "FAIL_NOT_BLOCKED"}
        except ToolchainMismatchError as exc:
            results["5_toolchain_version_mismatch"] = {"status": "PASS_REFUSED", "message": str(exc)}
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)

    all_pass = all(v["status"] == "PASS_REFUSED" for v in results.values())
    receipt = {
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "config_sha256": cfg.hash(),
        "all_negative_fixtures_passed": all_pass,
        "fixtures": results,
    }
    out_path = os.path.join(REPO, "runs", "symbolic_control_negative_fixtures.receipt.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)

    print("=" * 78)
    print("NEGATIVE-FIXTURE REFUSAL RECEIPT (L-G)")
    print("=" * 78)
    for k, v in results.items():
        print(f"  {k:32s} : {v['status']}")
    print(f"  ALL 5 PASSED                     : {all_pass}")
    print(f"  Receipt saved -> runs/symbolic_control_negative_fixtures.receipt.json")
    print("=" * 78)
    if not all_pass:
        raise SystemExit(1)


def run_control(cfg: Config, ctrl_name: str):
    assert_sealed(cfg)
    tc = verify_toolchain_pin(cfg.require("pinned_toolchain"))
    knobs = cfg.require("pysr_knobs")
    ctrl_cfg = cfg.require(f"controls.{ctrl_name}")
    n_reps = int(cfg.require("scramble_null.reps"))
    opt_seed = int(cfg.require("seed_schedule.optimizer_seed"))
    perm_seed_base = int(cfg.require("seed_schedule.permutation_seed_base"))
    null_opt_seed_base = int(cfg.require("seed_schedule.null_optimizer_seed_base"))

    out_dir = os.path.join(REPO, "runs", "symbolic_controls")
    lock_path = os.path.join(out_dir, f"{ctrl_name}.run_lock.json")
    lock_rec = claim_single_use_run_lock(lock_path, ctrl_name, cfg.hash())

    sealed_dir = os.path.join(REPO, ctrl_cfg["probe_dir"], "lake", "sealed")
    ok, root, problems = verify_sealed(sealed_dir)
    if not ok:
        raise SystemExit(f"ABORT_UNSEALED ({ctrl_name}): {problems}")

    csv_path = os.path.join(sealed_dir, ctrl_cfg["csv_file"])
    csv_sha = hashlib.sha256(open(csv_path, "rb").read()).hexdigest()
    df = pd.read_csv(csv_path)

    role_col = ctrl_cfg["role_col"]
    df_fit = df[df[role_col] == "fit"].reset_index(drop=True)
    df_tr = df[df[role_col] == "transfer"].reset_index(drop=True)

    feats = list(ctrl_cfg["features_X"])
    tgt = str(ctrl_cfg["target_y"])
    X_fit, y_fit = df_fit[feats].to_numpy(float), df_fit[tgt].to_numpy(float)
    X_tr, y_tr = df_tr[feats].to_numpy(float), df_tr[tgt].to_numpy(float)

    res = fit_freeze_and_score(
        X_fit, y_fit, X_tr, y_tr,
        feature_names=feats,
        knobs=knobs,
        seed=opt_seed,
        ledger_dir=out_dir,
        run_id=lock_rec["run_id"],
        input_meta={
            "control": ctrl_name,
            "doi_record": cfg._d["doi_record"],
            "config_sha256": cfg.hash(),
            "lake_root_digest": root,
            "csv_sha256": csv_sha,
            "toolchain": tc,
        },
    )

    real_analysis = analyze_sympy_expression(
        res["sympy_expr"],
        feature_names=feats,
        expected_active=ctrl_cfg["expected_active_features"],
        nuisance_features=ctrl_cfg["nuisance_features"],
        reference_slopes=ctrl_cfg["reference_slopes"],
        slope_abs_tolerance=ctrl_cfg["slope_abs_tolerance"],
    )

    # Full-capacity exchangeable-unit null (distinct permutation & optimizer seeds)
    null_r2 = []
    null_false_recoveries = 0
    v_tr = float(np.var(y_tr))
    for rep in range(n_reps):
        rng_p = np.random.default_rng(perm_seed_base + rep)
        y_perm = permute_fit_targets(df_fit, tgt, ctrl_cfg["group_col"], ctrl_cfg["null_algorithm"], rng_p)
        m_null = fit_pysr(X_fit, y_perm, knobs=knobs, seed=null_opt_seed_base + rep, feature_names=feats)
        best_n = m_null.get_best()
        sym_n = str(m_null.sympy())
        p_null = np.asarray(m_null.predict(X_tr), dtype=float)
        r2_n = 0.0 if (not np.isfinite(p_null).all() or v_tr == 0.0) else float(1.0 - np.var(y_tr - p_null) / v_tr)
        null_r2.append(r2_n)

        n_ana = analyze_sympy_expression(
            sym_n,
            feature_names=feats,
            expected_active=ctrl_cfg["expected_active_features"],
            nuisance_features=ctrl_cfg["nuisance_features"],
            reference_slopes=ctrl_cfg["reference_slopes"],
            slope_abs_tolerance=ctrl_cfg["slope_abs_tolerance"],
        )
        if n_ana["classification"] == "clean_affine_recovery" and r2_n >= float(ctrl_cfg["r2_transfer_min"]):
            null_false_recoveries += 1

    null_arr = np.asarray(null_r2, dtype=float)
    b_exceed = int(np.sum(null_arr >= float(res["r2_transfer"])))
    p_val = float((1 + b_exceed) / (n_reps + 1))
    top_null = float(np.max(null_arr))

    receipt = {
        "run_id": lock_rec["run_id"],
        "control": ctrl_name,
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "doi_record": cfg._d["doi_record"],
        "config_sha256": cfg.hash(),
        "toolchain": tc,
        "lake_root_digest": root,
        "csv_sha256": csv_sha,
        "counts": {"n_fit": int(len(y_fit)), "n_transfer": int(len(y_tr))},
        "equation": res["equation"],
        "sympy_expr": res["sympy_expr"],
        "complexity": res["complexity"],
        "r2_fit": res["r2_fit"],
        "r2_transfer": res["r2_transfer"],
        "expression_analysis": real_analysis,
        "H_pre_sha256": res["H_pre_sha256"],
        "H_post_sha256": res["H_post_sha256"],
        "freeze_proof_ok": res["freeze_proof_ok"],
        "readonly_scorer_access_log": res["readonly_scorer_access_log"],
        "scramble_null": {
            "algorithm": ctrl_cfg["null_algorithm"],
            "reps": n_reps,
            "b_null_ge_real": b_exceed,
            "p_value": round(p_val, 6),
            "top_null_r2": round(top_null, 6),
            "top_null_margin": round(float(res["r2_transfer"]) - top_null, 6),
            "null_false_recoveries": null_false_recoveries,
            "null_abstention_rate": round(1.0 - (null_false_recoveries / n_reps), 6),
        },
    }
    receipt_path = os.path.join(out_dir, f"{ctrl_name}.receipt.json")
    with open(receipt_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)
    print(f"[SCORED] {ctrl_name} -> {receipt_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=DEFAULT_CFG)
    ap.add_argument("--run-negative-fixtures", action="store_true")
    ap.add_argument("--control", choices=[
        "C1_Cepheid_Leavitt_Control",
        "C2_SPARC_BTFR_TrainOnly",
        "C3_Kepler_Exoplanets",
        "C4_SPARC_Planted_Law",
    ])
    args = ap.parse_args()
    cfg = Config.load(args.config)

    if args.run_negative_fixtures:
        run_negative_fixtures(cfg)
        return
    if not args.control:
        raise SystemExit("Pass --run-negative-fixtures or --control <name>.")
    run_control(cfg, args.control)


if __name__ == "__main__":
    main()
```

---

## 3. Isolated Synthetic Operating-Characteristics Benchmark (`L-F`): `scripts_vectorpull\run_operating_characteristics.py`

Save as `scripts_vectorpull\run_operating_characteristics.py`. Runs **strictly on auto-generated synthetic fixtures** (zero contact with C1–C4 or SPARC), compares the **frozen budget (`niterations=40, populations=15`)** against a **larger diagnostic budget (`niterations=80, populations=25`)** on **paired seeds**, checks the pre-declared minimum clean-recovery rate (`>= 0.75` on affine signal fixtures, `<= 0.05` false acceptance on pure noise), and writes `runs/symbolic_control_operating_characteristics.receipt.json`.

```python
#!/usr/bin/env python3
# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""
Pre-seal operating-characteristics benchmark on ISOLATED synthetic fixtures.
Touches ZERO science/control lakes.

Compares the frozen PySR budget (niterations=40, populations=15) against a
larger diagnostic budget (niterations=80, populations=25) on paired seeds across
five synthetic regimes:
  1. affine_1d_plus_2nuis   : y = -3.35 * x0 - 2.5 + eps  (C1/C2-like)
  2. affine_2d_plus_2nuis   : y = 1.5 * x0 - 0.5 * x1 + 2.5 + eps  (C3-like)
  3. grouped_6d_planted     : y = 0.12 * x3 + eps (correlated 6D + grouped noise, C4-like)
  4. constant_no_signal     : y = 0.0 + eps (pure noise + 2 nuisance cols -> false-acceptance check)
  5. weak_nonlinear_alt     : y = 0.5 * sqrt(x0) + eps + 2 nuisance cols

Pre-declared acceptance thresholds (frozen BEFORE running):
  - Clean recovery rate on affine signal regimes >= 0.75
  - False acceptance rate on constant_no_signal  <= 0.05

    python scripts_vectorpull/run_operating_characteristics.py
"""
import json
import os
import sys
import time
from datetime import datetime, timezone

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(REPO, "engine_vectorpull"))

from config_loader import Config  # noqa: E402
from symbolic_collapse_pysr import (  # noqa: E402
    analyze_sympy_expression,
    fit_freeze_and_score,
    verify_toolchain_pin,
)

DEFAULT_CFG = os.path.join(REPO, "configs_vectorpull", "symbolic_recovery_control.json")
PAIRED_SEEDS = [101, 202, 303, 404]

# Pre-declared thresholds (locked prior to execution)
MIN_AFFINE_CLEAN_RECOVERY_RATE = 0.75
MAX_NO_SIGNAL_FALSE_ACCEPT_RATE = 0.05


def _gen_fixture(regime: str, seed: int):
    rng = np.random.default_rng(seed)
    if regime == "affine_1d_plus_2nuis":
        n_fit, n_tr = 120, 60
        X = np.column_stack([rng.uniform(0.2, 1.8, n_fit + n_tr), rng.normal(0, 1, (n_fit + n_tr, 2))])
        y = -3.35 * X[:, 0] - 2.5 + rng.normal(0, 0.35, n_fit + n_tr)
        return (
            X[:n_fit], y[:n_fit], X[n_fit:], y[n_fit:],
            ["x0", "nuis_1", "nuis_2"], ["x0"], ["nuis_1", "nuis_2"],
            {"x0": -3.35}, 0.25, 0.50,
        )

    if regime == "affine_2d_plus_2nuis":
        n_fit, n_tr = 200, 100
        x0 = rng.uniform(-2.0, 1.0, n_fit + n_tr)
        x1 = 0.06 * x0 + rng.normal(0, 0.18, n_fit + n_tr)
        X = np.column_stack([x0, x1, rng.normal(0, 1, (n_fit + n_tr, 2))])
        y = 1.5 * x0 - 0.5 * x1 + 2.5 + rng.normal(0, 0.04, n_fit + n_tr)
        return (
            X[:n_fit], y[:n_fit], X[n_fit:], y[n_fit:],
            ["x0", "x1", "nuis_1", "nuis_2"], ["x0", "x1"], ["nuis_1", "nuis_2"],
            {"x0": 1.5, "x1": -0.5}, 0.15, 0.85,
        )

    if regime == "grouped_6d_planted":
        # 55 fit groups + 47 transfer groups, 12 rows/group, realistic feature covariance
        n_g_fit, n_g_tr, per_g = 55, 47, 12
        n_tot = (n_g_fit + n_g_tr) * per_g
        z = rng.normal(0, 1, (n_tot, 4))
        cov_l = np.array([[1.0, 0, 0, 0], [-0.4, 0.9, 0, 0], [0.5, -0.3, 0.8, 0], [-0.3, 0.2, -0.3, 0.85]])
        phys = z @ cov_l.T
        phys[:, 3] = np.clip(0.35 + 0.25 * phys[:, 3], 0.0, 1.0)  # gas_fraction-like in [0,1]
        nuis = rng.normal(0, 1, (n_tot, 2))
        X = np.column_stack([phys, nuis])
        # Group-level + point-level noise summing to 0.0457 dex
        grp_noise = np.repeat(rng.normal(0, 0.02, n_g_fit + n_g_tr), per_g)
        pt_noise = rng.normal(0, np.sqrt(0.0457**2 - 0.02**2), n_tot)
        y = 0.12 * X[:, 3] + grp_noise + pt_noise
        cut = n_g_fit * per_g
        return (
            X[:cut], y[:cut], X[cut:], y[cut:],
            ["x0", "x1", "x2", "x3", "nuis_1", "nuis_2"], ["x3"], ["nuis_1", "nuis_2"],
            {"x3": 0.12}, 0.03, 0.10,
        )

    if regime == "constant_no_signal":
        n_fit, n_tr = 120, 60
        X = np.column_stack([rng.uniform(0.2, 2.0, n_fit + n_tr), rng.normal(0, 1, (n_fit + n_tr, 2))])
        y = rng.normal(0, 0.10, n_fit + n_tr)
        return (
            X[:n_fit], y[:n_fit], X[n_fit:], y[n_fit:],
            ["x0", "nuis_1", "nuis_2"], ["x0"], ["nuis_1", "nuis_2"],
            None, None, 0.10,
        )

    if regime == "weak_nonlinear_alt":
        n_fit, n_tr = 150, 75
        x0 = rng.uniform(0.2, 4.0, n_fit + n_tr)
        X = np.column_stack([x0, rng.normal(0, 1, (n_fit + n_tr, 2))])
        y = 0.5 * np.sqrt(x0) + rng.normal(0, 0.05, n_fit + n_tr)
        return (
            X[:n_fit], y[:n_fit], X[n_fit:], y[n_fit:],
            ["x0", "nuis_1", "nuis_2"], ["x0"], ["nuis_1", "nuis_2"],
            None, None, 0.70,
        )

    raise ValueError(regime)


def main():
    t0 = time.time()
    cfg = Config.load(DEFAULT_CFG)
    tc = verify_toolchain_pin(cfg.require("pinned_toolchain"))
    frozen_knobs = dict(cfg.require("pysr_knobs"))
    diag_knobs = dict(frozen_knobs)
    diag_knobs["niterations"] = 80
    diag_knobs["populations"] = 25

    budgets = {
        "frozen_budget_40x15": frozen_knobs,
        "diagnostic_budget_80x25": diag_knobs,
    }
    regimes = [
        "affine_1d_plus_2nuis",
        "affine_2d_plus_2nuis",
        "grouped_6d_planted",
        "constant_no_signal",
        "weak_nonlinear_alt",
    ]

    summary = {}
    for b_name, knobs in budgets.items():
        summary[b_name] = {}
        for reg in regimes:
            trials = []
            for seed in PAIRED_SEEDS:
                Xf, yf, Xt, yt, feats, exp_act, nuis, ref_s, tol, r2_min = _gen_fixture(reg, seed)
                res = fit_freeze_and_score(Xf, yf, Xt, yt, feature_names=feats, knobs=knobs, seed=seed + 1000)
                ana = analyze_sympy_expression(
                    res["sympy_expr"], feats, exp_act, nuis,
                    reference_slopes=ref_s, slope_abs_tolerance=tol,
                )
                r2_t = res["r2_transfer"]
                valid_r2 = r2_t is not None and np.isfinite(r2_t)

                if reg == "constant_no_signal":
                    false_accept = bool(valid_r2 and r2_t >= r2_min and ana["classification"] != "constant_abstention")
                    outcome = "false_acceptance" if false_accept else "clean_abstention"
                elif reg == "weak_nonlinear_alt":
                    clean_nl = bool(valid_r2 and r2_t >= r2_min and not ana["nuisance_used"] and "x0" in ana["used_features"])
                    outcome = "clean_nonlinear_recovery" if clean_nl else ana["classification"]
                else:
                    if not ana["valid"] or not valid_r2:
                        outcome = "invalid_output"
                    elif ana["classification"] == "clean_affine_recovery" and r2_t >= r2_min:
                        outcome = "clean_recovery"
                    else:
                        outcome = ana["classification"]

                trials.append({
                    "seed": seed,
                    "sympy_expr": res["sympy_expr"],
                    "complexity": res["complexity"],
                    "r2_transfer": r2_t,
                    "nuisance_used": ana.get("nuisance_used", []),
                    "outcome": outcome,
                })

            counts = {}
            for tr in trials:
                counts[tr["outcome"]] = counts.get(tr["outcome"], 0) + 1
            summary[b_name][reg] = {"counts": counts, "trials": trials}
            print(f"[{b_name}] {reg:22s} -> {counts}")

    # Evaluate pre-declared gates on frozen budget
    fb = summary["frozen_budget_40x15"]
    n_s = len(PAIRED_SEEDS)
    affine_rates = {
        r: fb[r]["counts"].get("clean_recovery", 0) / n_s
        for r in ("affine_1d_plus_2nuis", "affine_2d_plus_2nuis", "grouped_6d_planted")
    }
    no_sig_fa = fb["constant_no_signal"]["counts"].get("false_acceptance", 0) / n_s
    gate_passed = all(v >= MIN_AFFINE_CLEAN_RECOVERY_RATE for v in affine_rates.values()) and (no_sig_fa <= MAX_NO_SIGNAL_FALSE_ACCEPT_RATE)

    receipt = {
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "config_sha256": cfg.hash(),
        "toolchain": tc,
        "paired_seeds": PAIRED_SEEDS,
        "pre_declared_gates": {
            "min_affine_clean_recovery_rate": MIN_AFFINE_CLEAN_RECOVERY_RATE,
            "max_no_signal_false_accept_rate": MAX_NO_SIGNAL_FALSE_ACCEPT_RATE,
        },
        "frozen_budget_rates": {
            **affine_rates,
            "constant_no_signal_false_accept_rate": no_sig_fa,
        },
        "operating_characteristics_gate_passed": gate_passed,
        "results": summary,
    }
    out_path = os.path.join(REPO, "runs", "symbolic_control_operating_characteristics.receipt.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)

    print("=" * 78)
    print("OPERATING CHARACTERISTICS SUMMARY (ISOLATED SYNTHETIC FIXTURES — L-F)")
    print("=" * 78)
    print(f"  Frozen budget rates : {receipt['frozen_budget_rates']}")
    print(f"  Gate PASSED         : {gate_passed}  (elapsed {receipt['elapsed_sec']}s)")
    print(f"  Receipt saved -> runs/symbolic_control_operating_characteristics.receipt.json")
    print("=" * 78)


if __name__ == "__main__":
    main()
```

---

## 4. Run Commands (Pre-Seal Only — Zero Science Lake Scoring)

Run both from `C:\Users\timot\Downloads\Science\src\Unification\vol17`:

```powershell
# 1. Run all 5 negative-fixture refusal tests (L-G) — ~5 seconds
python scripts_vectorpull\run_symbolic_controls.py --run-negative-fixtures

# 2. Run isolated synthetic operating-characteristics benchmark (L-F) — ~2–4 minutes
python scripts_vectorpull\run_operating_characteristics.py
```

Paste both printed summaries back here—and I'll immediately assemble the complete, engine-verified **L-A through L-H return memo** for Atlas to cut **v0.5**!