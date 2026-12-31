"""Comprehensive pre-seal v0.6 diagnostics on the locked masked Pantheon+ design.

Place in: scripts_vectorpull/run_hubble_v06_diagnostics.py
Config:   configs_vectorpull/hubble_residual.json

Reads ONLY public non-magnitude Pantheon+ design columns and covariance in memory
(magnitudes strictly masked, zero raw files written to disk) and produces a single
hash-stamped receipt covering all v0.6 pre-seal engine items:

  Block A · Synthesized analytical checks (direct fit-only rank power, direct
            beta_80, Clopper-Pearson bounds, anchor ratio, frozen-dim fractions).
  Block B · E-1 Nuisance-invariance proof on the full-rank independent basis D
            (constant, every survey direction, dmu/dOmega_m, joint random shift)
            + 300-draw H0 empirical FPR calibration under the invariant zero-mean
            eps* ~ N(0, C) null.
  Block C · E-3 Derived physics ceiling on the real Pantheon+ z-grid over a
            pre-registered (w0, wa) + local-void model grid against Planck-2018.
  Block D · E-4 Exact collinearity recompute (Euclidean, fit-GLS C_FF^-1, and
            full-GLS C^-1) resolving rounding parity (R^2 + surviving^2 == 1).
  Block E · E-6 All-design (N=1466) vs Fit-split (n_F=806) GLS information
            benchmark + full Mode I & Mode II reach summary.
  Block F · E-9 Paired-amplitude-at-fixed-shape sharpness map S(A, ell) on a
            registered smooth localized family normalized after nuisance removal,
            with simultaneous monotonicity check.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
from scipy.integrate import quad
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import brentq
from scipy.stats import beta as beta_dist
from scipy.stats import norm

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine_vectorpull.covariance_rotation_null import (
    build_cid_combination_matrix,
    build_independent_design_matrix,
)
from engine_vectorpull.ctt_marginal_scorer import (
    gls_fit_baseline,
    invariant_transfer_score,
    run_nuisance_invariance_gate,
    subset_and_factorize_ctt,
)
from engine_vectorpull.planck_baseline import (
    PlanckBaselineConfig,
    distance_modulus_planck,
    omega_m_template,
    verify_baseline_hash,
)
from scripts_vectorpull.fetch_pantheon_plus import (
    _read_bytes_from_url_or_path,
    load_config,
    parse_masked_pantheon_design,
)


def exact_binomial_lower_95(k: int, n: int) -> float:
    if n <= 0 or k <= 0:
        return 0.0
    return float(beta_dist.ppf(0.05, k, n - k + 1))


def exact_binomial_upper_95(k: int, n: int) -> float:
    if n <= 0 or k >= n:
        return 1.0
    return float(beta_dist.ppf(0.95, k + 1, n - k))


# ---------------------------------------------------------------------------
# Block A: Synthesized independent analytical checks
# ---------------------------------------------------------------------------
def run_analytical_checks(se_F: float, se_all: float, m_reps: int = 100) -> Dict[str, Any]:
    """Analytical direct fit-only rank power, crossings, and Clopper-Pearson bounds."""
    def _direct_power(b: float, se: float) -> float:
        delta = b / se
        def integrand(t: float) -> float:
            return float((norm.pdf(t - delta) + norm.pdf(t + delta)) * (2.0 * norm.cdf(t) - 1.0) ** m_reps)
        return float(quad(integrand, 0.0, 25.0, epsabs=1e-12)[0])

    p0 = _direct_power(0.0, se_F)
    assert abs(p0 - 1.0 / (m_reps + 1)) < 1e-10, f"Nominal H0 check failed: {p0}"

    fit_grid = {f"{b:.2f}": _direct_power(b, se_F) for b in (0.0, 0.05, 0.15, 0.27, 0.45)}
    direct_b80_F = float(brentq(lambda b: _direct_power(b, se_F) - 0.80, 0.0, 10.0 * se_F))
    direct_b80_all = float(brentq(lambda b: _direct_power(b, se_all) - 0.80, 0.0, 10.0 * se_all))

    # One-sided oracle beta_80 at alpha = 1/(M+1): (z_{1-alpha} + z_{0.80}) * SE
    z_alpha = float(norm.ppf(1.0 - 1.0 / (m_reps + 1)))
    z_80 = float(norm.ppf(0.80))
    oracle_b80_one_sided_F = (z_alpha + z_80) * se_F
    oracle_b80_one_sided_all = (z_alpha + z_80) * se_all

    return {
        "m_replicates": m_reps,
        "nominal_rank_size": 1.0 / (m_reps + 1),
        "se_F": float(se_F),
        "se_all_design": float(se_all),
        "direct_fit_only_rank_power": fit_grid,
        "direct_rank_beta80_fit_split": direct_b80_F,
        "direct_rank_beta80_all_design": direct_b80_all,
        "oracle_beta80_one_sided_alpha_fit_split": oracle_b80_one_sided_F,
        "oracle_beta80_one_sided_all_design": oracle_b80_one_sided_all,
        "clopper_pearson_lower_95_of_25": {
            str(k): exact_binomial_lower_95(k, 25) for k in (23, 24, 25)
        },
        "clopper_pearson_upper_95_0_of_10": exact_binomial_upper_95(0, 10),
        "clopper_pearson_upper_95_0_of_300": exact_binomial_upper_95(0, 300),
        "n_zero_events_for_ub": {
            "0.05": int(math.ceil(math.log(0.05) / math.log(1.0 - 0.05))),
            "0.01": int(math.ceil(math.log(0.05) / math.log(1.0 - 0.01))),
        },
        "anchor_ratio_10_pow_0p176_div_5": float(10.0 ** (0.176 / 5.0)),
    }


# ---------------------------------------------------------------------------
# Fast batched invariant FWL GLS evaluator (exact parity with single-draw)
# ---------------------------------------------------------------------------
class FastInvariantFWLOracle:
    """Pre-factorized batched nuisance-invariant FWL GLS oracle for rapid H0/H1 sweeps."""

    def __init__(
        self,
        D_F: np.ndarray,
        D_T: np.ndarray,
        C_FF: np.ndarray,
        C_TT: np.ndarray,
        g_F: np.ndarray,
        g_T: np.ndarray,
    ) -> None:
        self.D_F = np.asarray(D_F, dtype=np.float64)
        self.D_T = np.asarray(D_T, dtype=np.float64)
        self.L_FF = cholesky(0.5 * (C_FF + C_FF.T), lower=True)
        self.L_TT = cholesky(0.5 * (C_TT + C_TT.T), lower=True)

        # Whitened design W_D = L_FF^{-1} D_F
        W_D = solve_triangular(self.L_FF, self.D_F, lower=True)
        u, s, vt = np.linalg.svd(W_D, full_matrices=False)
        keep = s > 1e-10 * s[0]
        self.design_rank = int(np.sum(keep))
        # M_gamma_w maps whitened y_F -> gamma_F: (p x n_F)
        self.M_gamma_w = (vt[keep].T / s[keep]) @ u[:, keep].T
        # Precompute L_TT^{-1} D_T (n_T x p)
        self.W_DT = solve_triangular(self.L_TT, self.D_T, lower=True)

        # FWL orthogonalization of g strictly on F
        w_gF = solve_triangular(self.L_FF, np.asarray(g_F, dtype=np.float64), lower=True)
        alpha_g = self.M_gamma_w @ w_gF
        self.g_F_perp = np.asarray(g_F, dtype=np.float64) - self.D_F @ alpha_g
        self.g_T_perp = np.asarray(g_T, dtype=np.float64) - self.D_T @ alpha_g

        self.w_gF_perp = solve_triangular(self.L_FF, self.g_F_perp, lower=True)
        self.denom = float(np.dot(self.w_gF_perp, self.w_gF_perp))
        self.se_F = float(1.0 / np.sqrt(self.denom)) if self.denom > 0.0 else float("inf")
        self.w_gT_perp = solve_triangular(self.L_TT, self.g_T_perp, lower=True)

    def score_batch(self, Y_F: np.ndarray, Y_T: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Compute (S_invariant, beta_hat) for a batch of K draws: Y_F (n_F, K), Y_T (n_T, K)."""
        W_YF = solve_triangular(self.L_FF, Y_F, lower=True)
        Gamma_F = self.M_gamma_w @ W_YF  # (p, K)
        # Whitened fit residuals W_RF = W_YF - W_D @ Gamma_F; beta_hat = w_gF_perp^T W_RF / denom
        # Since w_gF_perp is orthogonal to W_D, w_gF_perp^T W_RF == w_gF_perp^T W_YF
        beta_hat = (self.w_gF_perp @ W_YF) / self.denom  # (K,)

        W_YT = solve_triangular(self.L_TT, Y_T, lower=True)
        W_RT = W_YT - self.W_DT @ Gamma_F  # (n_T, K)
        q_comp = np.sum(W_RT ** 2, axis=0)
        W_mod = W_RT - self.w_gT_perp[:, None] * beta_hat[None, :]
        q_mod = np.sum(W_mod ** 2, axis=0)
        s_inv = 1.0 - (q_mod / q_comp)
        return s_inv, beta_hat


