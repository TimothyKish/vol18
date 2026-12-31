"""Per-CID A-matrix combiner and covariance-preserving rotation null.

Place in: engine_vectorpull/covariance_rotation_null.py

Implements:
  - Per-CID A-matrix combination: y = A @ y_raw, C = A @ C_raw @ A^T,
    D_s = A @ D_s_raw (weighted survey membership), with A @ 1 = 1 verification.
  - Two-stage SVD orthonormalization for B = L^{-1}[D_F, C_FT]:
      Stage 1: SVD on L^{-1} D_F with pinned relative threshold `design_rank_rtol`
               (absorbs exact 1 = D_s @ 1 collinearity).
      Stage 2: Project L^{-1} C_FT orthogonal to U_D, then SVD with pinned
               relative threshold `cft_rank_rtol`.
  - Haar-uniform orthogonal rotation R on Q (Gaussian QR, positive diagonal)
    yielding y'_F = L O L^{-1} y_F with O = I + Q(R - I)Q^T, y_T fixed.
  - Hard guard: < min_free_dims (default 2) -> status='UNRESOLVED', refuses draw.
  - Public-covariance split-fraction planner for maximizing transfer size n_T
    while guaranteeing a pre-registered free-dimension margin.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
from scipy.linalg import cholesky, qr, solve_triangular


class InsufficientFreeDimensionsError(RuntimeError):
    """Raised when the rotation complement Q has fewer than min_free_dims dimensions."""


@dataclass(frozen=True)
class CIDCombinationResult:
    """Output of the per-CID A-matrix combination with alignment receipt."""

    unique_cids: np.ndarray
    survey_names: List[Any]
    A: np.ndarray
    y: Optional[np.ndarray]
    C: np.ndarray
    D_s: np.ndarray
    receipt: Dict[str, Any]


def build_cid_combination_matrix(
    cids: Sequence[Any],
    diag_variances: np.ndarray,
    survey_ids: Sequence[Any],
    C_raw: np.ndarray,
    y_raw: Optional[np.ndarray] = None,
    row_sum_atol: float = 1e-12,
    sym_atol: float = 1e-10,
) -> CIDCombinationResult:
    """Construct the per-CID inverse-diagonal-variance combination matrix A.

    Supports both masked-magnitude mode (y_raw=None) and unmasked mode (y_raw provided).
    """
    cids_arr = np.asarray(cids)
    surv_arr = np.asarray(survey_ids)
    var_arr = np.asarray(diag_variances, dtype=np.float64)
    C_raw_arr = np.asarray(C_raw, dtype=np.float64)
    n_raw = len(cids_arr)

    if var_arr.shape != (n_raw,) or surv_arr.shape != (n_raw,):
        raise ValueError("cids, diag_variances, and survey_ids must have identical 1-D length.")
    if C_raw_arr.shape != (n_raw, n_raw):
        raise ValueError(f"C_raw shape {C_raw_arr.shape} does not match ({n_raw}, {n_raw}).")
    if np.any(var_arr <= 0.0) or not np.all(np.isfinite(var_arr)):
        raise ValueError("diag_variances must be strictly positive and finite.")

    unique_cids, inv_cid = np.unique(cids_arr, return_inverse=True)
    unique_surveys, inv_surv = np.unique(surv_arr, return_inverse=True)
    n_cid = len(unique_cids)
    n_surv = len(unique_surveys)

    D_s_raw = np.zeros((n_raw, n_surv), dtype=np.float64)
    D_s_raw[np.arange(n_raw), inv_surv] = 1.0

    inv_var = 1.0 / var_arr
    A = np.zeros((n_cid, n_raw), dtype=np.float64)
    for i in range(n_cid):
        mask = inv_cid == i
        w = inv_var[mask]
        A[i, mask] = w / np.sum(w)

    row_sum_err = float(np.max(np.abs(A @ np.ones(n_raw) - 1.0)))
    if row_sum_err > row_sum_atol:
        raise RuntimeError(f"A @ 1 = 1 check failed: max error {row_sum_err:.3e}")

    C = A @ C_raw_arr @ A.T
    sym_err = float(np.max(np.abs(C - C.T)))
    if sym_err > sym_atol:
        raise RuntimeError(f"Combined covariance C asymmetry {sym_err:.3e} > {sym_atol}")
    C = 0.5 * (C + C.T)

    try:
        _ = cholesky(C, lower=True)
        pd_ok = True
    except np.linalg.LinAlgError as exc:
        raise RuntimeError("Combined per-CID covariance C is not positive definite.") from exc

    D_s = A @ D_s_raw
    ds_row_err = float(np.max(np.abs(D_s @ np.ones(n_surv) - 1.0)))

    y_out: Optional[np.ndarray] = None
    if y_raw is not None:
        y_raw_arr = np.asarray(y_raw, dtype=np.float64)
        if y_raw_arr.shape != (n_raw,):
            raise ValueError(f"y_raw shape {y_raw_arr.shape} != ({n_raw},)")
        y_out = A @ y_raw_arr

    multi_survey_cids = int(np.sum(np.sum(D_s > 0.0, axis=1) > 1))
    receipt = {
        "n_raw_light_curves": int(n_raw),
        "n_unique_cids": int(n_cid),
        "n_surveys": int(n_surv),
        "multi_survey_cids": multi_survey_cids,
        "a_row_sum_max_err": row_sum_err,
        "ds_row_sum_max_err": ds_row_err,
        "c_symmetry_max_err": sym_err,
        "c_positive_definite": pd_ok,
        "magnitudes_masked": y_raw is None,
    }
    return CIDCombinationResult(
        unique_cids=unique_cids,
        survey_names=list(unique_surveys),
        A=A,
        y=y_out,
        C=C,
        D_s=D_s,
        receipt=receipt,
    )


def build_design_matrix(
    mode: str,
    n_rows: int,
    D_s: Optional[np.ndarray] = None,
    omega_m_tmpl: Optional[np.ndarray] = None,
) -> np.ndarray:
    """Build the nuisance design matrix D for Mode I or Mode II.

    Mode I  ('mode_1_constant'): D = [1]
    Mode II ('mode_2_full'):     D = [1, D_s, d(mu)/d(Omega_m)]
    """
    ones = np.ones((n_rows, 1), dtype=np.float64)
    if mode == "mode_1_constant":
        return ones
    if mode == "mode_2_full":
        if D_s is None or omega_m_tmpl is None:
            raise ValueError("mode_2_full requires both D_s and omega_m_tmpl.")
        ds = np.asarray(D_s, dtype=np.float64)
        om = np.asarray(omega_m_tmpl, dtype=np.float64).reshape(-1, 1)
        if ds.shape[0] != n_rows or om.shape[0] != n_rows:
            raise ValueError("Row count mismatch in build_design_matrix.")
        return np.hstack([ones, ds, om])
    raise ValueError(f"Unknown design mode: {mode}")


class CovarianceRotationNull:
    """Exact covariance-preserving rotation null on fit block F, holding y_T fixed.

    Two-stage SVD construction:
      1. L = chol(C_FF)
      2. X_D = L^{-1} D_F,  X_C = L^{-1} C_FT
      3. Stage 1 SVD on X_D with relative tolerance `design_rank_rtol` -> U_D
      4. Project X_C_perp = X_C - U_D (U_D^T X_C)
      5. Stage 2 SVD on X_C_perp with relative tolerance `cft_rank_rtol` -> U_C
      6. U_B = [U_D, U_C], Q = orthonormal complement of span(U_B)
      7. Guard: free_dims < min_free_dims -> status = 'UNRESOLVED'
    """

    def __init__(
        self,
        C_FF: np.ndarray,
        C_FT: np.ndarray,
        D_F: np.ndarray,
        design_rank_rtol: float = 1e-10,
        cft_rank_rtol: float = 1e-10,
        min_free_dims: int = 2,
    ) -> None:
        self.C_FF = np.asarray(C_FF, dtype=np.float64)
        self.C_FT = np.asarray(C_FT, dtype=np.float64)
        self.D_F = np.asarray(D_F, dtype=np.float64)
        if self.D_F.ndim == 1:
            self.D_F = self.D_F[:, None]

        self.n_F = self.C_FF.shape[0]
        self.n_T = self.C_FT.shape[1]
        self.design_rank_rtol = float(design_rank_rtol)
        self.cft_rank_rtol = float(cft_rank_rtol)
        self.min_free_dims = int(min_free_dims)

        if self.C_FF.shape != (self.n_F, self.n_F):
            raise ValueError("C_FF must be square.")
        if self.C_FT.shape[0] != self.n_F:
            raise ValueError("C_FT row count must match C_FF.")
        if self.D_F.shape[0] != self.n_F:
            raise ValueError("D_F row count must match C_FF.")

        self.L = cholesky(self.C_FF, lower=True)
        self._X_D = solve_triangular(self.L, self.D_F, lower=True)
        self._X_C = solve_triangular(self.L, self.C_FT, lower=True)

        u_d, s_d, _ = np.linalg.svd(self._X_D, full_matrices=False)
        if s_d.size > 0 and s_d[0] > 0.0:
            r_d = int(np.sum(s_d > self.design_rank_rtol * s_d[0]))
            U_D = u_d[:, :r_d]
        else:
            r_d = 0
            U_D = np.zeros((self.n_F, 0), dtype=np.float64)

        X_C_perp = self._X_C - U_D @ (U_D.T @ self._X_C)
        u_c, s_c, _ = np.linalg.svd(X_C_perp, full_matrices=False)
        if s_c.size > 0 and s_c[0] > 0.0:
            r_c = int(np.sum(s_c > self.cft_rank_rtol * s_c[0]))
            U_C = u_c[:, :r_c]
        else:
            r_c = 0
            U_C = np.zeros((self.n_F, 0), dtype=np.float64)

        self.U_B = np.hstack([U_D, U_C])
        self.design_rank = r_d
        self.cft_projected_rank = r_c
        self.total_constrained_rank = int(self.U_B.shape[1])
        self.free_dims = int(self.n_F - self.total_constrained_rank)

        if self.free_dims < self.min_free_dims:
            self.status = "UNRESOLVED"
            self.Q = np.zeros((self.n_F, 0), dtype=np.float64)
        else:
            self.status = "READY"
            u_all, _, _ = np.linalg.svd(self.U_B, full_matrices=True)
            self.Q = u_all[:, self.total_constrained_rank :]

        self.construction_receipt: Dict[str, Any] = {
            "n_F": self.n_F,
            "n_T": self.n_T,
            "design_cols_raw": int(self.D_F.shape[1]),
            "design_rank": self.design_rank,
            "cft_projected_rank": self.cft_projected_rank,
            "total_constrained_rank": self.total_constrained_rank,
            "free_dims": self.free_dims,
            "min_free_dims": self.min_free_dims,
            "design_rank_rtol": self.design_rank_rtol,
            "cft_rank_rtol": self.cft_rank_rtol,
            "status": self.status,
        }

    def draw_orthogonal_R(self, seed: int) -> np.ndarray:
        """Draw a Haar-uniform orthogonal matrix R on Q (Gaussian QR, positive diagonal)."""
        if self.status != "READY":
            raise InsufficientFreeDimensionsError(
                f"Cannot draw rotation: free_dims={self.free_dims} < {self.min_free_dims} (UNRESOLVED)."
            )
        rng = np.random.default_rng(seed)
        k = self.free_dims
        G = rng.standard_normal((k, k))
        q_mat, r_mat = qr(G)
        diag_r = np.diag(r_mat)
        signs = np.where(diag_r >= 0.0, 1.0, -1.0)
        return q_mat * signs[None, :]

    def generate_replicate(self, y_F: np.ndarray, seed: int) -> np.ndarray:
        """Generate one covariance-preserving replicate y'_F = L O L^{-1} y_F."""
        y_arr = np.asarray(y_F, dtype=np.float64)
        if y_arr.shape != (self.n_F,):
            raise ValueError(f"y_F shape {y_arr.shape} != ({self.n_F},)")
        R = self.draw_orthogonal_R(seed)
        v = solve_triangular(self.L, y_arr, lower=True)
        qv = self.Q.T @ v
        v_rot = v + self.Q @ (R @ qv - qv)
        return self.L @ v_rot

    def audit_invariances(self, seed: int = 0) -> Dict[str, Any]:
        """Compute machine-precision standing invariance receipts for one draw R(seed)."""
        if self.status != "READY":
            return {
                **self.construction_receipt,
                "audit_seed": int(seed),
                "invariance_audit_passed": False,
                "reason": "UNRESOLVED_INSUFFICIENT_FREE_DIMS",
            }
        R = self.draw_orthogonal_R(seed)
        O = np.eye(self.n_F) + self.Q @ (R - np.eye(self.free_dims)) @ self.Q.T
        LO = self.L @ O

        err_orth = float(np.max(np.abs(O @ O.T - np.eye(self.n_F))))
        err_df = float(np.max(np.abs(LO @ self._X_D - self.D_F)))
        err_cft = float(np.max(np.abs(LO @ self._X_C - self.C_FT)))
        err_cff = float(np.max(np.abs(LO @ LO.T - self.C_FF)))
        passed = max(err_orth, err_df, err_cft, err_cff) < 1e-10

        return {
            **self.construction_receipt,
            "audit_seed": int(seed),
            "max_err_O_orthogonality": err_orth,
            "max_err_DF_preservation": err_df,
            "max_err_CFT_preservation": err_cft,
            "max_err_CFF_preservation": err_cff,
            "invariance_audit_passed": bool(passed),
        }


