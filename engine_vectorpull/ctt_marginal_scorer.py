"""Transfer-marginal C_TT generalized-R^2 scorer, GLS x_2 extractor, and gates.

Place in: engine_vectorpull/ctt_marginal_scorer.py

Implements:
  - Subset-then-solve transfer marginal C_TT (never slices full C^{-1}).
  - Fit-only GLS baseline comparator (no transfer recalibration).
  - Generalized R^2_C gain over fit-only comparator, with non-finite -> -inf.
  - GLS constant projection Delta_mu_0 and standalone x_2 = 10^(-Delta_mu_0 / 5)
    with anchor_conditional=True and no km/s/Mpc conversion.
  - Translation-invariance gate: y -> y + k*1 leaves shape and gain unchanged.
  - Strict rank gate: b = #{S_j >= S_0}, p = (1 + b) / (M + 1).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, Sequence, Tuple

import numpy as np
from scipy.linalg import cholesky, solve_triangular


@dataclass(frozen=True)
class GLSBaselineFit:
    """Nuisance baseline fitted strictly on fit block F (no transfer access)."""

    gamma_F: np.ndarray
    y_F_hat: np.ndarray
    y_F_resid: np.ndarray
    design_rank: int

    def predict(self, D_new: np.ndarray) -> np.ndarray:
        D_arr = np.asarray(D_new, dtype=np.float64)
        if D_arr.ndim == 1:
            D_arr = D_arr[:, None]
        return D_arr @ self.gamma_F


def subset_and_factorize_ctt(
    C_full: np.ndarray, transfer_idx: Sequence[int]
) -> Tuple[np.ndarray, np.ndarray]:
    """Subset C to the transfer marginal C_TT first, then Cholesky-factorize."""
    idx = np.asarray(transfer_idx, dtype=np.int64)
    C_TT = np.asarray(C_full[np.ix_(idx, idx)], dtype=np.float64)
    C_TT = 0.5 * (C_TT + C_TT.T)
    L_TT = cholesky(C_TT, lower=True)
    return C_TT, L_TT


def gls_fit_baseline(
    y_F: np.ndarray,
    D_F: np.ndarray,
    C_FF: np.ndarray,
    rtol: float = 1e-10,
) -> GLSBaselineFit:
    """Fit GLS nuisance baseline on F only via whitened SVD (handles rank-deficient D_F)."""
    y_arr = np.asarray(y_F, dtype=np.float64)
    D_arr = np.asarray(D_F, dtype=np.float64)
    if D_arr.ndim == 1:
        D_arr = D_arr[:, None]

    L_FF = cholesky(C_FF, lower=True)
    w_y = solve_triangular(L_FF, y_arr, lower=True)
    w_D = solve_triangular(L_FF, D_arr, lower=True)

    u, s, vt = np.linalg.svd(w_D, full_matrices=False)
    if s.size == 0 or s[0] == 0.0:
        raise ValueError("Design matrix D_F is identically zero.")
    keep = s > rtol * s[0]
    rank = int(np.sum(keep))
    gamma_F = (vt[keep].T / s[keep]) @ (u[:, keep].T @ w_y)

    y_F_hat = D_arr @ gamma_F
    y_F_resid = y_arr - y_F_hat
    return GLSBaselineFit(
        gamma_F=gamma_F,
        y_F_hat=y_F_hat,
        y_F_resid=y_F_resid,
        design_rank=rank,
    )


def quadratic_form_ctt(resid: np.ndarray, L_TT: np.ndarray) -> float:
    """Compute r^T C_TT^{-1} r using pre-factorized lower Cholesky L_TT."""
    r = np.asarray(resid, dtype=np.float64)
    if not np.all(np.isfinite(r)):
        return float("inf")
    w = solve_triangular(L_TT, r, lower=True)
    return float(np.dot(w, w))


def generalized_r2_ctt(
    y_T: np.ndarray,
    y_pred_T: np.ndarray,
    y_comparator_T: np.ndarray,
    C_TT: np.ndarray,
) -> Dict[str, Any]:
    """Transfer-marginal generalized R^2_C relative to a fit-only comparator.

    R^2_C = 1 - (y_T - y_pred_T)^T C_TT^{-1} (y_T - y_pred_T)
              / (y_T - y_comp_T)^T C_TT^{-1} (y_T - y_comp_T)
    """
    y_t = np.asarray(y_T, dtype=np.float64)
    y_p = np.asarray(y_pred_T, dtype=np.float64)
    y_c = np.asarray(y_comparator_T, dtype=np.float64)

    if y_t.shape != y_p.shape or y_t.shape != y_c.shape:
        raise ValueError("y_T, y_pred_T, and y_comparator_T must have identical shapes.")

    L_TT = cholesky(0.5 * (C_TT + C_TT.T), lower=True)
    chi2_comp = quadratic_form_ctt(y_t - y_c, L_TT)
    if not np.isfinite(chi2_comp) or chi2_comp <= 0.0:
        raise RuntimeError(f"Invalid comparator chi2 on transfer set: {chi2_comp}")

    if not np.all(np.isfinite(y_p)):
        return {
            "r2_c_gain": float("-inf"),
            "chi2_model": float("inf"),
            "chi2_comparator": chi2_comp,
            "delta_chi2": float("-inf"),
            "model_domain_failure": True,
        }

    chi2_model = quadratic_form_ctt(y_t - y_p, L_TT)
    r2_c = 1.0 - (chi2_model / chi2_comp)
    return {
        "r2_c_gain": float(r2_c),
        "chi2_model": float(chi2_model),
        "chi2_comparator": float(chi2_comp),
        "delta_chi2": float(chi2_comp - chi2_model),
        "model_domain_failure": False,
    }


def extract_gls_constant_and_x2(
    y: np.ndarray,
    C: np.ndarray,
    anchor_name: str,
    anchor_mb_value: float,
    anchor_mb_err: float,
    sample_label: str,
) -> Dict[str, Any]:
    """Extract GLS constant Delta_mu_0 and standalone x_2 = 10^(-Delta_mu_0 / 5)."""
    y_arr = np.asarray(y, dtype=np.float64)
    ones = np.ones_like(y_arr)
    L = cholesky(0.5 * (C + C.T), lower=True)
    w_y = solve_triangular(L, y_arr, lower=True)
    w_1 = solve_triangular(L, ones, lower=True)

    denom = float(np.dot(w_1, w_1))
    dmu0 = float(np.dot(w_1, w_y) / denom)
    sigma_dmu0 = float(1.0 / np.sqrt(denom))

    x2 = float(10.0 ** (-dmu0 / 5.0))
    sigma_x2 = float(x2 * (np.log(10.0) / 5.0) * sigma_dmu0)

    return {
        "sample_label": sample_label,
        "n_cids": int(len(y_arr)),
        "delta_mu_0_gls": dmu0,
        "sigma_delta_mu_0_gls": sigma_dmu0,
        "x2": x2,
        "sigma_x2": sigma_x2,
        "anchor_name": anchor_name,
        "anchor_mb_value": float(anchor_mb_value),
        "anchor_mb_err": float(anchor_mb_err),
        "anchor_conditional": True,
        "frame_entry_allowed": False,
    }


def compute_rank_gate(s_real: float, s_nulls: Sequence[float]) -> Dict[str, Any]:
    """Strict rank gate: b = #{S_j >= S_0}, p = (1 + b) / (M + 1)."""
    null_arr = np.asarray(s_nulls, dtype=np.float64)
    m = int(len(null_arr))
    if m == 0:
        raise ValueError("s_nulls cannot be empty.")
    b = int(np.sum(null_arr >= s_real))
    p_val = float((1 + b) / (m + 1))
    max_null = float(np.max(null_arr))
    return {
        "s_real": float(s_real),
        "m_reps": m,
        "b_ge": b,
        "p_value": p_val,
        "strict_win": bool(b == 0 and np.isfinite(s_real)),
        "max_null_score": max_null,
        "margin": float(s_real - max_null) if np.isfinite(s_real) else float("-inf"),
    }


