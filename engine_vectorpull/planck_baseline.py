"""Frozen Planck-2018 flat-LCDM baseline and first-order Omega_m template.

Place in: engine_vectorpull/planck_baseline.py

Baseline parameters (Planck Collaboration 2020, A&A 641, A6; TT,TE,EE+lowE+lensing):
  H0      = 67.36 km/s/Mpc
  Omega_m = 0.3153
  Omega_L = 0.6847 (flat: 1 - Omega_m)
  c       = 299792.458 km/s
"""

from __future__ import annotations

import hashlib
import inspect
import json
from dataclasses import dataclass
from typing import Optional

import numpy as np
from scipy.integrate import quad

H0_PLANCK: float = 67.36
OMEGA_M_PLANCK: float = 0.3153
OMEGA_L_PLANCK: float = 0.6847
C_KM_S: float = 299792.458
QUAD_EPSABS: float = 1e-12
QUAD_EPSREL: float = 1e-12


@dataclass(frozen=True)
class PlanckBaselineConfig:
    """Frozen flat-LCDM baseline parameter vector."""

    h0_km_s_mpc: float = H0_PLANCK
    omega_m: float = OMEGA_M_PLANCK
    omega_l: float = OMEGA_L_PLANCK
    c_km_s: float = C_KM_S
    z_hel_mode: str = "observer_prefactor"  # "observer_prefactor" or "cmb_only"
    quad_epsabs: float = QUAD_EPSABS
    quad_epsrel: float = QUAD_EPSREL

    def validate(self) -> None:
        if not np.isclose(self.omega_m + self.omega_l, 1.0, atol=1e-12):
            raise ValueError(
                f"Flat LCDM violated: Omega_m + Omega_L = {self.omega_m + self.omega_l}"
            )
        if self.z_hel_mode not in ("observer_prefactor", "cmb_only"):
            raise ValueError(f"Unknown z_hel_mode: {self.z_hel_mode}")
        if self.h0_km_s_mpc <= 0.0 or self.c_km_s <= 0.0:
            raise ValueError("H0 and c must be strictly positive.")


def e_of_z(
    z: float | np.ndarray,
    omega_m: float = OMEGA_M_PLANCK,
    omega_l: float = OMEGA_L_PLANCK,
) -> float | np.ndarray:
    """Dimensionless Hubble expansion rate E(z) = sqrt(Omega_m (1+z)^3 + Omega_L)."""
    return np.sqrt(omega_m * np.power(1.0 + z, 3) + omega_l)


def _comoving_integral(z_val: float, cfg: PlanckBaselineConfig) -> float:
    """Evaluate I(z) = integral_0^z dz' / E(z') to 1e-12 accuracy."""
    if z_val <= 0.0:
        raise ValueError(f"Redshift z_cmb must be > 0, got {z_val}")
    val, _ = quad(
        lambda zp: 1.0 / float(e_of_z(zp, cfg.omega_m, cfg.omega_l)),
        0.0,
        float(z_val),
        epsabs=cfg.quad_epsabs,
        epsrel=cfg.quad_epsrel,
    )
    return float(val)


def _dcomoving_domega_m_integral(z_val: float, cfg: PlanckBaselineConfig) -> float:
    """Exact flat-LCDM derivative dI/dOmega_m = -0.5 * integral_0^z ((1+z')^3 - 1) / E(z')^3 dz'."""
    if z_val <= 0.0:
        raise ValueError(f"Redshift z_cmb must be > 0, got {z_val}")
    val, _ = quad(
        lambda zp: ((1.0 + zp) ** 3 - 1.0)
        / (float(e_of_z(zp, cfg.omega_m, cfg.omega_l)) ** 3),
        0.0,
        float(z_val),
        epsabs=cfg.quad_epsabs,
        epsrel=cfg.quad_epsrel,
    )
    return -0.5 * float(val)