# ---------------------------------------------------------------------------
# Block C: E-3 Derived Physics Ceiling on real Pantheon+ z-grid
# ---------------------------------------------------------------------------
def distance_modulus_w0wa(
    z_cmb: np.ndarray,
    w0: float,
    wa: float,
    cfg: PlanckBaselineConfig,
) -> np.ndarray:
    """Exact flat-w0waCDM distance modulus with Planck-2018 H0, Omega_m."""
    om = cfg.omega_m
    ol = cfg.omega_l
    def inv_E(zp: float) -> float:
        a = 1.0 / (1.0 + zp)
        de = (1.0 + zp) ** (3.0 * (1.0 + w0 + wa)) * math.exp(-3.0 * wa * (1.0 - a))
        return 1.0 / math.sqrt(om * (1.0 + zp) ** 3 + ol * de)

    integrals = np.array(
        [quad(inv_E, 0.0, float(zv), epsabs=1e-11, epsrel=1e-11)[0] for zv in z_cmb],
        dtype=np.float64,
    )
    d_l = (cfg.c_km_s / cfg.h0_km_s_mpc) * (1.0 + z_cmb) * integrals
    return 5.0 * np.log10(d_l) + 25.0


def run_derived_physics_ceiling(
    z_cid: np.ndarray,
    log1pz: np.ndarray,
    C_full: np.ndarray,
    D_m2_full: np.ndarray,
    bcfg: PlanckBaselineConfig,
    model_grid: Sequence[Dict[str, Any]],
) -> Dict[str, Any]:
    """Compute Delta_mu(z) for each pre-registered physics model and fit beta."""
    mu_planck = distance_modulus_planck(z_cid, cfg=bcfg)
    L_full = cholesky(0.5 * (C_full + C_full.T), lower=True)

    # Mode I unweighted and GLS slope projectors
    X_lin = np.column_stack([np.ones_like(log1pz), log1pz])
    W_X = solve_triangular(L_full, X_lin, lower=True)
    # Mode II GLS nuisance projector
    W_D2 = solve_triangular(L_full, D_m2_full, lower=True)
    u2, s2, vt2 = np.linalg.svd(W_D2, full_matrices=False)
    k2 = s2 > 1e-10 * s2[0]
    P2_w = u2[:, k2] @ u2[:, k2].T

    rows = []
    betas_unw = []
    betas_gls = []
    for spec in model_grid:
        if spec["type"] == "w0wa":
            mu_mod = distance_modulus_w0wa(z_cid, float(spec["w0"]), float(spec["wa"]), bcfg)
            dmu = mu_mod - mu_planck
        elif spec["type"] == "smooth_void":
            # Smooth local-void transition: depth_mag at z << z_void, 0 at z >> z_void
            zv = float(spec["z_void"])
            w = float(spec["width"])
            depth = float(spec["depth_mag"])
            dmu = 0.5 * depth * (1.0 - np.tanh((z_cid - zv) / w))
        else:
            raise ValueError(f"Unknown model type: {spec['type']}")

        # Unweighted linear fit in log10(1+z)
        coef_u, _, _, _ = np.linalg.lstsq(X_lin, dmu, rcond=None)
        beta_u = float(coef_u[1])

        # GLS linear fit in log10(1+z)
        w_dmu = solve_triangular(L_full, dmu, lower=True)
        coef_g, _, _, _ = np.linalg.lstsq(W_X, w_dmu, rcond=None)
        beta_g = float(coef_g[1])

        # Mode II orthogonal surviving signal (chi2_orth = ||(I - P_D2) L^{-1} dmu||^2)
        w_orth = w_dmu - P2_w @ w_dmu
        snr_m2_all = float(np.linalg.norm(w_orth))

        betas_unw.append(abs(beta_u))
        betas_gls.append(abs(beta_g))
        rows.append({
            "model": spec["name"],
            "type": spec["type"],
            "beta_unweighted_mag_per_dex": beta_u,
            "beta_gls_mag_per_dex": beta_g,
            "rms_dmu_mag": float(np.std(dmu)),
            "mode2_orthogonal_all_design_snr": snr_m2_all,
        })

    return {
        "n_models": len(rows),
        "band_abs_beta_unweighted": [float(min(betas_unw)), float(max(betas_unw))],
        "band_abs_beta_gls": [float(min(betas_gls)), float(max(betas_gls))],
        "models": rows,
    }