def run_translation_invariance_gate(
    y_F: np.ndarray,
    y_T: np.ndarray,
    D_F: np.ndarray,
    D_T: np.ndarray,
    C_FF: np.ndarray,
    C_TT: np.ndarray,
    residual_model_fit_predict: Callable[[np.ndarray], Tuple[np.ndarray, np.ndarray]],
    shifts: Sequence[float] = (-2.5, 0.176, 10.0),
    atol: float = 1e-10,
) -> Dict[str, Any]:
    """Pre-seal translation-invariance gate (y -> y + k*1)."""
    def _eval_once(yf: np.ndarray, yt: np.ndarray) -> Tuple[np.ndarray, float]:
        base = gls_fit_baseline(yf, D_F, C_FF)
        base_T = base.predict(D_T)
        _, resid_pred_T = residual_model_fit_predict(base.y_F_resid)
        y_pred_T = base_T + resid_pred_T
        sc = generalized_r2_ctt(yt, y_pred_T, base_T, C_TT)
        return resid_pred_T, sc["r2_c_gain"]

    ref_shape, ref_gain = _eval_once(y_F, y_T)
    checks = []
    max_shape_diff = 0.0
    max_gain_diff = 0.0

    for k in shifts:
        sh_shape, sh_gain = _eval_once(y_F + k, y_T + k)
        d_shape = float(np.max(np.abs(sh_shape - ref_shape)))
        d_gain = float(abs(sh_gain - ref_gain))
        max_shape_diff = max(max_shape_diff, d_shape)
        max_gain_diff = max(max_gain_diff, d_gain)
        checks.append(
            {
                "shift_k": float(k),
                "max_shape_diff": d_shape,
                "gain_diff": d_gain,
                "passed": bool(d_shape <= atol and d_gain <= atol),
            }
        )

    all_passed = all(c["passed"] for c in checks)
    return {
        "ref_r2_c_gain": float(ref_gain),
        "atol": float(atol),
        "max_shape_diff": max_shape_diff,
        "max_gain_diff": max_gain_diff,
        "checks": checks,
        "translation_invariance_gate_passed": bool(all_passed),
    }