def plan_split_fraction_from_public_covariance(
    C_full: np.ndarray,
    D_full: np.ndarray,
    candidate_fit_fractions: Sequence[float] = (0.55, 0.60, 0.65, 0.70),
    target_free_dim_margin: int = 50,
    design_rank_rtol: float = 1e-10,
    cft_rank_rtol: float = 1e-10,
    split_seed: int = 20261229,
) -> Dict[str, Any]:
    """Deterministic public-covariance split planner (zero magnitudes read).

    Selects the smallest candidate fit fraction that guarantees
    free_dims >= target_free_dim_margin, maximizing transfer holdout size n_T.
    """
    n_total = C_full.shape[0]
    rng = np.random.default_rng(split_seed)
    perm = rng.permutation(n_total)

    evaluations = []
    chosen = None
    for frac in sorted(candidate_fit_fractions):
        n_F = int(round(frac * n_total))
        n_T = n_total - n_F
        idx_F = perm[:n_F]
        idx_T = perm[n_F:]
        rot = CovarianceRotationNull(
            C_FF=C_full[np.ix_(idx_F, idx_F)],
            C_FT=C_full[np.ix_(idx_F, idx_T)],
            D_F=D_full[idx_F],
            design_rank_rtol=design_rank_rtol,
            cft_rank_rtol=cft_rank_rtol,
        )
        rec = {
            "fit_fraction": float(frac),
            "n_F": n_F,
            "n_T": n_T,
            "design_rank": rot.design_rank,
            "cft_projected_rank": rot.cft_projected_rank,
            "free_dims": rot.free_dims,
            "meets_margin": rot.free_dims >= target_free_dim_margin,
        }
        evaluations.append(rec)
        if chosen is None and rec["meets_margin"]:
            chosen = rec

    return {
        "n_total": int(n_total),
        "target_free_dim_margin": int(target_free_dim_margin),
        "design_rank_rtol": float(design_rank_rtol),
        "cft_rank_rtol": float(cft_rank_rtol),
        "split_seed": int(split_seed),
        "evaluations": evaluations,
        "recommended": chosen,
    }

