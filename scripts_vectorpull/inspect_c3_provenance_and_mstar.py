#!/usr/bin/env python3
# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""
Read-only provenance and covariance audit for the Exoplanet Kepler-3rd control.

Checks:
  1. Local source script lineage (how p2_orbital_radius_source.csv was pulled).
  2. Fraction of local pl_orbsmax rows lacking reported uncertainties (indicator
     of archive-calculated semi-major axes).
  3. NASA Exoplanet Archive TAP (pscomppars) provenance of pl_orbsmax
     (pl_orbsmax_reflink, discoverymethod) and availability of stellar mass
     (st_mass) for planets matched to the local lake.
  4. Exact covariance statistics on the matched sample:
       Var(log10_a), Var(log10_M_star), Cov(log10_a, log10_M_star),
       beta = Cov(log10_a, log10_M_star) / Var(log10_a),
       implied reduced-form slope 1.5 - 0.5 * beta,
       and population R^2 bound 9*Var(x) / (9*Var(x) + Var(m)).

    python scripts_vectorpull/inspect_c3_provenance_and_mstar.py
"""
import io
import os
import urllib.parse

import numpy as np
import pandas as pd
import requests

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LOCAL_RAD = os.path.join(REPO, "P-Series", "P2_OrbitalRadius", "lake", "p2_orbital_radius_source.csv")
LOCAL_C3 = os.path.join(REPO, "lakes_vectorpull", "C3_Kepler_Exoplanets", "lake", "sealed", "C3_kepler_lake.csv")
LOCAL_BUILDER = os.path.join(REPO, "P-Series", "P2_OrbitalRadius", "scripts", "build_lake.py")

TAP_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
TAP_QUERY = (
    "select pl_name,hostname,discoverymethod,pl_orbper,pl_orbsmax,"
    "pl_orbsmaxerr1,pl_orbsmax_reflink,st_mass,st_masserr1,pl_controv_flag "
    "from pscomppars"
)


def main():
    print("=" * 78)
    print("EXOPLANET KEPLER-3RD PROVENANCE & COVARIANCE AUDIT (READ-ONLY)")
    print("=" * 78)

    # 1. Local builder lineage
    if os.path.isfile(LOCAL_BUILDER):
        txt = open(LOCAL_BUILDER, encoding="utf-8", errors="replace").read()
        for ln in txt.splitlines():
            if any(k in ln.lower() for k in ("tap", "http", "pscomppars", "select ", "from ")):
                print("  [local builder]", ln.strip()[:110])

    # 2. Local CSV uncertainty check
    rad = pd.read_csv(LOCAL_RAD)
    c3 = pd.read_csv(LOCAL_C3)
    n_rad = len(rad)
    n_no_err = int(rad["pl_orbsmaxerr1"].isna().sum())
    print(f"\n[Local p2_orbital_radius_source.csv] rows={n_rad} | missing pl_orbsmaxerr1={n_no_err} ({100.0*n_no_err/n_rad:.1f}%)")
    print(f"[Local C3_kepler_lake.csv]           rows={len(c3)} | Var(log10_a)={np.var(c3['log10_a'], ddof=1):.6f}")

    # 3. Query NASA Exoplanet Archive TAP (pscomppars) read-only for provenance + st_mass
    print("\n[TAP] Querying NASA Exoplanet Archive pscomppars (read-only) ...")
    try:
        r = requests.get(
            TAP_URL,
            params={"query": TAP_QUERY, "format": "csv"},
            timeout=60,
        )
        r.raise_for_status()
        tap = pd.read_csv(io.StringIO(r.text))
    except Exception as exc:
        print(f"  [WARN] TAP query failed: {type(exc).__name__}: {exc}")
        return

    tap["pl_name"] = tap["pl_name"].astype(str).str.strip()
    c3["pl_name"] = c3["pl_name"].astype(str).str.strip()
    m = pd.merge(c3, tap, on="pl_name", how="inner", suffixes=("_local", "_tap"))
    print(f"  [OK] TAP rows={len(tap)} | matched to local C3={len(m)} / {len(c3)}")

    # Breakdown of pl_orbsmax_reflink ("Calculated Value" vs literature)
    ref = m["pl_orbsmax_reflink"].fillna("").astype(str)
    is_calc = ref.str.contains("Calculated", case=False, na=False)
    is_no_err = m["pl_orbsmaxerr1"].isna()
    print(f"\n[pl_orbsmax Provenance on Matched C3 ({len(m)} planets)]")
    print(f"  'Calculated Value' in pl_orbsmax_reflink : {int(is_calc.sum())} ({100.0*is_calc.mean():.1f}%)")
    print(f"  Missing pl_orbsmaxerr1                   : {int(is_no_err.sum())} ({100.0*is_no_err.mean():.1f}%)")
    print("  Top 6 pl_orbsmax_reflink values:")
    for val, cnt in ref.value_counts().head(6).items():
        print(f"    {cnt:5d}  {val[:90]}")

    print("\n  Discovery method breakdown:")
    for val, cnt in m["discoverymethod"].fillna("UNKNOWN").value_counts().head(8).items():
        print(f"    {cnt:5d}  {val}")

    # 4. Stellar mass availability & exact covariance / beta / R^2 ceiling
    m_st = m[np.isfinite(pd.to_numeric(m["st_mass"], errors="coerce")) & (pd.to_numeric(m["st_mass"], errors="coerce") > 0)].copy()
    m_st["log10_M_star"] = np.log10(m_st["st_mass"].to_numpy(float))
    x = m_st["log10_a"].to_numpy(float)
    ms = m_st["log10_M_star"].to_numpy(float)
    var_x = float(np.var(x, ddof=1))
    var_m = float(np.var(ms, ddof=1))
    cov_xm = float(np.cov(x, ms, ddof=1)[0, 1])
    beta = cov_xm / var_x
    s_reduced = 1.5 - 0.5 * beta
    r2_bound = (9.0 * var_x) / (9.0 * var_x + var_m)

    # Also check how tightly log10_T matches 1.5*log10_a - 0.5*log10_M_star + log10(365.25)
    t_kep = 1.5 * x - 0.5 * ms + np.log10(365.25)
    resid_kep = m_st["log10_T"].to_numpy(float) - t_kep
    rms_kep = float(np.sqrt(np.mean(resid_kep ** 2)))
    frac_tight = float(np.mean(np.abs(resid_kep) < 0.01))

    print(f"\n[Stellar Mass & Reduced-Form Bias Audit (N={len(m_st)} / {len(m)} with finite st_mass > 0)]")
    print(f"  Var(log10_a)                 = {var_x:.6f}")
    print(f"  Var(log10_M_star)            = {var_m:.6f}  (2.25 * Var(x) = {2.25*var_x:.6f})")
    print(f"  Cov(log10_a, log10_M_star)   = {cov_xm:.6f}")
    print(f"  beta = Cov(x,m) / Var(x)     = {beta:.6f}")
    print(f"  Reduced-form slope 1.5-b/2   = {s_reduced:.6f}")
    print(f"  Astra R^2 bound 9Vx/(9Vx+Vm) = {r2_bound:.6f}  (>= 0.80? {'YES' if r2_bound >= 0.80 else 'NO'})")
    print(f"  Kepler identity RMS (dex)    = {rms_kep:.6f}  (|resid| < 0.01 dex: {100.0*frac_tight:.1f}%)")
    print("=" * 78)


if __name__ == "__main__":
    main()