def invariant_transfer_score(
    y_T: np.ndarray,
    D_T: np.ndarray,
    gamma_F: np.ndarray,
    f_T: np.ndarray,
    L_TT: np.ndarray,
) -> Dict[str, Any]:
    """Nuisance-invariant primary transfer statistic S = 1 - Q(r_T - f_T) / Q(r_T)."""
    r_T = np.asarray(y_T, dtype=np.float64) - np.asarray(D_T, dtype=np.float64) @ np.asarray(gamma_F, dtype=np.float64)
    q_comp = quadratic_form_ctt(r_T, L_TT)
    if not np.isfinite(q_comp) or q_comp <= 0.0:
        raise RuntimeError(f"Non-positive comparator quadratic form Q(r_T) = {q_comp}")
    f_arr = np.asarray(f_T, dtype=np.float64)
    if not np.all(np.isfinite(f_arr)):
        return {
            "s_invariant": float("-inf"),
            "q_model": float("inf"),
            "q_comparator": q_comp,
            "delta_chi2": float("-inf"),
            "model_domain_failure": True,
        }
    q_model = quadratic_form_ctt(r_T - f_arr, L_TT)
    return {
        "s_invariant": float(1.0 - (q_model / q_comp)),
        "q_model": float(q_model),
        "q_comparator": float(q_comp),
        "delta_chi2": float(q_comp - q_model),
        "model_domain_failure": False,
    }