def build_independent_design_matrix(
    mode: str,
    n_rows: int,
    D_s: Optional[np.ndarray] = None,
    omega_m_tmpl: Optional[np.ndarray] = None,
    drop_survey_idx: int = 0,
) -> Tuple[np.ndarray, List[str]]:
    """Build a full-column-rank independent nuisance design matrix D (removes A @ 1 = 1 redundancy)."""
    ones = np.ones((n_rows, 1), dtype=np.float64)
    if mode == "mode_1_constant":
        return ones, ["const"]
    if mode == "mode_2_matter_only":
        if omega_m_tmpl is None:
            raise ValueError("mode_2_matter_only requires omega_m_tmpl.")
        om = np.asarray(omega_m_tmpl, dtype=np.float64).reshape(-1, 1)
        return np.hstack([ones, om]), ["const", "dmu_dOmega_m"]
    if D_s is None:
        raise ValueError(f"{mode} requires D_s.")
    ds = np.asarray(D_s, dtype=np.float64)
    keep_cols = [j for j in range(ds.shape[1]) if j != drop_survey_idx]
    ds_indep = ds[:, keep_cols]
    surv_names = [f"survey_{j}" for j in keep_cols]
    if mode == "mode_2_surveys_only":
        return np.hstack([ones, ds_indep]), ["const"] + surv_names
    if mode == "mode_2_full":
        if omega_m_tmpl is None:
            raise ValueError("mode_2_full requires omega_m_tmpl.")
        om = np.asarray(omega_m_tmpl, dtype=np.float64).reshape(-1, 1)
        return np.hstack([ones, ds_indep, om]), ["const"] + surv_names + ["dmu_dOmega_m"]
    raise ValueError(f"Unknown design mode: {mode}")