# ---------------------------------------------------------------------------
# Block D: E-4 Exact Collinearity Recompute (Euclidean + GLS metrics)
# ---------------------------------------------------------------------------
def _collinearity_stats(g: np.ndarray, D: np.ndarray, L_cov: Optional[np.ndarray]) -> Dict[str, float]:
    """Compute exact R^2, surviving_rms_fraction, and abs_corr with guaranteed identity."""
    if L_cov is None:
        # Euclidean metric: center relative to D (which always contains constant 1)
        g_c = g - np.mean(g)
        norm_orig = float(np.linalg.norm(g_c))
        coef, _, _, _ = np.linalg.lstsq(D, g, rcond=None)
        resid = g - D @ coef
        norm_res = float(np.linalg.norm(resid))
    else:
        # GLS metric: measure norm orthogonal to constant 1 in C^{-1} metric
        ones = np.ones((len(g), 1), dtype=np.float64)
        w_1 = solve_triangular(L_cov, ones, lower=True)
        w_g = solve_triangular(L_cov, g, lower=True)
        c0 = float(np.dot(w_1[:, 0], w_g) / np.dot(w_1[:, 0], w_1[:, 0]))
        w_g_c = w_g - c0 * w_1[:, 0]
        norm_orig = float(np.linalg.norm(w_g_c))

        w_D = solve_triangular(L_cov, D, lower=True)
        coef, _, _, _ = np.linalg.lstsq(w_D, w_g, rcond=None)
        w_res = w_g - w_D @ coef
        norm_res = float(np.linalg.norm(w_res))

    surv = norm_res / norm_orig if norm_orig > 0.0 else 0.0
    r2 = 1.0 - surv * surv
    return {
        "r2_explained": float(r2),
        "surviving_rms_fraction": float(surv),
        "abs_correlation": float(math.sqrt(max(r2, 0.0))),
        "identity_check_err": float(abs((r2 + surv * surv) - 1.0)),
    }


