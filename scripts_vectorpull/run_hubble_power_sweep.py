"""Pre-seal shape-channel power sweep on the locked masked Pantheon+ design.

Place in: scripts_vectorpull/run_hubble_power_sweep.py
Config:   configs_vectorpull/hubble_residual.json

Streams ONLY the public Pantheon+ covariance matrix and non-magnitude design
columns in memory (magnitudes strictly masked, zero raw files written to disk),
constructs the locked design basis at fit_fraction = 0.55 (n_F = 806, n_T = 660),
and sweeps synthetic residuals:

    Delta_mu(z) = Delta_mu_0 + beta * g(z) + eps,   eps ~ N(0, C)

where g(z) = log10(1 + z) for `--plant slope` or g(z) = [log10(1 + z)]^2 for
`--plant curvature`.

Supports:
  - `--null-method {joint_gaussian, rotation}`:
      * `joint_gaussian` (default): full joint-Gaussian pipeline simulation
        drawing (y_F, y_T) ~ N(D * gamma_hat_F, C) with fixed CID split
        membership and rerunning the exact fit+score pipeline per replicate.
      * `rotation`: exact two-stage SVD covariance-preserving rotation on F
        with y_T fixed.
  - `--mode {mode_1_constant, mode_2_full}` and `--plant {slope, curvature}`.
  - `--compare-all`: runs all 3 comparison arms (Mode I slope, Mode II slope,
    Mode II curvature) in a single pass and writes a distinct receipt without
    overwriting earlier receipts.
  - `--engine {gls-oracle, pysr}`: exact Frisch-Waugh-Lovell GLS oracle
    benchmark or frozen Vol 17 PySRRegressor symbolic arm.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.stats import beta as beta_dist

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine_vectorpull.covariance_rotation_null import (
    CovarianceRotationNull,
    build_cid_combination_matrix,
    build_design_matrix,
)
from engine_vectorpull.ctt_marginal_scorer import (
    compute_rank_gate,
    generalized_r2_ctt,
    gls_fit_baseline,
    subset_and_factorize_ctt,
)
from engine_vectorpull.planck_baseline import (
    PlanckBaselineConfig,
    omega_m_template,
    verify_baseline_hash,
)
from scripts_vectorpull.fetch_pantheon_plus import (
    _read_bytes_from_url_or_path,
    load_config,
    parse_masked_pantheon_design,
)

DEFAULT_SLOPE_GRID: Tuple[float, ...] = (0.00, 0.02, 0.05, 0.10, 0.15, 0.20, 0.27)
DEFAULT_CURVATURE_GRID: Tuple[float, ...] = (0.00, 0.10, 0.27, 0.50, 1.00, 2.00, 4.00)
PHYSICS_BETA_CEILING: float = 0.05


def exact_binomial_lower_95(k: int, n: int) -> float:
    """One-sided 95% Clopper-Pearson lower bound for k successes in n trials."""
    if n <= 0 or k <= 0:
        return 0.0
    return float(beta_dist.ppf(0.05, k, n - k + 1))


def exact_binomial_upper_95(k: int, n: int) -> float:
    """One-sided 95% Clopper-Pearson upper bound for k successes in n trials."""
    if n <= 0 or k >= n:
        return 1.0
    return float(beta_dist.ppf(0.95, k + 1, n - k))


def prepare_gls_oracle_basis(
    g_F: np.ndarray,
    g_T: np.ndarray,
    D_F: np.ndarray,
    D_T: np.ndarray,
    C_FF: np.ndarray,
) -> Dict[str, Any]:
    """Frisch-Waugh-Lovell fit-only projection of planted feature g onto D_F."""
    L_FF = cholesky(0.5 * (C_FF + C_FF.T), lower=True)
    g_base = gls_fit_baseline(g_F, D_F, C_FF)
    g_F_perp = g_base.y_F_resid
    g_T_perp = g_T - g_base.predict(D_T)

    w_g_perp = solve_triangular(L_FF, g_F_perp, lower=True)
    denom = float(np.dot(w_g_perp, w_g_perp))
    se_F = float(1.0 / np.sqrt(denom)) if denom > 0.0 else float("inf")

    var_orig = float(np.var(g_F))
    var_perp = float(np.var(g_F_perp))
    r2_by_D = float(1.0 - var_perp / var_orig) if var_orig > 0.0 else 0.0
    surviving_rms_frac = float(np.sqrt(max(var_perp, 0.0) / var_orig)) if var_orig > 0.0 else 0.0

    return {
        "L_FF": L_FF,
        "g_F_perp": g_F_perp,
        "g_T_perp": g_T_perp,
        "w_g_perp": w_g_perp,
        "denom": denom,
        "analytic_oracle_se_F": se_F,
        "collinearity_r2_by_D": r2_by_D,
        "surviving_rms_fraction": surviving_rms_frac,
    }


def fit_gls_oracle_unbiased(
    y_F_resid: np.ndarray,
    oracle_basis: Dict[str, Any],
) -> Tuple[np.ndarray, float]:
    """Exact unbiased GLS slope estimate on fit residuals using precomputed FWL basis."""
    w_y = solve_triangular(oracle_basis["L_FF"], y_F_resid, lower=True)
    beta_hat = float(np.dot(oracle_basis["w_g_perp"], w_y) / oracle_basis["denom"])
    resid_pred_T = beta_hat * oracle_basis["g_T_perp"]
    return resid_pred_T, beta_hat


def fit_pysr_model(
    X_F: np.ndarray,
    X_T: np.ndarray,
    y_F_resid: np.ndarray,
    w_F: np.ndarray,
    g_T_perp: np.ndarray,
    knobs: Dict[str, Any],
) -> Tuple[np.ndarray, float, str, bool]:
    """Fit the frozen Vol 17 PySRRegressor arm on fit residuals."""
    from pysr import PySRRegressor

    model = PySRRegressor(
        niterations=int(knobs["niterations"]),
        populations=int(knobs["populations"]),
        maxsize=int(knobs["maxsize"]),
        parsimony=float(knobs["parsimony"]),
        binary_operators=["+", "-", "*", "/"],
        unary_operators=["log", "exp", "sqrt"],
        elementwise_loss="L2DistLoss()",
        random_state=int(knobs["optimizer_seed"]),
        deterministic=True,
        parallelism="serial",
        progress=False,
        verbosity=0,
        temp_equation_file=True,
    )
    model.fit(X_F, y_F_resid, weights=w_F, variable_names=["z_cmb", "log10_1pz", "nuis1", "nuis2"])
    pred_T = np.asarray(model.predict(X_T), dtype=np.float64)
    eq_str = str(model.get_best()["equation"])
    used_nuis = ("nuis1" in eq_str) or ("nuis2" in eq_str)

    if np.all(np.isfinite(pred_T)):
        X_lin = np.column_stack([np.ones_like(g_T_perp), g_T_perp])
        coef, _, _, _ = np.linalg.lstsq(X_lin, pred_T, rcond=None)
        beta_hat = float(coef[1])
    else:
        beta_hat = float("nan")

    return pred_T, beta_hat, eq_str, used_nuis


def evaluate_single_draw(
    engine: str,
    y_F: np.ndarray,
    y_T: np.ndarray,
    D_F: np.ndarray,
    D_T: np.ndarray,
    C_FF: np.ndarray,
    C_TT: np.ndarray,
    oracle_basis: Dict[str, Any],
    X_F_full: np.ndarray,
    X_T_full: np.ndarray,
    w_F: np.ndarray,
    knobs: Dict[str, Any],
    plant_label: str,
) -> Dict[str, Any]:
    """Fit nuisance baseline on F only, fit shape model on residuals, score on C_TT."""
    base = gls_fit_baseline(y_F, D_F, C_FF)
    base_T = base.predict(D_T)

    if engine == "gls-oracle":
        resid_pred_T, beta_hat = fit_gls_oracle_unbiased(base.y_F_resid, oracle_basis)
        eq_str = f"{beta_hat:.5f}*{plant_label}_perp"
        used_nuis = False
    elif engine == "pysr":
        resid_pred_T, beta_hat, eq_str, used_nuis = fit_pysr_model(
            X_F_full, X_T_full, base.y_F_resid, w_F, oracle_basis["g_T_perp"], knobs
        )
    else:
        raise ValueError(f"Unknown engine: {engine}")

    y_pred_T = base_T + resid_pred_T
    sc = generalized_r2_ctt(y_T, y_pred_T, base_T, C_TT)
    return {
        "r2_c_gain": sc["r2_c_gain"],
        "delta_chi2": sc["delta_chi2"],
        "beta_hat": beta_hat,
        "gamma_F": base.gamma_F,
        "equation": eq_str,
        "used_nuisance": used_nuis,
        "model_domain_failure": sc["model_domain_failure"],
    }


def format_markdown_table(
    rows: List[Dict[str, Any]],
    beta_80: Optional[float],
    label: str,
    mode: str,
    plant: str,
    null_method: str,
    collinearity: Dict[str, float],
) -> str:
    """Format the per-beta power sweep summary as a Markdown table."""
    unit = "mag/dex" if plant == "slope" else "mag/dex^2"
    max_b = max(r["beta"] for r in rows) if rows else 0.0
    lines = [
        f"### Arm: `{mode}` | Plant: `{plant}` ({unit}) | Null: `{null_method}`",
        f"- **Collinearity with D:** R^2 = {100.0 * collinearity['collinearity_r2_by_D']:.2f}% | "
        f"Surviving RMS = {100.0 * collinearity['surviving_rms_fraction']:.2f}% | "
        f"Analytic Oracle SE_F = {collinearity['analytic_oracle_se_F']:.4f} {unit}",
        "",
        f"| beta ({unit}) | Detection Rate (b=0) | 95% LB | Median beta_hat | 68% Interval Width | 95% Interval Width | Single-Fit Pos-Gain Rate |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in rows:
        det_str = f"{r['rank_win_count']}/{r['nested_draws']} ({r['detection_rate']:.3f})"
        lines.append(
            f"| {r['beta']:.2f} | {det_str} | {r['detection_rate_95_lb']:.3f} | "
            f"{r['median_beta_hat']:+.4f} | {r['beta_hat_width_68']:.4f} | "
            f"{r['beta_hat_width_95']:.4f} | {r['single_fit_pos_gain_rate']:.3f} |"
        )
    b80_str = f"{beta_80:.2f} {unit}" if beta_80 is not None else f"> {max_b:.2f} {unit} (unreached on grid)"
    lines.append("")
    if plant == "slope":
        lines.append(f"- **Derived beta_80:** {b80_str} (physics ceiling: {PHYSICS_BETA_CEILING:.2f} mag/dex)")
        lines.append(f"- **Non-detection label rule:** `{label}`")
    else:
        lines.append(f"- **Derived beta_2,80:** {b80_str}")
    return "\n".join(lines)


def load_masked_design_context(
    cfg: Dict[str, Any],
    local_dat: Optional[Path] = None,
    local_cov: Optional[Path] = None,
) -> Dict[str, Any]:
    """Verify baseline hash and stream masked Pantheon+ design once in memory."""
    bcfg_dict = cfg["baseline"]
    bcfg = PlanckBaselineConfig(
        h0_km_s_mpc=bcfg_dict["h0_km_s_mpc"],
        omega_m=bcfg_dict["omega_m"],
        omega_l=bcfg_dict["omega_l"],
        c_km_s=bcfg_dict["c_km_s"],
        z_hel_mode=bcfg_dict["z_hel_mode"],
        quad_epsabs=bcfg_dict["quad_epsabs"],
        quad_epsrel=bcfg_dict["quad_epsrel"],
    )
    verify_baseline_hash(bcfg_dict["baseline_sha256"], bcfg)

    ds = cfg["dataset"]
    dat_bytes = _read_bytes_from_url_or_path(ds["data_url"], local_dat)
    cov_bytes = _read_bytes_from_url_or_path(ds["cov_url"], local_cov)
    cids, diag_var, surveys, z_cmb_raw, C_cut, pub_meta = parse_masked_pantheon_design(
        dat_bytes, cov_bytes, cfg
    )

    comb = build_cid_combination_matrix(
        cids=cids,
        diag_variances=diag_var,
        survey_ids=surveys,
        C_raw=C_cut,
        y_raw=None,
    )
    z_cid = comb.A @ z_cmb_raw
    log1pz = np.log10(1.0 + z_cid)
    n_total = len(z_cid)
    om_tmpl = omega_m_template(z_cid, bcfg)

    sp = cfg["split"]
    fit_frac = float(sp["fit_fraction"] if sp["fit_fraction"] is not None else 0.55)
    n_F = int(round(fit_frac * n_total))
    rng_split = np.random.default_rng(int(sp["split_seed"]))
    perm = rng_split.permutation(n_total)
    idx_F, idx_T = perm[:n_F], perm[n_F:]

    C_FF = comb.C[np.ix_(idx_F, idx_F)]
    C_FT = comb.C[np.ix_(idx_F, idx_T)]
    C_TT, _ = subset_and_factorize_ctt(comb.C, idx_T)
    w_F = 1.0 / np.diag(C_FF)

    rng_nuis = np.random.default_rng(int(cfg["features"]["nuisance_seed"]))
    nuis = rng_nuis.standard_normal((n_total, 2))
    X_full = np.column_stack([z_cid, log1pz, nuis])
    L_full = np.linalg.cholesky(comb.C)

    return {
        "comb": comb,
        "pub_meta": pub_meta,
        "z_cid": z_cid,
        "log1pz": log1pz,
        "om_tmpl": om_tmpl,
        "n_total": n_total,
        "fit_frac": fit_frac,
        "n_F": n_F,
        "n_T": n_total - n_F,
        "idx_F": idx_F,
        "idx_T": idx_T,
        "C_FF": C_FF,
        "C_FT": C_FT,
        "C_TT": C_TT,
        "w_F": w_F,
        "X_F_full": X_full[idx_F],
        "X_T_full": X_full[idx_T],
        "L_full": L_full,
    }


def run_single_arm(
    cfg: Dict[str, Any],
    ctx: Dict[str, Any],
    mode: str = "mode_2_full",
    plant: str = "slope",
    null_method: str = "joint_gaussian",
    engine: str = "gls-oracle",
    betas: Optional[Sequence[float]] = None,
    single_fit_draws: Optional[int] = None,
    nested_signal_draws: Optional[int] = None,
    nested_null_draws: Optional[int] = None,
    m_replicates: Optional[int] = None,
    seed: int = 20261229,
) -> Dict[str, Any]:
    """Run one (mode, plant, null_method) sweep arm on the shared masked Pantheon+ context."""
    t0 = time.time()
    n_total = ctx["n_total"]
    idx_F, idx_T = ctx["idx_F"], ctx["idx_T"]
    C_FF, C_FT, C_TT = ctx["C_FF"], ctx["C_FT"], ctx["C_TT"]

    if mode == "mode_1_constant":
        D_full = build_design_matrix("mode_1_constant", n_total)
    elif mode == "mode_2_full":
        D_full = build_design_matrix("mode_2_full", n_total, D_s=ctx["comb"].D_s, omega_m_tmpl=ctx["om_tmpl"])
    else:
        raise ValueError(f"Unknown mode: {mode}")
    D_F, D_T = D_full[idx_F], D_full[idx_T]

    if plant == "slope":
        g_full = ctx["log1pz"]
        plant_label = "log10(1+z)"
        beta_grid = tuple(betas) if betas is not None else DEFAULT_SLOPE_GRID
    elif plant == "curvature":
        g_full = ctx["log1pz"] ** 2
        plant_label = "log10(1+z)^2"
        beta_grid = tuple(betas) if betas is not None else DEFAULT_CURVATURE_GRID
    else:
        raise ValueError(f"Unknown plant: {plant}")

    oracle_basis = prepare_gls_oracle_basis(g_full[idx_F], g_full[idx_T], D_F, D_T, C_FF)

    rn = cfg["rotation_null"]
    rot: Optional[CovarianceRotationNull] = None
    rot_audit: Optional[Dict[str, Any]] = None
    if null_method == "rotation":
        rot = CovarianceRotationNull(
            C_FF=C_FF,
            C_FT=C_FT,
            D_F=D_F,
            design_rank_rtol=rn["design_rank_rtol"],
            cft_rank_rtol=rn["cft_rank_rtol"],
            min_free_dims=rn["min_free_dims"],
        )
        rot_audit = rot.audit_invariances(seed=seed)
        if not rot_audit["invariance_audit_passed"]:
            raise RuntimeError(f"Rotation invariance audit failed for {mode}: {rot_audit}")
    elif null_method != "joint_gaussian":
        raise ValueError(f"Unknown null_method: {null_method}")

    cp = cfg["controls_and_power"]
    dmu0_plant = float(cp["planted_constant_dmu0"])
    n_single = int(single_fit_draws if single_fit_draws is not None else cp["single_fit_draws_per_scenario"])
    n_nest_sig = int(nested_signal_draws if nested_signal_draws is not None else cp["nested_rank_confirmation_signal_draws"])
    n_nest_null = int(nested_null_draws if nested_null_draws is not None else cp["nested_rank_confirmation_null_draws"])
    m_reps = int(m_replicates if m_replicates is not None else rn["m_replicates"])
    knobs = cfg["pysr_knobs"]

    L_full = ctx["L_full"]
    results_per_beta: List[Dict[str, Any]] = []

    for b_idx, beta_val in enumerate(beta_grid):
        beta_f = float(beta_val)
        is_null_case = np.isclose(beta_f, 0.0, atol=1e-12)
        n_nest = n_nest_null if is_null_case else n_nest_sig
        rng_b = np.random.default_rng(seed + 10000 * (b_idx + 1))

        beta_hats: List[float] = []
        single_pos_gain = 0
        nuisance_hits = 0
        rank_wins = 0
        p_values: List[float] = []

        for d in range(n_single):
            eps = L_full @ rng_b.standard_normal(n_total)
            y_syn = dmu0_plant + beta_f * g_full + eps
            y_F, y_T = y_syn[idx_F], y_syn[idx_T]

            ev = evaluate_single_draw(
                engine, y_F, y_T, D_F, D_T, C_FF, C_TT,
                oracle_basis, ctx["X_F_full"], ctx["X_T_full"],
                ctx["w_F"], knobs, plant_label
            )
            if np.isfinite(ev["beta_hat"]):
                beta_hats.append(ev["beta_hat"])
            if ev["r2_c_gain"] > 0.0 and (is_null_case or ev["beta_hat"] > 0.0):
                single_pos_gain += 1
            if ev["used_nuisance"]:
                nuisance_hits += 1

            if d < n_nest:
                null_scores = []
                mu_h0_full = D_full @ ev["gamma_F"]
                for m in range(m_reps):
                    rep_seed = seed + 1000000 * (b_idx + 1) + 1000 * d + m
                    if null_method == "joint_gaussian":
                        rng_rep = np.random.default_rng(rep_seed)
                        y_null = mu_h0_full + L_full @ rng_rep.standard_normal(n_total)
                        y_F_null, y_T_null = y_null[idx_F], y_null[idx_T]
                    else:
                        assert rot is not None
                        y_F_null = rot.generate_replicate(y_F, seed=rep_seed)
                        y_T_null = y_T

                    ev_null = evaluate_single_draw(
                        engine, y_F_null, y_T_null, D_F, D_T, C_FF, C_TT,
                        oracle_basis, ctx["X_F_full"], ctx["X_T_full"],
                        ctx["w_F"], knobs, plant_label
                    )
                    null_scores.append(ev_null["r2_c_gain"])
                rg = compute_rank_gate(ev["r2_c_gain"], null_scores)
                p_values.append(rg["p_value"])
                if rg["strict_win"]:
                    rank_wins += 1

        bh_arr = np.asarray(beta_hats, dtype=np.float64)
        med_bh = float(np.median(bh_arr)) if bh_arr.size > 0 else float("nan")
        q16, q84 = np.percentile(bh_arr, [16.0, 84.0]) if bh_arr.size > 0 else (float("nan"), float("nan"))
        q025, q975 = np.percentile(bh_arr, [2.5, 97.5]) if bh_arr.size > 0 else (float("nan"), float("nan"))

        det_rate = float(rank_wins / n_nest) if n_nest > 0 else 0.0
        row = {
            "beta": beta_f,
            "is_null_case": bool(is_null_case),
            "single_fit_draws": n_single,
            "nested_draws": n_nest,
            "m_replicates": m_reps,
            "rank_win_count": rank_wins,
            "detection_rate": det_rate,
            "detection_rate_95_lb": exact_binomial_lower_95(rank_wins, n_nest),
            "detection_rate_95_ub": exact_binomial_upper_95(rank_wins, n_nest),
            "single_fit_pos_gain_rate": float(single_pos_gain / n_single),
            "nuisance_hit_count": nuisance_hits,
            "median_beta_hat": med_bh,
            "beta_hat_q16": float(q16),
            "beta_hat_q84": float(q84),
            "beta_hat_width_68": float(q84 - q16),
            "beta_hat_q025": float(q025),
            "beta_hat_q975": float(q975),
            "beta_hat_width_95": float(q975 - q025),
            "median_p_value": float(np.median(p_values)) if p_values else float("nan"),
        }
        if is_null_case:
            row["null_subset_note"] = (
                f"Parametric joint-Gaussian bootstrap smoke-test ({n_nest} draws x M={m_reps}); "
                f"nominal gate rate is 1/(M+1) = 1/{m_reps + 1} under H0."
                if null_method == "joint_gaussian"
                else f"Rotation-null smoke-test ({n_nest} draws x M={m_reps}); exact gate rate is 1/{m_reps + 1} under H0."
            )
        results_per_beta.append(row)

    beta_80: Optional[float] = None
    for r in results_per_beta:
        if not r["is_null_case"] and r["detection_rate_95_lb"] >= 0.80:
            beta_80 = r["beta"]
            break

    if plant == "slope" and beta_80 is not None and beta_80 <= PHYSICS_BETA_CEILING:
        label_rule_outcome = "VALID-NULL"
    elif plant == "slope":
        label_rule_outcome = "UNRESOLVED-at-physics-scale"
    else:
        label_rule_outcome = "CURVATURE-REACH-CALIBRATED"

    collinearity_summary = {
        "collinearity_r2_by_D": oracle_basis["collinearity_r2_by_D"],
        "surviving_rms_fraction": oracle_basis["surviving_rms_fraction"],
        "analytic_oracle_se_F": oracle_basis["analytic_oracle_se_F"],
    }
    md_table = format_markdown_table(
        results_per_beta, beta_80, label_rule_outcome, mode, plant, null_method, collinearity_summary
    )

    return {
        "arm_id": f"{mode}__{plant}__{null_method}",
        "mode": mode,
        "plant": plant,
        "plant_formula": plant_label,
        "null_method": null_method,
        "engine": engine,
        "elapsed_seconds": round(time.time() - t0, 2),
        "rotation_invariance_audit": rot_audit,
        "collinearity_diagnostics": collinearity_summary,
        "physics_beta_ceiling": PHYSICS_BETA_CEILING if plant == "slope" else None,
        "beta_80": beta_80,
        "non_detection_label_rule": label_rule_outcome,
        "results_per_beta": results_per_beta,
        "markdown_table": md_table,
    }


def run_power_sweep(
    cfg: Dict[str, Any],
    mode: str = "mode_2_full",
    plant: str = "slope",
    null_method: str = "joint_gaussian",
    compare_all: bool = False,
    engine: str = "gls-oracle",
    betas: Optional[Sequence[float]] = None,
    single_fit_draws: Optional[int] = None,
    nested_signal_draws: Optional[int] = None,
    nested_null_draws: Optional[int] = None,
    m_replicates: Optional[int] = None,
    local_dat: Optional[Path] = None,
    local_cov: Optional[Path] = None,
    prior_receipt_path: Optional[Path] = None,
    seed: int = 20261229,
) -> Dict[str, Any]:
    """Run either a single arm or the full 3-arm comparison sweep."""
    t0 = time.time()
    ctx = load_masked_design_context(cfg, local_dat=local_dat, local_cov=local_cov)

    prior_ref: Optional[Dict[str, Any]] = None
    if prior_receipt_path is not None and prior_receipt_path.exists():
        prior_data = json.loads(prior_receipt_path.read_text(encoding="utf-8"))
        prior_ref = {
            "path": str(prior_receipt_path),
            "receipt_sha256": prior_data.get("receipt_sha256"),
        }

    if compare_all:
        arm_specs = [
            ("mode_1_constant", "slope"),
            ("mode_2_full", "slope"),
            ("mode_2_full", "curvature"),
        ]
        arms = [
            run_single_arm(
                cfg, ctx, mode=m, plant=p, null_method=null_method, engine=engine,
                betas=None,
                single_fit_draws=single_fit_draws,
                nested_signal_draws=nested_signal_draws,
                nested_null_draws=nested_null_draws,
                m_replicates=m_replicates,
                seed=seed,
            )
            for m, p in arm_specs
        ]
        combined_md = "\n\n---\n\n".join(a["markdown_table"] for a in arms)
        receipt: Dict[str, Any] = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "target_id": cfg["target_id"],
            "mode": "preseal_shape_channel_power_sweep_comparison",
            "null_method": null_method,
            "engine": engine,
            "declaration_sealed": bool(cfg.get("declaration_sealed", False)),
            "magnitudes_masked": True,
            "raw_files_saved_to_disk": False,
            "elapsed_seconds": round(time.time() - t0, 2),
            "shared_design": {
                "fit_fraction": ctx["fit_frac"],
                "n_unique_cids": ctx["n_total"],
                "n_F": ctx["n_F"],
                "n_T": ctx["n_T"],
            },
            "public_covariance_meta": ctx["pub_meta"],
            "prior_receipt_reference": prior_ref,
            "arms": arms,
            "markdown_table": combined_md,
        }
    else:
        arm = run_single_arm(
            cfg, ctx, mode=mode, plant=plant, null_method=null_method, engine=engine,
            betas=betas,
            single_fit_draws=single_fit_draws,
            nested_signal_draws=nested_signal_draws,
            nested_null_draws=nested_null_draws,
            m_replicates=m_replicates,
            seed=seed,
        )
        receipt = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "target_id": cfg["target_id"],
            "mode": "preseal_shape_channel_power_sweep",
            "null_method": null_method,
            "engine": engine,
            "declaration_sealed": bool(cfg.get("declaration_sealed", False)),
            "magnitudes_masked": True,
            "raw_files_saved_to_disk": False,
            "elapsed_seconds": round(time.time() - t0, 2),
            "shared_design": {
                "fit_fraction": ctx["fit_frac"],
                "n_unique_cids": ctx["n_total"],
                "n_F": ctx["n_F"],
                "n_T": ctx["n_T"],
            },
            "public_covariance_meta": ctx["pub_meta"],
            "prior_receipt_reference": prior_ref,
            **arm,
        }

    raw_bytes = json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode("utf-8")
    receipt["receipt_sha256"] = hashlib.sha256(raw_bytes).hexdigest()
    return receipt


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Pre-seal shape-channel power sweep on masked Pantheon+ design."
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("configs_vectorpull/hubble_residual.json"),
    )
    parser.add_argument(
        "--receipt",
        type=Path,
        default=None,
        help="Output receipt path (defaults to a distinct filename per null_method so earlier runs are never overwritten).",
    )
    parser.add_argument(
        "--null-method",
        choices=("joint_gaussian", "rotation"),
        default="joint_gaussian",
        help="joint_gaussian (parametric H0 pipeline simulation) or rotation (two-stage SVD).",
    )
    parser.add_argument(
        "--engine",
        choices=("gls-oracle", "pysr"),
        default="gls-oracle",
    )
    parser.add_argument(
        "--mode",
        choices=("mode_1_constant", "mode_2_full"),
        default="mode_2_full",
    )
    parser.add_argument(
        "--plant",
        choices=("slope", "curvature"),
        default="slope",
    )
    parser.add_argument(
        "--compare-all",
        action="store_true",
        help="Run all 3 comparison arms (Mode I slope, Mode II slope, Mode II curvature) in one pass.",
    )
    parser.add_argument(
        "--prior-receipt",
        type=Path,
        default=Path("runs/hubble_power_sweep_comparison_gls-oracle.receipt.json"),
        help="Optional prior receipt to cross-reference without overwriting.",
    )
    parser.add_argument("--betas", type=str, default=None)
    parser.add_argument("--draws", type=int, default=None)
    parser.add_argument("--nested-signal", type=int, default=None)
    parser.add_argument("--nested-null", type=int, default=None)
    parser.add_argument("--m-reps", type=int, default=None)
    parser.add_argument("--local-dat", type=Path, default=None)
    parser.add_argument("--local-cov", type=Path, default=None)
    args = parser.parse_args()

    if args.receipt is None:
        if args.compare_all:
            out_path = Path(f"runs/hubble_power_sweep_comparison_{args.null_method}_{args.engine}.receipt.json")
        else:
            out_path = Path(f"runs/hubble_power_sweep_{args.mode}_{args.plant}_{args.null_method}_{args.engine}.receipt.json")
    else:
        out_path = args.receipt

    beta_override = [float(x.strip()) for x in args.betas.split(",")] if args.betas else None
    cfg = load_config(args.config)
    receipt = run_power_sweep(
        cfg,
        mode=args.mode,
        plant=args.plant,
        null_method=args.null_method,
        compare_all=args.compare_all,
        engine=args.engine,
        betas=beta_override,
        single_fit_draws=args.draws,
        nested_signal_draws=args.nested_signal,
        nested_null_draws=args.nested_null,
        m_replicates=args.m_reps,
        local_dat=args.local_dat,
        local_cov=args.local_cov,
        prior_receipt_path=args.prior_receipt,
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(receipt["markdown_table"])
    print(f"\nReceipt written: {out_path} (sha256: {receipt['receipt_sha256'][:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