def luminosity_distance_mpc(
    z_cmb: np.ndarray,
    z_hel: Optional[np.ndarray] = None,
    cfg: Optional[PlanckBaselineConfig] = None,
) -> np.ndarray:
    """Flat-LCDM luminosity distance d_L in Mpc.

    Under z_hel_mode == 'observer_prefactor' (standard Pantheon+ convention),
    d_L = (c * (1 + z_hel) / H0) * integral_0^{z_cmb} dz' / E(z').
    Under z_hel_mode == 'cmb_only', z_cmb is used in the (1+z) prefactor.
    """
    cfg = cfg or PlanckBaselineConfig()
    cfg.validate()
    z_c = np.asarray(z_cmb, dtype=np.float64)
    if z_c.ndim != 1:
        raise ValueError(f"z_cmb must be 1-D, got shape {z_c.shape}")

    if cfg.z_hel_mode == "observer_prefactor" and z_hel is not None:
        z_pref = np.asarray(z_hel, dtype=np.float64)
        if z_pref.shape != z_c.shape:
            raise ValueError(
                f"z_hel shape {z_pref.shape} does not match z_cmb shape {z_c.shape}"
            )
    else:
        z_pref = z_c

    integrals = np.array([_comoving_integral(zv, cfg) for zv in z_c], dtype=np.float64)
    return (cfg.c_km_s / cfg.h0_km_s_mpc) * (1.0 + z_pref) * integrals


def distance_modulus_planck(
    z_cmb: np.ndarray,
    z_hel: Optional[np.ndarray] = None,
    cfg: Optional[PlanckBaselineConfig] = None,
) -> np.ndarray:
    """Frozen Planck-2018 flat-LCDM distance modulus mu_LCDM(z) = 5 log10(d_L / Mpc) + 25."""
    d_l = luminosity_distance_mpc(z_cmb, z_hel=z_hel, cfg=cfg)
    return 5.0 * np.log10(d_l) + 25.0


def omega_m_template(
    z_cmb: np.ndarray,
    cfg: Optional[PlanckBaselineConfig] = None,
) -> np.ndarray:
    """First-order flat-LCDM shape template d(mu_LCDM)/d(Omega_m) at Planck-2018.

    Because the (1+z_pref) * c / H0 prefactor is independent of Omega_m,
      d(mu)/d(Omega_m) = (5 / ln 10) * (1 / I(z)) * (dI / dOmega_m).
    """
    cfg = cfg or PlanckBaselineConfig()
    cfg.validate()
    z_c = np.asarray(z_cmb, dtype=np.float64)
    if z_c.ndim != 1:
        raise ValueError(f"z_cmb must be 1-D, got shape {z_c.shape}")

    scale = 5.0 / np.log(10.0)
    out = np.empty_like(z_c)
    for i, zv in enumerate(z_c):
        iz = _comoving_integral(zv, cfg)
        diz = _dcomoving_domega_m_integral(zv, cfg)
        out[i] = scale * (diz / iz)
    return out


def compute_baseline_hash(cfg: Optional[PlanckBaselineConfig] = None) -> str:
    """Deterministic SHA-256 of the frozen baseline parameters and core math functions."""
    cfg = cfg or PlanckBaselineConfig()
    cfg.validate()
    payload = {
        "params": {
            "h0_km_s_mpc": cfg.h0_km_s_mpc,
            "omega_m": cfg.omega_m,
            "omega_l": cfg.omega_l,
            "c_km_s": cfg.c_km_s,
            "z_hel_mode": cfg.z_hel_mode,
            "quad_epsabs": cfg.quad_epsabs,
            "quad_epsrel": cfg.quad_epsrel,
        },
        "functions": {
            "e_of_z": inspect.getsource(e_of_z),
            "_comoving_integral": inspect.getsource(_comoving_integral),
            "_dcomoving_domega_m_integral": inspect.getsource(_dcomoving_domega_m_integral),
            "luminosity_distance_mpc": inspect.getsource(luminosity_distance_mpc),
            "distance_modulus_planck": inspect.getsource(distance_modulus_planck),
            "omega_m_template": inspect.getsource(omega_m_template),
        },
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def verify_baseline_hash(
    expected_sha256: str, cfg: Optional[PlanckBaselineConfig] = None
) -> None:
    """Refuse to run if the baseline function or parameter hash does not match."""
    actual = compute_baseline_hash(cfg)
    if actual != expected_sha256:
        raise RuntimeError(
            f"Baseline hash mismatch: expected {expected_sha256}, got {actual}"
        )
