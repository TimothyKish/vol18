#!/usr/bin/env python3
# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""
AM-VLM-02-R1 Pre-Seal Lake Construction & L1-L4 Audit (NO SCORING).

Performs:
  - L1: Programmatically verifies pysr, juliacall, Julia, and SymbolicRegression.jl versions.
  - L2: Introspects exact PySRRegressor defaults on the installed PySR version.
  - L3: Builds & SHA-256 seals C3_Kepler_Exoplanets (fallback branch: st_mass absent locally)
        from P-Series/fresh_exoplanets_raw.jsonl + P-Series/P2_OrbitalRadius/lake/p2_orbital_radius_source.csv.
  - L4: Verifies C1 (P1b) and P2_SPARC seals intact; builds & SHA-256 seals C2_SPARC_BTFR_TrainOnly
        (84 train galaxies with Vflat_kms > 0; 47 test galaxies hard-excluded & exclusion hashed).

    python scripts_vectorpull/build_am_vlm_02_lakes.py
"""
import hashlib
import inspect
import json
import os
import shutil
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(REPO, "engine_vectorpull"))

from run_pipeline_vectorpull import verify_sealed  # noqa: E402

SKIP_SEAL = {"MANIFEST.sha256.json", "SEAL.json"}


def _sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _seal_lake_dir(lake_name: str, promoted_dir: str, sealed_dir: str, filenames: list[str]) -> tuple[str, dict]:
    os.makedirs(sealed_dir, exist_ok=True)
    for fn in filenames:
        shutil.copy2(os.path.join(promoted_dir, fn), os.path.join(sealed_dir, fn))

    manifest = {}
    for dp, _, files in os.walk(sealed_dir):
        for fn in sorted(files):
            if fn in SKIP_SEAL:
                continue
            fp = os.path.join(dp, fn)
            manifest[os.path.relpath(fp, sealed_dir).replace(os.sep, "/")] = _sha256_file(fp)

    root = hashlib.sha256(json.dumps(manifest, indent=2, sort_keys=True).encode("utf-8")).hexdigest()
    with open(os.path.join(sealed_dir, "MANIFEST.sha256.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, sort_keys=True)
    with open(os.path.join(sealed_dir, "SEAL.json"), "w", encoding="utf-8") as f:
        json.dump({
            "lake": lake_name,
            "sealed_utc": datetime.now(timezone.utc).isoformat(),
            "root_digest": root,
            "files": sorted(manifest.keys()),
        }, f, indent=2)

    ok, verified_root, problems = verify_sealed(sealed_dir)
    if not ok or verified_root != root:
        raise SystemExit(f"SEAL VERIFY FAILED for {lake_name}: {problems}")
    return root, manifest


def check_l1_and_l2():
    import pysr
    import juliacall
    from pysr import PySRRegressor

    jl = juliacall.Main
    julia_ver = str(jl.seval("string(VERSION)"))
    sr_ver = str(jl.seval(
        'using Pkg; string([p.version for p in values(Pkg.dependencies()) if p.name == "SymbolicRegression"][1])'
    ))

    sig = inspect.signature(PySRRegressor.__init__)
    keys = [
        "binary_operators", "unary_operators", "niterations", "populations",
        "population_size", "ncycles_per_iteration", "maxsize", "maxdepth",
        "parsimony", "complexity_of_operators", "complexity_of_constants",
        "complexity_of_variables", "elementwise_loss", "model_selection",
        "select_k_features", "deterministic", "parallelism",
    ]
    defaults = {}
    for k in keys:
        if k in sig.parameters:
            val = sig.parameters[k].default
            defaults[k] = repr(val)
    return {
        "pysr_version": pysr.__version__,
        "juliacall_version": juliacall.__version__,
        "julia_version": julia_ver,
        "symbolic_regression_jl_version": sr_ver,
        "pysr_defaults": defaults,
    }


def build_c2_btfr_train_only():
    sparc_sealed = os.path.join(REPO, "lakes_vectorpull", "P2_SPARC", "lake", "sealed")
    ok, sparc_root, problems = verify_sealed(sparc_sealed)
    if not ok:
        raise SystemExit(f"C2 ABORT: P2_SPARC seal invalid: {problems}")
    sparc_csv = os.path.join(sparc_sealed, "P2_SPARC_lake.csv")
    sparc_csv_sha = _sha256_file(sparc_csv)

    df = pd.read_csv(sparc_csv)

    # Hard-exclude split == 'test' by predicate; hash ONLY the sorted excluded galaxy names
    excluded_test_gals = sorted(df.loc[df["split"] == "test", "galaxy"].unique().tolist())
    excluded_test_sha = hashlib.sha256(
        json.dumps(excluded_test_gals, separators=(",", ":")).encode("utf-8")
    ).hexdigest()

    # Train split ONLY, 1 row per galaxy, clean-BTFR predicate Vflat_kms > 0
    df_train = df[df["split"] == "train"].copy()
    del df  # drop test rows immediately
    gal_train = df_train.groupby("galaxy", as_index=False).first()
    n_train_total = len(gal_train)

    gal_btfr = gal_train[
        (gal_train["Vflat_kms"] > 0.0) &
        (gal_train["L36_1e9"] > 0.0) &
        (gal_train["MHI_1e9"] >= 0.0)
    ].copy()

    # Units note: L36_1e9 and MHI_1e9 are ALREADY in 10^9 units -> M_bar_1e9 = M_bar / 1e9
    gal_btfr["M_bar_1e9"] = 0.5 * gal_btfr["L36_1e9"] + 1.33 * gal_btfr["MHI_1e9"]
    gal_btfr = gal_btfr[gal_btfr["M_bar_1e9"] > 0.0].copy()
    gal_btfr["log10_Vflat"] = np.log10(gal_btfr["Vflat_kms"].to_numpy(float))
    gal_btfr["log10_Mbar_1e9"] = np.log10(gal_btfr["M_bar_1e9"].to_numpy(float))

    keep_cols = [
        "galaxy", "split", "Q", "T_hubble", "D_mpc", "Inc_deg",
        "L36_1e9", "MHI_1e9", "Vflat_kms", "e_Vflat_kms",
        "M_bar_1e9", "log10_Vflat", "log10_Mbar_1e9",
    ]
    out_df = gal_btfr[keep_cols].sort_values("galaxy").reset_index(drop=True)

    # Deterministic 70/30 galaxy-level train/transfer split INSIDE train-102 (never touches SPARC test-47)
    def _btfr_split(gname: str) -> str:
        hv = hashlib.sha256(f"AM_VLM_02_C2_SPLIT:{gname}".encode("utf-8")).hexdigest()
        return "fit" if (int(hv[:8], 16) % 100) < 70 else "transfer"

    out_df["c2_role"] = out_df["galaxy"].map(_btfr_split)

    lake_name = "C2_SPARC_BTFR_TrainOnly"
    base_dir = os.path.join(REPO, "lakes_vectorpull", lake_name, "lake")
    prom_dir = os.path.join(base_dir, "promoted")
    seal_dir = os.path.join(base_dir, "sealed")
    os.makedirs(prom_dir, exist_ok=True)

    csv_name = "C2_btfr_train_lake.csv"
    out_df.to_csv(os.path.join(prom_dir, csv_name), index=False)

    prov = {
        "lake": lake_name,
        "role": "AM-VLM-02 Control C2 — Baryonic Tully-Fisher (train-102 only; test-47 hard-excluded)",
        "source_lake": "lakes_vectorpull/P2_SPARC/lake/sealed/P2_SPARC_lake.csv",
        "source_root_digest": sparc_root,
        "source_csv_sha256": sparc_csv_sha,
        "firewall": {
            "predicate": "split == 'train' AND Vflat_kms > 0 AND L36_1e9 > 0 AND MHI_1e9 >= 0",
            "excluded_split": "test",
            "excluded_test_galaxies_count": len(excluded_test_gals),
            "excluded_test_galaxies_sha256": excluded_test_sha,
        },
        "derived_columns": {
            "M_bar_1e9": "0.5 * L36_1e9 + 1.33 * MHI_1e9  (already in 10^9 solar units)",
            "log10_Mbar_1e9": "log10(M_bar_1e9)",
            "log10_Vflat": "log10(Vflat_kms)",
        },
        "counts": {
            "sparc_train_galaxies_total": int(n_train_total),
            "c2_rows_final": int(len(out_df)),
            "c2_fit_rows": int((out_df["c2_role"] == "fit").sum()),
            "c2_transfer_rows": int((out_df["c2_role"] == "transfer").sum()),
        },
        "built_utc": datetime.now(timezone.utc).isoformat(),
    }
    with open(os.path.join(prom_dir, "PROVENANCE.json"), "w", encoding="utf-8") as f:
        json.dump(prov, f, indent=2)

    root, manifest = _seal_lake_dir(lake_name, prom_dir, seal_dir, [csv_name, "PROVENANCE.json"])
    return {
        "sparc_root_digest": sparc_root,
        "sparc_csv_sha256": sparc_csv_sha,
        "c2_root_digest": root,
        "c2_csv_sha256": manifest[csv_name],
        "n_rows": len(out_df),
        "n_fit": int((out_df["c2_role"] == "fit").sum()),
        "n_transfer": int((out_df["c2_role"] == "transfer").sum()),
        "excluded_test_count": len(excluded_test_gals),
        "excluded_test_sha256": excluded_test_sha,
    }


def build_c3_kepler_exoplanets():
    per_path = os.path.join(REPO, "P-Series", "fresh_exoplanets_raw.jsonl")
    rad_path = os.path.join(REPO, "P-Series", "P2_OrbitalRadius", "lake", "p2_orbital_radius_source.csv")
    per_sha = _sha256_file(per_path)
    rad_sha = _sha256_file(rad_path)

    # Load period table (JSONL)
    per_rows = []
    with open(per_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            per_rows.append({
                "pl_name": str(obj.get("pl_name", "")).strip(),
                "pl_orbper": obj.get("pl_orbper"),
                "pl_orbeccen": obj.get("pl_orbeccen"),
            })
    df_per = pd.DataFrame(per_rows)
    df_rad = pd.read_csv(rad_path)
    df_rad["pl_name"] = df_rad["pl_name"].astype(str).str.strip()
    df_rad["hostname"] = df_rad["hostname"].astype(str).str.strip()

    # Check programmatically for any stellar mass column
    all_cols = set(df_per.columns) | set(df_rad.columns)
    mstar_cols = [c for c in all_cols if c.lower() in ("st_mass", "m_star", "stellar_mass")]
    branch = "primary_a3_over_Mstar" if mstar_cols else "fallback_reduced_T2_prop_a3"

    # Deduplicate by pl_name (first finite positive entry) and inner-join
    df_per["pl_orbper"] = pd.to_numeric(df_per["pl_orbper"], errors="coerce")
    df_rad["pl_orbsmax"] = pd.to_numeric(df_rad["pl_orbsmax"], errors="coerce")

    df_per = df_per[np.isfinite(df_per["pl_orbper"]) & (df_per["pl_orbper"] > 0.0)].drop_duplicates("pl_name")
    df_rad = df_rad[np.isfinite(df_rad["pl_orbsmax"]) & (df_rad["pl_orbsmax"] > 0.0)].drop_duplicates("pl_name")

    merged = pd.merge(
        df_per[["pl_name", "pl_orbper"]],
        df_rad[["pl_name", "hostname", "pl_orbsmax", "disc_facility"]],
        on="pl_name",
        how="inner",
    )
    merged = merged[merged["hostname"].str.len() > 0].copy()

    # Derived columns (deterministic, engine-native)
    merged["log10_T"] = np.log10(merged["pl_orbper"].to_numpy(float))
    merged["log10_a"] = np.log10(merged["pl_orbsmax"].to_numpy(float))

    # Deterministic 70/30 system-wise (hostname-grouped) fit/transfer split
    def _sys_split(host: str) -> str:
        hv = hashlib.sha256(f"AM_VLM_02_C3_SPLIT:{host}".encode("utf-8")).hexdigest()
        return "fit" if (int(hv[:8], 16) % 100) < 70 else "transfer"

    merged["c3_role"] = merged["hostname"].map(_sys_split)
    out_df = merged[
        ["pl_name", "hostname", "disc_facility", "pl_orbper", "pl_orbsmax", "log10_a", "log10_T", "c3_role"]
    ].sort_values(["hostname", "pl_name"]).reset_index(drop=True)

    lake_name = "C3_Kepler_Exoplanets"
    base_dir = os.path.join(REPO, "lakes_vectorpull", lake_name, "lake")
    prom_dir = os.path.join(base_dir, "promoted")
    seal_dir = os.path.join(base_dir, "sealed")
    os.makedirs(prom_dir, exist_ok=True)

    csv_name = "C3_kepler_lake.csv"
    out_df.to_csv(os.path.join(prom_dir, csv_name), index=False)

    prov = {
        "lake": lake_name,
        "role": "AM-VLM-02 Control C3 — Kepler's Third Law (local P-Series exoplanets; no new pull)",
        "branch_selected": branch,
        "m_star_column_present": bool(mstar_cols),
        "sources": {
            "period_file": "P-Series/fresh_exoplanets_raw.jsonl",
            "period_sha256": per_sha,
            "radius_file": "P-Series/P2_OrbitalRadius/lake/p2_orbital_radius_source.csv",
            "radius_sha256": rad_sha,
        },
        "declared_cuts": [
            "finite positive pl_orbper > 0",
            "finite positive pl_orbsmax > 0",
            "non-empty hostname",
            "inner join on pl_name (unique planet rows)",
        ],
        "derived_columns": {
            "log10_a": "log10(pl_orbsmax)  [AU]",
            "log10_T": "log10(pl_orbper)   [days]",
        },
        "unit_of_independence": "hostname (planetary system)",
        "counts": {
            "n_planets": int(len(out_df)),
            "n_host_systems": int(out_df["hostname"].nunique()),
            "n_fit_planets": int((out_df["c3_role"] == "fit").sum()),
            "n_transfer_planets": int((out_df["c3_role"] == "transfer").sum()),
            "n_fit_systems": int(out_df.loc[out_df["c3_role"] == "fit", "hostname"].nunique()),
            "n_transfer_systems": int(out_df.loc[out_df["c3_role"] == "transfer", "hostname"].nunique()),
        },
        "built_utc": datetime.now(timezone.utc).isoformat(),
    }
    with open(os.path.join(prom_dir, "PROVENANCE.json"), "w", encoding="utf-8") as f:
        json.dump(prov, f, indent=2)

    root, manifest = _seal_lake_dir(lake_name, prom_dir, seal_dir, [csv_name, "PROVENANCE.json"])
    return {
        "branch": branch,
        "m_star_present": bool(mstar_cols),
        "c3_root_digest": root,
        "c3_csv_sha256": manifest[csv_name],
        "n_planets": len(out_df),
        "n_systems": int(out_df["hostname"].nunique()),
        "n_fit": int((out_df["c3_role"] == "fit").sum()),
        "n_transfer": int((out_df["c3_role"] == "transfer").sum()),
    }


def main():
    # L1 + L2
    tc = check_l1_and_l2()

    # C1 verify
    p1b_sealed = os.path.join(REPO, "lakes_vectorpull", "P1b_Gaia_Cepheids_Wesenheit", "lake", "sealed")
    ok1, p1b_root, prob1 = verify_sealed(p1b_sealed)
    if not ok1:
        raise SystemExit(f"C1 P1b SEAL FAILED: {prob1}")
    p1b_csv_sha = _sha256_file(os.path.join(p1b_sealed, "P1b_lake.csv"))

    # L4: C2 build & seal
    c2 = build_c2_btfr_train_only()

    # L3: C3 build & seal
    c3 = build_c3_kepler_exoplanets()

    print("=" * 78)
    print("AM-VLM-02-R1 PRE-SEAL SETUP REPORT (L1-L4) — ZERO SCORING EXECUTED")
    print("=" * 78)
    print(f"[L1] pysr                  : {tc['pysr_version']}")
    print(f"[L1] juliacall             : {tc['juliacall_version']}")
    print(f"[L1] Julia                 : {tc['julia_version']}")
    print(f"[L1] SymbolicRegression.jl : {tc['symbolic_regression_jl_version']}")
    print("\n[L2] PySRRegressor Installed Defaults (PySR " + tc["pysr_version"] + "):")
    for k, v in tc["pysr_defaults"].items():
        print(f"     {k:26s} = {v}")
    print("\n[L3] C3_Kepler_Exoplanets (SEALED):")
    print(f"     m_star present        : {c3['m_star_present']}")
    print(f"     branch selected       : {c3['branch']}")
    print(f"     planets / systems     : {c3['n_planets']} planets across {c3['n_systems']} host systems (fit={c3['n_fit']}, transfer={c3['n_transfer']})")
    print(f"     C3_kepler_lake.csv    : {c3['c3_csv_sha256']}")
    print(f"     C3 root_digest        : {c3['c3_root_digest']}")
    print("\n[L4] C1 & C2 Seal Confirmations:")
    print(f"     C1 P1b_lake.csv       : {p1b_csv_sha}")
    print(f"     C1 P1b root_digest    : {p1b_root}")
    print(f"     P2_SPARC_lake.csv     : {c2['sparc_csv_sha256']}")
    print(f"     P2_SPARC root_digest  : {c2['sparc_root_digest']}")
    print(f"     C2 BTFR train rows    : {c2['n_rows']} galaxies (fit={c2['n_fit']}, transfer={c2['n_transfer']})")
    print(f"     C2 excluded test-47   : {c2['excluded_test_count']} galaxies (sha256={c2['excluded_test_sha256']})")
    print(f"     C2_btfr_train_lake.csv: {c2['c2_csv_sha256']}")
    print(f"     C2 root_digest        : {c2['c2_root_digest']}")
    print("=" * 78)


if __name__ == "__main__":
    main()