def run_collinearity_recompute(
    log1pz: np.ndarray,
    D_s: np.ndarray,
    om_tmpl: np.ndarray,
    C_full: np.ndarray,
    idx_F: np.ndarray,
) -> Dict[str, Any]:
    """Step-by-step exact collinearity audit across Euclidean, fit-GLS, and full-GLS metrics."""
    n = len(log1pz)
    L_full = cholesky(0.5 * (C_full + C_full.T), lower=True)
    C_FF = C_full[np.ix_(idx_F, idx_F)]
    L_FF = cholesky(0.5 * (C_FF + C_FF.T), lower=True)

    D_surv, _ = build_independent_design_matrix("mode_2_surveys_only", n, D_s=D_s)
    D_mat, _ = build_independent_design_matrix("mode_2_matter_only", n, omega_m_tmpl=om_tmpl)
    D_full, _ = build_independent_design_matrix("mode_2_full", n, D_s=D_s, omega_m_tmpl=om_tmpl)

    out: Dict[str, Any] = {}
    for feat_name, g in [("log10_1pz", log1pz), ("log10_1pz_sq", log1pz ** 2)]:
        out[feat_name] = {}
        for basis_name, D in [
            ("surveys_only_[1,Ds]", D_surv),
            ("matter_only_[1,Om]", D_mat),
            ("mode_2_full_[1,Ds,Om]", D_full),
        ]:
            out[feat_name][basis_name] = {
                "euclidean_full": _collinearity_stats(g, D, None),
                "gls_fit_split_C_FF": _collinearity_stats(g[idx_F], D[idx_F], L_FF),
                "gls_all_design_C": _collinearity_stats(g, D, L_full),
            }
    return out


