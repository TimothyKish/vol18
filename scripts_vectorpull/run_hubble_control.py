"""Pre-seal synthetic proxy control & self-test harness for hubble_residual.

Place in: scripts_vectorpull/run_hubble_control.py
Config:   configs_vectorpull/hubble_residual.json

Runs strictly on synthetic proxy designs (zero real Pantheon+ rows touched)
and emits a timestamped JSON receipt verifying:
  1. Frozen Planck-2018 baseline SHA-256 parity.
  2. Unsealed ingestion refusal gate.
  3. Per-CID A-matrix combination & deterministic split planner.
  4. Two-stage SVD rotation null invariance audit (Mode I & Mode II) and
     <2 free-dimension UNRESOLVED guard.
  5. Translation-invariance gate (y -> y + k*1).
  6. Synthetic proxy control battery (planted signal, constant-only, pure-noise)
     with exact one-sided 95% Clopper-Pearson binomial bounds.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np
from scipy.stats import beta as beta_dist

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine_vectorpull.covariance_rotation_null import (
    CovarianceRotationNull,
    InsufficientFreeDimensionsError,
    build_cid_combination_matrix,
    build_design_matrix,
    plan_split_fraction_from_public_covariance,
)
from engine_vectorpull.ctt_marginal_scorer import (
    compute_rank_gate,
    extract_gls_constant_and_x2,
    generalized_r2_ctt,
    gls_fit_baseline,
    run_translation_invariance_gate,
    subset_and_factorize_ctt,
)
from engine_vectorpull.planck_baseline import (
    PlanckBaselineConfig,
    omega_m_template,
    verify_baseline_hash,
)
from scripts_vectorpull.fetch_pantheon_plus import (
    UnsealedDeclarationError,
    check_seal_gate,
    load_config,
)


def exact_binomial_lower_95(k: int, n: int) -> float:
    """One-sided 95% Clopper-Pearson lower bound for k successes in n trials."""
    if k <= 0:
        return 0.0
    return float(beta_dist.ppf(0.05, k, n - k + 1))


def exact_binomial_upper_95(k: int, n: int) -> float:
    """One-sided 95% Clopper-Pearson upper bound for k successes in n trials."""
    if k >= n:
        return 1.0
    return float(beta_dist.ppf(0.95, k + 1, n - k))


def make_synthetic_proxy_lake(
    n_cid: int = 300,
    n_dup: int = 30,
    n_surveys: int = 12,
    n_sys_modes: int = 25,
    seed: int = 20261229,
) -> Dict[str, Any]:
    """Generate a Pantheon+-like synthetic proxy design with dense covariance."""
    rng = np.random.default_rng(seed)
    cids = np.concatenate([np.arange(n_cid), rng.choice(n_cid, size=n_dup, replace=False)])
    n_raw = len(cids)
    surveys = rng.integers(0, n_surveys, size=n_raw)
    z_cid_true = np.sort(rng.uniform(0.012, 1.45, size=n_cid))
    z_raw = z_cid_true[cids]
    diag_var = rng.uniform(0.08, 0.16, size=n_raw) ** 2
    v_sys = rng.normal(0.0, 0.012, size=(n_raw, n_sys_modes))
    C_raw = np.diag(diag_var) + v_sys @ v_sys.T
    return {
        "cids": cids,
        "surveys": surveys,
        "z_raw": z_raw,
        "diag_var": diag_var,
        "C_raw": C_raw,
    }


def fit_linear_shape_proxy(
    x_F: np.ndarray,
    x_T: np.ndarray,
    y_F_resid: np.ndarray,
    w_F: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, float]:
    """Fast weighted linear-in-log10(1+z) proxy estimator for pre-seal bench checks."""
    X_F = np.column_stack([np.ones_like(x_F), x_F])
    X_T = np.column_stack([np.ones_like(x_T), x_T])
    sw = np.sqrt(w_F)
    coef, _, _, _ = np.linalg.lstsq(X_F * sw[:, None], y_F_resid * sw, rcond=None)
    return X_F @ coef, X_T @ coef, float(coef[1])


def run_preseal_suite(
    cfg: Dict[str, Any],
    n_draws: int = 40,
    seed: int = 20261229,
) -> Dict[str, Any]:
    """Execute the full pre-seal verification suite on synthetic proxy data."""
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

    # 1. Confirm refusal gate blocks unsealed ingest
    refusal_gate_verified = False
    if not cfg.get("declaration_sealed", False):
        try:
            check_seal_gate(cfg)
        except UnsealedDeclarationError:
            refusal_gate_verified = True

    # 2. Build synthetic proxy lake & per-CID A-matrix (masked first)
    proxy = make_synthetic_proxy_lake(seed=seed)
    comb = build_cid_combination_matrix(
        cids=proxy["cids"],
        diag_variances=proxy["diag_var"],
        survey_ids=proxy["surveys"],
        C_raw=proxy["C_raw"],
        y_raw=None,
    )
    z_cid = comb.A @ proxy["z_raw"]
    om_tmpl = omega_m_template(z_cid, bcfg)
    D_mode1 = build_design_matrix("mode_1_constant", len(z_cid))
    D_mode2 = build_design_matrix("mode_2_full", len(z_cid), D_s=comb.D_s, omega_m_tmpl=om_tmpl)

    # 3. Deterministic split planner
    sp = cfg["split"]
    rn = cfg["rotation_null"]
    split_plan = plan_split_fraction_from_public_covariance(
        C_full=comb.C,
        D_full=D_mode2,
        candidate_fit_fractions=sp["candidate_fit_fractions"],
        target_free_dim_margin=sp["target_free_dim_margin"],
        design_rank_rtol=rn["design_rank_rtol"],
        cft_rank_rtol=rn["cft_rank_rtol"],
        split_seed=sp["split_seed"],
    )
    frac = split_plan["recommended"]["fit_fraction"]
    n_total = len(z_cid)
    n_F = int(round(frac * n_total))
    rng = np.random.default_rng(sp["split_seed"])
    perm = rng.permutation(n_total)
    idx_F, idx_T = perm[:n_F], perm[n_F:]

    C_FF = comb.C[np.ix_(idx_F, idx_F)]
    C_FT = comb.C[np.ix_(idx_F, idx_T)]
    C_TT, _ = subset_and_factorize_ctt(comb.C, idx_T)

    # 4. Rotation null invariance audits (Mode I & Mode II) + <2 guard
    rot_m1 = CovarianceRotationNull(
        C_FF, C_FT, D_mode1[idx_F],
        design_rank_rtol=rn["design_rank_rtol"],
        cft_rank_rtol=rn["cft_rank_rtol"],
        min_free_dims=rn["min_free_dims"],
    )
    rot_m2 = CovarianceRotationNull(
        C_FF, C_FT, D_mode2[idx_F],
        design_rank_rtol=rn["design_rank_rtol"],
        cft_rank_rtol=rn["cft_rank_rtol"],
        min_free_dims=rn["min_free_dims"],
    )
    audit_m1 = rot_m1.audit_invariances(seed=101)
    audit_m2 = rot_m2.audit_invariances(seed=102)

    rot_tiny = CovarianceRotationNull(C_FF[:4, :4], C_FT[:4, :10], D_mode2[idx_F[:4]], min_free_dims=2)
    guard_blocked = False
    try:
        rot_tiny.generate_replicate(np.zeros(4), seed=1)
    except InsufficientFreeDimensionsError:
        guard_blocked = True

    # 5. Translation-invariance gate
    x_F = np.log10(1.0 + z_cid[idx_F])
    x_T = np.log10(1.0 + z_cid[idx_T])
    w_F = 1.0 / np.diag(C_FF)

    L_full = np.linalg.cholesky(comb.C)
    y_base_syn = -0.176 + 0.10 * np.log10(1.0 + z_cid) + L_full @ rng.standard_normal(n_total)

    def _resid_model(y_f_res: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        pF, pT, _ = fit_linear_shape_proxy(x_F, x_T, y_f_res, w_F)
        return pF, pT

    ti_gate = run_translation_invariance_gate(
        y_base_syn[idx_F], y_base_syn[idx_T],
        D_mode2[idx_F], D_mode2[idx_T],
        C_FF, C_TT,
        _resid_model,
        shifts=cfg["scorer"]["translation_invariance_shifts"],
        atol=cfg["scorer"]["translation_invariance_atol"],
    )

    # 6. Quick synthetic proxy control check (signal vs constant-only vs pure-noise)
    dmu0_plant = cfg["controls_and_power"]["planted_constant_dmu0"]
    beta_plant = cfg["controls_and_power"]["planted_slope_beta"]
    log1pz = np.log10(1.0 + z_cid)

    sig_pos_gain = 0
    const_false_pos = 0
    noise_false_pos = 0
    for d in range(n_draws):
        eps = L_full @ rng.standard_normal(n_total)
        # Signal draw
        y_sig = dmu0_plant + beta_plant * log1pz + eps
        b_sig = gls_fit_baseline(y_sig[idx_F], D_mode1[idx_F], C_FF)
        _, pT_sig, slope_sig = fit_linear_shape_proxy(x_F, x_T, b_sig.y_F_resid, w_F)
        sc_sig = generalized_r2_ctt(y_sig[idx_T], b_sig.predict(D_mode1[idx_T]) + pT_sig, b_sig.predict(D_mode1[idx_T]), C_TT)
        if slope_sig > 0.0 and sc_sig["r2_c_gain"] > 0.0:
            sig_pos_gain += 1

        # Constant-only draw
        y_c = dmu0_plant + eps
        b_c = gls_fit_baseline(y_c[idx_F], D_mode1[idx_F], C_FF)
        _, pT_c, _ = fit_linear_shape_proxy(x_F, x_T, b_c.y_F_resid, w_F)
        sc_c = generalized_r2_ctt(y_c[idx_T], b_c.predict(D_mode1[idx_T]) + pT_c, b_c.predict(D_mode1[idx_T]), C_TT)
        if sc_c["delta_chi2"] > 6.635:  # 1-dof ~99% chi2 proxy threshold
            const_false_pos += 1

        # Pure-noise draw
        y_n = eps
        b_n = gls_fit_baseline(y_n[idx_F], D_mode1[idx_F], C_FF)
        _, pT_n, _ = fit_linear_shape_proxy(x_F, x_T, b_n.y_F_resid, w_F)
        sc_n = generalized_r2_ctt(y_n[idx_T], b_n.predict(D_mode1[idx_T]) + pT_n, b_n.predict(D_mode1[idx_T]), C_TT)
        if sc_n["delta_chi2"] > 6.635:
            noise_false_pos += 1

    # Standalone x2 extractor check on exact planted constant
    anc = cfg["dataset"]["anchor"]
    x2_rec = extract_gls_constant_and_x2(
        np.full(n_total, dmu0_plant), comb.C,
        anchor_name=anc["name"],
        anchor_mb_value=anc["mb_value"],
        anchor_mb_err=anc["mb_err"],
        sample_label="synthetic_proxy_exact_constant",
    )

    all_gates_passed = all([
        refusal_gate_verified or bool(cfg.get("declaration_sealed", False)),
        audit_m1["invariance_audit_passed"],
        audit_m2["invariance_audit_passed"],
        rot_tiny.status == "UNRESOLVED" and guard_blocked,
        ti_gate["translation_invariance_gate_passed"],
    ])

    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "target_id": cfg["target_id"],
        "mode": "preseal_synthetic_proxy_self_test",
        "baseline_sha256_verified": True,
        "refusal_gate_verified": refusal_gate_verified,
        "cid_combination_receipt": comb.receipt,
        "split_plan_recommended": split_plan["recommended"],
        "rotation_audit_mode1": audit_m1,
        "rotation_audit_mode2": audit_m2,
        "insufficient_free_dims_guard": {
            "status": rot_tiny.status,
            "refusal_caught": guard_blocked,
        },
        "translation_invariance_gate": {
            "passed": ti_gate["translation_invariance_gate_passed"],
            "max_shape_diff": ti_gate["max_shape_diff"],
            "max_gain_diff": ti_gate["max_gain_diff"],
        },
        "synthetic_proxy_controls": {
            "n_draws": n_draws,
            "signal_positive_gain_count": sig_pos_gain,
            "signal_binomial_lower_95": exact_binomial_lower_95(sig_pos_gain, n_draws),
            "constant_only_false_pos_count": const_false_pos,
            "constant_only_binomial_upper_95": exact_binomial_upper_95(const_false_pos, n_draws),
            "pure_noise_false_pos_count": noise_false_pos,
            "pure_noise_binomial_upper_95": exact_binomial_upper_95(noise_false_pos, n_draws),
        },
        "x2_extractor_check": x2_rec,
        "all_preseal_gates_passed": all_gates_passed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-seal synthetic proxy control harness.")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("configs_vectorpull/hubble_residual.json"),
        help="Path to hubble_residual.json config.",
    )
    parser.add_argument(
        "--receipt",
        type=Path,
        default=Path("runs/hubble_control_preseal.receipt.json"),
        help="Path to write the JSON receipt.",
    )
    parser.add_argument("--draws", type=int, default=40, help="Number of synthetic proxy draws.")
    args = parser.parse_args()

    cfg = load_config(args.config)
    receipt = run_preseal_suite(cfg, n_draws=args.draws)
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "all_preseal_gates_passed": receipt["all_preseal_gates_passed"],
        "baseline_sha256_verified": receipt["baseline_sha256_verified"],
        "refusal_gate_verified": receipt["refusal_gate_verified"],
        "mode1_invariance_passed": receipt["rotation_audit_mode1"]["invariance_audit_passed"],
        "mode2_invariance_passed": receipt["rotation_audit_mode2"]["invariance_audit_passed"],
        "translation_invariance_passed": receipt["translation_invariance_gate"]["passed"],
        "receipt_written": str(args.receipt),
    }, indent=2))
    return 0 if receipt["all_preseal_gates_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