def run_nuisance_invariance_gate(
    y_F: np.ndarray,
    y_T: np.ndarray,
    D_F: np.ndarray,
    D_T: np.ndarray,
    C_FF: np.ndarray,
    C_TT: np.ndarray,
    col_names: Sequence[str],
    residual_model_fit_predict: Callable[[np.ndarray], Tuple[np.ndarray, np.ndarray]],
    shift_scale: float = 3.5,
    atol: float = 1e-10,
    seed: int = 20261230,
) -> Dict[str, Any]:
    """Verify exact invariance of (r_F, r_T, f_T, S) under y -> y + D @ delta for every basis column + random joint shift."""
    L_TT = cholesky(0.5 * (C_TT + C_TT.T), lower=True)
    p = D_F.shape[1]

    def _eval(yf: np.ndarray, yt: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, float]:
        base = gls_fit_baseline(yf, D_F, C_FF)
        r_T = yt - base.predict(D_T)
        _, f_T = residual_model_fit_predict(base.y_F_resid)
        sc = invariant_transfer_score(yt, D_T, base.gamma_F, f_T, L_TT)
        return base.y_F_resid, r_T, f_T, sc["s_invariant"]

    ref_rF, ref_rT, ref_fT, ref_S = _eval(y_F, y_T)
    checks = []
    max_rF_diff = max_rT_diff = max_fT_diff = max_S_diff = 0.0

    for j in range(p):
        delta = np.zeros(p, dtype=np.float64)
        delta[j] = shift_scale
        rF, rT, fT, s_val = _eval(y_F + D_F @ delta, y_T + D_T @ delta)
        d_rF = float(np.max(np.abs(rF - ref_rF)))
        d_rT = float(np.max(np.abs(rT - ref_rT)))
        d_fT = float(np.max(np.abs(fT - ref_fT)))
        d_S = float(abs(s_val - ref_S))
        max_rF_diff = max(max_rF_diff, d_rF)
        max_rT_diff = max(max_rT_diff, d_rT)
        max_fT_diff = max(max_fT_diff, d_fT)
        max_S_diff = max(max_S_diff, d_S)
        checks.append({
            "direction": str(col_names[j]),
            "max_rF_diff": d_rF,
            "max_rT_diff": d_rT,
            "max_fT_diff": d_fT,
            "s_diff": d_S,
            "passed": bool(max(d_rF, d_rT, d_fT, d_S) <= atol),
        })

    rng = np.random.default_rng(seed)
    delta_rand = rng.normal(0.0, shift_scale, size=p)
    rF, rT, fT, s_val = _eval(y_F + D_F @ delta_rand, y_T + D_T @ delta_rand)
    d_rF = float(np.max(np.abs(rF - ref_rF)))
    d_rT = float(np.max(np.abs(rT - ref_rT)))
    d_fT = float(np.max(np.abs(fT - ref_fT)))
    d_S = float(abs(s_val - ref_S))
    max_rF_diff = max(max_rF_diff, d_rF)
    max_rT_diff = max(max_rT_diff, d_rT)
    max_fT_diff = max(max_fT_diff, d_fT)
    max_S_diff = max(max_S_diff, d_S)
    checks.append({
        "direction": "joint_random_D_delta",
        "max_rF_diff": d_rF,
        "max_rT_diff": d_rT,
        "max_fT_diff": d_fT,
        "s_diff": d_S,
        "passed": bool(max(d_rF, d_rT, d_fT, d_S) <= atol),
    })

    return {
        "n_directions_tested": len(checks),
        "atol": float(atol),
        "ref_S": float(ref_S),
        "max_rF_diff": max_rF_diff,
        "max_rT_diff": max_rT_diff,
        "max_fT_diff": max_fT_diff,
        "max_S_diff": max_S_diff,
        "all_directions_passed": bool(all(c["passed"] for c in checks)),
        "checks": checks,
    }