# ---------------------------------------------------------------------------
# Block F: E-9 Paired-Amplitude Sharpness Map S(A, ell)
# ---------------------------------------------------------------------------
def run_paired_sharpness_map(
    log1pz: np.ndarray,
    D_F: np.ndarray,
    D_T: np.ndarray,
    C_FF: np.ndarray,
    C_TT: np.ndarray,
    L_full: np.ndarray,
    idx_F: np.ndarray,
    idx_T: np.ndarray,
    sm_cfg: Dict[str, Any],
) -> Dict[str, Any]:
    """Astra's paired-amplitude-at-fixed-shape sharpness map S(A, ell).

    For each scale ell, defines a smooth localized Gaussian in log10(1+z),
    normalizes it to unit GLS norm on F *after* nuisance removal (so amplitude A
    is in exact SE_F units), and evaluates detection rate across adjacent amplitudes
    using PAIRED noise draws so monotonicity is tested directly.
    """
    x0 = float(sm_cfg["center_log10_1pz"])
    ells = [float(e) for e in sm_cfg["scales_ell"]]
    amps = [float(a) for a in sm_cfg["amplitudes_in_se_units"]]
    n_draws = int(sm_cfg["paired_noise_draws"])
    m_reps = int(sm_cfg["m_replicates"])
    seed = int(sm_cfg["seed"])

    n_total = len(log1pz)
    rng = np.random.default_rng(seed)

    # Pre-draw paired signal-noise vectors (n_total, n_draws) and shared H0 replicates
    # (n_total, n_draws, m_reps) -> strictly paired across amplitudes A at fixed ell
    eps_sig = L_full @ rng.standard_normal((n_total, n_draws))
    eps_null = L_full @ rng.standard_normal((n_total, n_draws * m_reps))

    cells = []
    monotone_violations = 0
    for ell in ells:
        g_raw = np.exp(-0.5 * ((log1pz - x0) / ell) ** 2)
        oracle = FastInvariantFWLOracle(D_F, D_T, C_FF, C_TT, g_raw[idx_F], g_raw[idx_T])
        # Normalize template so 1 unit of A == 1 * SE_F (exact unit GLS SNR on F)
        g_norm = g_raw * oracle.se_F
        oracle_norm = FastInvariantFWLOracle(D_F, D_T, C_FF, C_TT, g_norm[idx_F], g_norm[idx_T])

        # Compute H0 null scores once for this shape ell (zero-mean invariant!)
        s_null_flat, _ = oracle_norm.score_batch(eps_null[idx_F], eps_null[idx_T])
        s_null_mat = s_null_flat.reshape((n_draws, m_reps))

        prev_rate = -1.0
        for amp in amps:
            Y_syn = amp * g_norm[:, None] + eps_sig
            s_real, _ = oracle_norm.score_batch(Y_syn[idx_F], Y_syn[idx_T])
            b_counts = np.sum(s_null_mat >= s_real[:, None], axis=1)
            wins = int(np.sum(b_counts == 0))
            rate = float(wins / n_draws)
            if prev_rate >= 0.0 and rate < prev_rate - 1e-12:
                monotone_violations += 1
            prev_rate = rate
            cells.append({
                "ell": ell,
                "amplitude_se_units": amp,
                "wins": wins,
                "n_draws": n_draws,
                "detection_rate": rate,
                "cp_95_lb": exact_binomial_lower_95(wins, n_draws),
                "cp_95_ub": exact_binomial_upper_95(wins, n_draws),
            })

    return {
        "signal_family": sm_cfg["signal_family"],
        "center_log10_1pz": x0,
        "normalization": sm_cfg["normalization"],
        "scales_ell": ells,
        "amplitudes_in_se_units": amps,
        "paired_noise_draws": n_draws,
        "m_replicates": m_reps,
        "monotone_violations_across_paired_amps": monotone_violations,
        "single_boundaried_monotone": bool(monotone_violations == 0),
        "cells": cells,
    }


# ---------------------------------------------------------------------------
# Main orchestrator
# ---------------------------------------------------------------------------
def run_v06_diagnostics(
    cfg: Dict[str, Any],
    h0_draws: int = 300,
    m_reps: int = 100,
    local_dat: Optional[Path] = None,
    local_cov: Optional[Path] = None,
    seed: int = 20261230,
) -> Dict[str, Any]:
    t0 = time.time()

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
        cids=cids, diag_variances=diag_var, survey_ids=surveys, C_raw=C_cut, y_raw=None
    )
    z_cid = comb.A @ z_cmb_raw
    log1pz = np.log10(1.0 + z_cid)
    n_total = len(z_cid)
    om_tmpl = omega_m_template(z_cid, bcfg)

    # Full-rank independent bases (removes A @ 1 = 1 survey redundancy)
    drop_idx = int(cfg.get("null_model", {}).get("drop_reference_survey_idx", 0))
    D_m1, names_m1 = build_independent_design_matrix("mode_1_constant", n_total)
    D_m2, names_m2 = build_independent_design_matrix(
        "mode_2_full", n_total, D_s=comb.D_s, omega_m_tmpl=om_tmpl, drop_survey_idx=drop_idx
    )

    sp = cfg["split"]
    fit_frac = float(sp["fit_fraction"] if sp["fit_fraction"] is not None else 0.55)
    n_F = int(round(fit_frac * n_total))
    rng_split = np.random.default_rng(int(sp["split_seed"]))
    perm = rng_split.permutation(n_total)
    idx_F, idx_T = perm[:n_F], perm[n_F:]

    C_FF = comb.C[np.ix_(idx_F, idx_F)]
    C_TT, L_TT = subset_and_factorize_ctt(comb.C, idx_T)
    L_full = cholesky(0.5 * (comb.C + comb.C.T), lower=True)

    # Exact parity check: FastInvariantFWLOracle vs single-draw gls_fit_baseline + invariant_transfer_score
    oracle_m1 = FastInvariantFWLOracle(D_m1[idx_F], D_m1[idx_T], C_FF, C_TT, log1pz[idx_F], log1pz[idx_T])
    oracle_m2_curv = FastInvariantFWLOracle(
        D_m2[idx_F], D_m2[idx_T], C_FF, C_TT, (log1pz ** 2)[idx_F], (log1pz ** 2)[idx_T]
    )

    rng_par = np.random.default_rng(seed)
    y_par = -0.176 + 0.15 * log1pz + L_full @ rng_par.standard_normal(n_total)
    base_par = gls_fit_baseline(y_par[idx_F], D_m2[idx_F], C_FF)
    w_y_par = solve_triangular(oracle_m2_curv.L_FF, base_par.y_F_resid, lower=True)
    b_single = float(np.dot(oracle_m2_curv.w_gF_perp, w_y_par) / oracle_m2_curv.denom)
    sc_single = invariant_transfer_score(
        y_par[idx_T], D_m2[idx_T], base_par.gamma_F, b_single * oracle_m2_curv.g_T_perp, L_TT
    )
    s_batch, b_batch = oracle_m2_curv.score_batch(y_par[idx_F][:, None], y_par[idx_T][:, None])
    parity_err = float(max(abs(sc_single["s_invariant"] - s_batch[0]), abs(b_single - b_batch[0])))
    if parity_err > 1e-12:
        raise RuntimeError(f"Batched vs single-draw invariant parity failed: {parity_err:.3e}")

    # All-design (N=1466) GLS SE benchmark for Mode I slope & Mode II curvature
    def _all_design_se(D_all: np.ndarray, g_all: np.ndarray) -> float:
        g_b = gls_fit_baseline(g_all, D_all, comb.C)
        wg = solve_triangular(L_full, g_b.y_F_resid, lower=True)
        return float(1.0 / np.linalg.norm(wg))

    se_all_m1_slope = _all_design_se(D_m1, log1pz)
    se_all_m2_curv = _all_design_se(D_m2, log1pz ** 2)

    # Block A: Analytical checks
    block_a = run_analytical_checks(oracle_m1.se_F, se_all_m1_slope, m_reps=m_reps)

    # Block B: E-1 Full nuisance-invariance proof across ALL 21 independent directions + 300-draw H0 FPR
    def _m2_resid_model(y_f_resid: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        wy = solve_triangular(oracle_m2_curv.L_FF, y_f_resid, lower=True)
        bh = float(np.dot(oracle_m2_curv.w_gF_perp, wy) / oracle_m2_curv.denom)
        return bh * oracle_m2_curv.g_F_perp, bh * oracle_m2_curv.g_T_perp

    nuis_gate = run_nuisance_invariance_gate(
        y_par[idx_F], y_par[idx_T], D_m2[idx_F], D_m2[idx_T],
        C_FF, C_TT, names_m2, _m2_resid_model,
        shift_scale=float(cfg["scorer"].get("nuisance_invariance_shift_scale", 3.5)),
        atol=float(cfg["scorer"].get("nuisance_invariance_atol", 1e-10)),
        seed=seed,
    )

    # 300-draw H0 empirical FPR calibration (both Mode I slope & Mode II curvature) under zero-mean eps* ~ N(0, C)
    rng_h0 = np.random.default_rng(seed + 777)
    fpr_results = {}
    for ch_name, orac in [("mode_1_slope", oracle_m1), ("mode_2_curvature", oracle_m2_curv)]:
        false_pos = 0
        # Process in chunks of 50 draws to keep memory tiny
        chunk = 50
        for start in range(0, h0_draws, chunk):
            k_cur = min(chunk, h0_draws - start)
            Y0 = L_full @ rng_h0.standard_normal((n_total, k_cur))
            s0, _ = orac.score_batch(Y0[idx_F], Y0[idx_T])
            Y_null = L_full @ rng_h0.standard_normal((n_total, k_cur * m_reps))
            s_null, _ = orac.score_batch(Y_null[idx_F], Y_null[idx_T])
            s_null = s_null.reshape((k_cur, m_reps))
            b_ge = np.sum(s_null >= s0[:, None], axis=1)
            false_pos += int(np.sum(b_ge == 0))
        fpr_results[ch_name] = {
            "h0_draws": h0_draws,
            "m_replicates": m_reps,
            "false_positives": false_pos,
            "empirical_fpr": float(false_pos / h0_draws),
            "cp_95_ub": exact_binomial_upper_95(false_pos, h0_draws),
            "nominal_rate": float(1.0 / (m_reps + 1)),
        }

    # Block C: E-3 Derived physics ceiling
    block_c = run_derived_physics_ceiling(
        z_cid, log1pz, comb.C, D_m2, bcfg, cfg["controls_and_power"]["derived_physics_model_grid"]
    )

    # Block D: E-4 Exact collinearity recompute
    block_d = run_collinearity_recompute(log1pz, comb.D_s, om_tmpl, comb.C, idx_F)

    # Block E: E-6 All-design vs Fit-split GLS information benchmark
    block_e = {
        "mode_1_slope": {
            "se_fit_split_nF": oracle_m1.se_F,
            "se_all_design_N": se_all_m1_slope,
            "ratio_split_to_all": float(oracle_m1.se_F / se_all_m1_slope),
            "direct_rank_b80_fit_split": block_a["direct_rank_beta80_fit_split"],
            "direct_rank_b80_all_design": block_a["direct_rank_beta80_all_design"],
            "oracle_one_sided_b80_fit_split": block_a["oracle_beta80_one_sided_alpha_fit_split"],
            "oracle_one_sided_b80_all_design": block_a["oracle_beta80_one_sided_all_design"],
        },
        "mode_2_curvature": {
            "se_fit_split_nF": oracle_m2_curv.se_F,
            "se_all_design_N": se_all_m2_curv,
            "ratio_split_to_all": float(oracle_m2_curv.se_F / se_all_m2_curv),
        },
    }

    # Block F: E-9 Paired-amplitude sharpness map S(A, ell) on Mode II
    block_f = run_paired_sharpness_map(
        log1pz, D_m2[idx_F], D_m2[idx_T], C_FF, C_TT, L_full, idx_F, idx_T, cfg["sharpness_map"]
    )

    receipt: Dict[str, Any] = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "target_id": cfg["target_id"],
        "mode": "preseal_v06_full_diagnostics",
        "declaration_sealed": bool(cfg.get("declaration_sealed", False)),
        "access_disclosure": cfg["access_record"]["disclosure"],
        "magnitudes_masked": True,
        "raw_files_saved_to_disk": False,
        "elapsed_seconds": round(time.time() - t0, 2),
        "design": {
            "n_unique_cids": n_total,
            "n_F": n_F,
            "n_T": n_total - n_F,
            "fit_fraction": fit_frac,
            "mode1_independent_rank": oracle_m1.design_rank,
            "mode2_independent_cols": int(D_m2.shape[1]),
            "mode2_independent_rank": oracle_m2_curv.design_rank,
            "batched_vs_single_parity_err": parity_err,
        },
        "public_covariance_meta": pub_meta,
        "block_a_analytical_checks": block_a,
        "block_b_e1_invariance_and_h0_fpr": {
            "nuisance_invariance_gate": {k: v for k, v in nuis_gate.items() if k != "checks"},
            "h0_empirical_fpr_300": fpr_results,
        },
        "block_c_e3_derived_physics_ceiling": block_c,
        "block_d_e4_collinearity_recompute": block_d,
        "block_e_e6_information_benchmark": block_e,
        "block_f_e9_paired_sharpness_map": block_f,
    }
    raw_bytes = json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode("utf-8")
    receipt["receipt_sha256"] = hashlib.sha256(raw_bytes).hexdigest()
    return receipt


def print_summary(rec: Dict[str, Any]) -> None:
    print("=== v0.6 PRE-SEAL DIAGNOSTICS SUMMARY (magnitudes_masked=True) ===")
    d = rec["design"]
    print(f"Design: N={d['n_unique_cids']} (n_F={d['n_F']}, n_T={d['n_T']}), Mode II independent rank={d['mode2_independent_rank']}/{d['mode2_independent_cols']}, parity_err={d['batched_vs_single_parity_err']:.2e}")

    b = rec["block_b_e1_invariance_and_h0_fpr"]
    ng = b["nuisance_invariance_gate"]
    print(f"\n[Block B / E-1] Nuisance invariance ({ng['n_directions_tested']} directions incl. all surveys + Om): passed={ng['all_directions_passed']} (max_S_diff={ng['max_S_diff']:.2e})")
    for ch, fp in b["h0_empirical_fpr_300"].items():
        print(f"  H0 FPR ({ch}): {fp['false_positives']}/{fp['h0_draws']} ({100*fp['empirical_fpr']:.2f}%), 95% UB={100*fp['cp_95_ub']:.2f}% (nominal={100*fp['nominal_rate']:.2f}%)")

    c = rec["block_c_e3_derived_physics_ceiling"]
    print(f"\n[Block C / E-3] Derived Physics Ceiling (unweighted band={c['band_abs_beta_unweighted'][0]:.3f}-{c['band_abs_beta_unweighted'][1]:.3f}, GLS band={c['band_abs_beta_gls'][0]:.3f}-{c['band_abs_beta_gls'][1]:.3f} mag/dex):")
    print("  | Model | beta_unw | beta_GLS | Mode-II Orth All-Design SNR |")
    for m in c["models"]:
        print(f"  | {m['model']:26s} | {m['beta_unweighted_mag_per_dex']:+.4f} | {m['beta_gls_mag_per_dex']:+.4f} | {m['mode2_orthogonal_all_design_snr']:.3f} |")

    e = rec["block_e_e6_information_benchmark"]
    m1 = e["mode_1_slope"]
    print(f"\n[Block A & E / E-6] Information Benchmark:")
    print(f"  Mode I slope SE_F={m1['se_fit_split_nF']:.4f}, SE_all={m1['se_all_design_N']:.4f} | Direct b80: split={m1['direct_rank_b80_fit_split']:.4f}, all={m1['direct_rank_b80_all_design']:.4f} | Oracle 1-sided b80: split={m1['oracle_one_sided_b80_fit_split']:.4f}, all={m1['oracle_one_sided_b80_all_design']:.4f}")
    print(f"  Mode II curv SE_F={e['mode_2_curvature']['se_fit_split_nF']:.4f}, SE_all={e['mode_2_curvature']['se_all_design_N']:.4f}")

    dd = rec["block_d_e4_collinearity_recompute"]["log10_1pz"]["mode_2_full_[1,Ds,Om]"]
    print(f"\n[Block D / E-4] Exact Collinearity of log10(1+z) with Mode II [1, Ds_indep, Om]:")
    for k, st in dd.items():
        print(f"  {k:20s}: R^2={100*st['r2_explained']:.4f}%, surviving={100*st['surviving_rms_fraction']:.4f}%, |r|={st['abs_correlation']:.6f}")

    f = rec["block_f_e9_paired_sharpness_map"]
    print(f"\n[Block F / E-9] Paired Sharpness Map S(A, ell): monotone={f['single_boundaried_monotone']} (violations={f['monotone_violations_across_paired_amps']})")
    for ell in f["scales_ell"]:
        row_rates = [f"{c['amplitude_se_units']:.1f}SE:{c['wins']}/{c['n_draws']}" for c in f["cells"] if c["ell"] == ell]
        print(f"  ell={ell:.2f}: " + " | ".join(row_rates))


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-seal v0.6 full diagnostics on masked Pantheon+ design.")
    parser.add_argument("--config", type=Path, default=Path("configs_vectorpull/hubble_residual.json"))
    parser.add_argument("--receipt", type=Path, default=Path("runs/hubble_v06_diagnostics.receipt.json"))
    parser.add_argument("--h0-draws", type=int, default=300)
    parser.add_argument("--m-reps", type=int, default=100)
    parser.add_argument("--local-dat", type=Path, default=None)
    parser.add_argument("--local-cov", type=Path, default=None)
    args = parser.parse_args()

    cfg = load_config(args.config)
    rec = run_v06_diagnostics(
        cfg, h0_draws=args.h0_draws, m_reps=args.m_reps,
        local_dat=args.local_dat, local_cov=args.local_cov,
    )
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    print_summary(rec)
    print(f"\nElapsed: {rec['elapsed_seconds']}s | Receipt: {args.receipt} (sha256: {rec['receipt_sha256'][:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
