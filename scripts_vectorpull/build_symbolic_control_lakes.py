#!/usr/bin/env python3
# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""
Pre-seal builder and SHA-256 sealer for the four symbolic-regression positive
control lakes (C1 Cepheid Leavitt, C2 SPARC BTFR Train-Only, C3 Exoplanet
Kepler Transformation Fixture, and C4 SPARC Planted-Law Control).

Standing guarantees:
  - Historical Vol 15/16 sealed lakes (P1b_Gaia_Cepheids_Wesenheit, P2_SPARC)
    are read strictly read-only and never mutated.
  - Every control lake receives two fixed-seed pseudo-random nuisance features
    (nuis_1, nuis_2 ~ N(0, 1)) hashed directly into the sealed CSV so any
    surviving term involving a nuisance column is an unambiguous hallucination.
  - Full 64-hex SHA-256 partition hashes (selected IDs + excluded IDs) and an
    explicit 47-galaxy disjointness assertion against normalized SPARC test IDs
    are enforced before any value access.
  - Zero symbolic-regression scoring is executed by this script.

    python scripts_vectorpull/build_symbolic_control_lakes.py
"""
import hashlib
import io
import json
import os
import shutil
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd
import requests

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(REPO, "engine_vectorpull"))

from run_pipeline_vectorpull import verify_sealed  # noqa: E402

SKIP_SEAL = {"MANIFEST.sha256.json", "SEAL.json"}

# Pre-registered fixed seeds for nuisance columns and C4 synthetic target
NUISANCE_SEEDS = {
    "C1_Cepheid_Leavitt_Control": 10101,
    "C2_SPARC_BTFR_TrainOnly": 20202,
    "C3_Kepler_Exoplanets": 30303,
    "C4_SPARC_Planted_Law": 40404,
}
C4_TARGET_NOISE_SEED = 40499
C4_PLANTED_COEFF = 0.12
C4_PLANTED_SIGMA_DEX = 0.0457  # Vol 16 SPARC Arm B error-deconvolved intrinsic scatter

TAP_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
TAP_QUERY = (
    "select pl_name,hostname,discoverymethod,pl_orbper,pl_orbsmax,"
    "pl_orbsmaxerr1,pl_orbsmax_reflink,st_mass,st_masserr1,pl_controv_flag "
    "from pscomppars"
)


def _sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _sha256_id_list(ids: list) -> str:
    norm = sorted(str(x).strip() for x in ids)
    blob = json.dumps(norm, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def _normalize_gal_id(name: str) -> str:
    return "".join(str(name).strip().upper().split())


def _seal_lake_dir(lake_name: str, promoted_dir: str, sealed_dir: str, filenames: list[str]) -> tuple[str, dict]:
    if os.path.isdir(sealed_dir):
        shutil.rmtree(sealed_dir)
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


def _add_nuisance_columns(df: pd.DataFrame, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(int(seed))
    out = df.copy()
    out["nuis_1"] = rng.normal(0.0, 1.0, size=len(out))
    out["nuis_2"] = rng.normal(0.0, 1.0, size=len(out))
    return out


def _ols_fit_diagnostic(df_fit: pd.DataFrame, features: list[str], target: str) -> dict:
    """Read-only affine OLS baseline on the FIT partition only (diagnostic only; never touches transfer)."""
    X = df_fit[features].to_numpy(float)
    y = df_fit[target].to_numpy(float)
    A = np.column_stack([X, np.ones(len(y), dtype=float)])
    coef, _, _, _ = np.linalg.lstsq(A, y, rcond=None)
    pred = A @ coef
    v = float(np.var(y))
    r2 = 0.0 if v == 0.0 else float(1.0 - np.var(y - pred) / v)
    return {
        "n_fit": int(len(y)),
        "intercept": round(float(coef[-1]), 6),
        "coefficients": {f: round(float(c), 6) for f, c in zip(features, coef[:-1])},
        "r2_fit_ols": round(r2, 6),
        "note": "Fit-partition affine diagnostic only; cannot select, rescue, or retune symbolic regression.",
    }


def _load_sparc_train_with_firewall() -> tuple[pd.DataFrame, dict]:
    """Load P2_SPARC sealed CSV, assert 47-galaxy test disjointness on normalized IDs
    before any value access, and return ONLY split == 'train' rows plus full partition hashes."""
    sparc_sealed = os.path.join(REPO, "lakes_vectorpull", "P2_SPARC", "lake", "sealed")
    ok, sparc_root, problems = verify_sealed(sparc_sealed)
    if not ok:
        raise SystemExit(f"SPARC SEAL INVALID: {problems}")
    sparc_csv = os.path.join(sparc_sealed, "P2_SPARC_lake.csv")
    sparc_csv_sha = _sha256_file(sparc_csv)

    # Read ONLY galaxy and split columns first to assert disjointness before any value access
    id_df = pd.read_csv(sparc_csv, usecols=["galaxy", "split"])
    train_raw_ids = sorted(id_df.loc[id_df["split"] == "train", "galaxy"].unique().tolist())
    test_raw_ids = sorted(id_df.loc[id_df["split"] == "test", "galaxy"].unique().tolist())

    train_norm = {_normalize_gal_id(g) for g in train_raw_ids}
    test_norm = {_normalize_gal_id(g) for g in test_raw_ids}
    overlap = train_norm & test_norm
    if overlap:
        raise SystemExit(f"FIREWALL VIOLATION: normalized train/test galaxy overlap: {sorted(overlap)}")
    if len(train_raw_ids) != 102 or len(test_raw_ids) != 47:
        raise SystemExit(f"UNEXPECTED SPARC PARTITION: train={len(train_raw_ids)}, test={len(test_raw_ids)}")

    # Now load full table and immediately drop test rows
    df_all = pd.read_csv(sparc_csv)
    df_train = df_all[df_all["split"] == "train"].copy().reset_index(drop=True)
    del df_all

    # Double-check normalized IDs of loaded frame against locked test-47 set
    loaded_norm = {_normalize_gal_id(g) for g in df_train["galaxy"].unique()}
    assert loaded_norm.isdisjoint(test_norm), "FIREWALL VIOLATION: test galaxy leaked into train frame!"

    firewall_meta = {
        "source_lake": "lakes_vectorpull/P2_SPARC/lake/sealed/P2_SPARC_lake.csv",
        "source_root_digest": sparc_root,
        "source_csv_sha256": sparc_csv_sha,
        "sparc_quality_cut_lineage": "175 SPARC galaxies -> 149 after McGaugh+2016 quality cuts (26 rejected) -> 102 train / 47 held-out test",
        "train_102_count": len(train_raw_ids),
        "train_102_ids_sha256": _sha256_id_list(train_raw_ids),
        "excluded_test_47_count": len(test_raw_ids),
        "excluded_test_47_ids_sha256": _sha256_id_list(test_raw_ids),
        "disjointness_verified_normalized_ids": True,
    }
    return df_train, firewall_meta


def build_c1_cepheid_control() -> dict:
    p1b_sealed = os.path.join(REPO, "lakes_vectorpull", "P1b_Gaia_Cepheids_Wesenheit", "lake", "sealed")
    ok, p1b_root, problems = verify_sealed(p1b_sealed)
    if not ok:
        raise SystemExit(f"C1 ABORT: P1b seal invalid: {problems}")
    p1b_csv = os.path.join(p1b_sealed, "P1b_lake.csv")
    p1b_csv_sha = _sha256_file(p1b_csv)

    df = pd.read_csv(p1b_csv).sort_values("source_id").reset_index(drop=True)
    df = _add_nuisance_columns(df, NUISANCE_SEEDS["C1_Cepheid_Leavitt_Control"])

    def _c1_split(sid) -> str:
        hv = hashlib.sha256(f"SYMBOLIC_CTRL_C1_SPLIT:{int(sid)}".encode("utf-8")).hexdigest()
        return "fit" if (int(hv[:8], 16) % 100) < 70 else "transfer"

    df["ctrl_role"] = df["source_id"].map(_c1_split)

    fit_ids = df.loc[df["ctrl_role"] == "fit", "source_id"].tolist()
    tr_ids = df.loc[df["ctrl_role"] == "transfer", "source_id"].tolist()

    lake_name = "C1_Cepheid_Leavitt_Control"
    base_dir = os.path.join(REPO, "lakes_vectorpull", lake_name, "lake")
    prom_dir = os.path.join(base_dir, "promoted")
    seal_dir = os.path.join(base_dir, "sealed")
    os.makedirs(prom_dir, exist_ok=True)

    csv_name = "C1_cepheid_control_lake.csv"
    df.to_csv(os.path.join(prom_dir, csv_name), index=False)

    ols_diag = _ols_fit_diagnostic(df[df["ctrl_role"] == "fit"], ["log10_P", "nuis_1", "nuis_2"], "abs_W_G")

    prov = {
        "lake": lake_name,
        "role": "Symbolic recovery primary control C1 — Gaia DR3 Fundamental Cepheids (Wesenheit W_G) with two pre-registered nuisance features",
        "source_lake": "lakes_vectorpull/P1b_Gaia_Cepheids_Wesenheit/lake/sealed/P1b_lake.csv",
        "source_root_digest": p1b_root,
        "source_csv_sha256": p1b_csv_sha,
        "features_X": ["log10_P", "nuis_1", "nuis_2"],
        "target_y": "abs_W_G",
        "nuisance_seed": NUISANCE_SEEDS[lake_name],
        "split_recipe": "Deterministic SHA-256 on source_id ('SYMBOLIC_CTRL_C1_SPLIT:' + source_id)[:8] % 100 < 70 -> fit else transfer",
        "unit_of_independence": "source_id (star)",
        "counts": {
            "total": int(len(df)),
            "fit": int(len(fit_ids)),
            "transfer": int(len(tr_ids)),
        },
        "partition_hashes": {
            "fit_ids_sha256": _sha256_id_list(fit_ids),
            "transfer_ids_sha256": _sha256_id_list(tr_ids),
        },
        "fit_affine_baseline_diagnostic": ols_diag,
        "built_utc": datetime.now(timezone.utc).isoformat(),
    }
    with open(os.path.join(prom_dir, "PROVENANCE.json"), "w", encoding="utf-8") as f:
        json.dump(prov, f, indent=2)

    root, manifest = _seal_lake_dir(lake_name, prom_dir, seal_dir, [csv_name, "PROVENANCE.json"])
    return {
        "lake": lake_name,
        "csv_file": csv_name,
        "csv_sha256": manifest[csv_name],
        "root_digest": root,
        "source_csv_sha256": p1b_csv_sha,
        "source_root_digest": p1b_root,
        "nuisance_seed": NUISANCE_SEEDS[lake_name],
        "counts": prov["counts"],
        "partition_hashes": prov["partition_hashes"],
        "fit_ols": ols_diag,
    }


def build_c2_btfr_control(df_sparc_train: pd.DataFrame, fw_meta: dict) -> dict:
    gal_train = df_sparc_train.groupby("galaxy", as_index=False).first().sort_values("galaxy").reset_index(drop=True)
    mask_keep = (gal_train["Vflat_kms"] > 0.0) & (gal_train["L36_1e9"] > 0.0) & (gal_train["MHI_1e9"] >= 0.0)

    excluded_train_no_vflat = sorted(gal_train.loc[~mask_keep, "galaxy"].tolist())
    gal_btfr = gal_train.loc[mask_keep].copy().reset_index(drop=True)

    # L36_1e9 and MHI_1e9 are already in 10^9 solar units
    gal_btfr["M_bar_1e9"] = 0.5 * gal_btfr["L36_1e9"] + 1.33 * gal_btfr["MHI_1e9"]
    gal_btfr["log10_Vflat"] = np.log10(gal_btfr["Vflat_kms"].to_numpy(float))
    gal_btfr["log10_Mbar_1e9"] = np.log10(gal_btfr["M_bar_1e9"].to_numpy(float))

    lake_name = "C2_SPARC_BTFR_TrainOnly"
    gal_btfr = _add_nuisance_columns(gal_btfr, NUISANCE_SEEDS[lake_name])

    def _c2_split(gname: str) -> str:
        hv = hashlib.sha256(f"SYMBOLIC_CTRL_C2_SPLIT:{gname}".encode("utf-8")).hexdigest()
        return "fit" if (int(hv[:8], 16) % 100) < 70 else "transfer"

    gal_btfr["ctrl_role"] = gal_btfr["galaxy"].map(_c2_split)

    keep_cols = [
        "galaxy", "split", "Q", "T_hubble", "D_mpc", "Inc_deg",
        "L36_1e9", "MHI_1e9", "Vflat_kms", "e_Vflat_kms",
        "M_bar_1e9", "log10_Vflat", "log10_Mbar_1e9",
        "nuis_1", "nuis_2", "ctrl_role",
    ]
    out_df = gal_btfr[keep_cols].sort_values("galaxy").reset_index(drop=True)
    selected_ids = out_df["galaxy"].tolist()
    fit_ids = out_df.loc[out_df["ctrl_role"] == "fit", "galaxy"].tolist()
    tr_ids = out_df.loc[out_df["ctrl_role"] == "transfer", "galaxy"].tolist()

    base_dir = os.path.join(REPO, "lakes_vectorpull", lake_name, "lake")
    prom_dir = os.path.join(base_dir, "promoted")
    seal_dir = os.path.join(base_dir, "sealed")
    os.makedirs(prom_dir, exist_ok=True)

    csv_name = "C2_btfr_train_lake.csv"
    out_df.to_csv(os.path.join(prom_dir, csv_name), index=False)

    ols_diag = _ols_fit_diagnostic(out_df[out_df["ctrl_role"] == "fit"], ["log10_Vflat", "nuis_1", "nuis_2"], "log10_Mbar_1e9")

    prov = {
        "lake": lake_name,
        "role": "Symbolic recovery generalization control C2 — Baryonic Tully-Fisher on SPARC train-102 only (test-47 hard-excluded) with two nuisance features",
        "published_reference": {
            "citation": "Lelli, McGaugh, Schombert, Desmond & Katz (2019), MNRAS 484, 3267, Table 1",
            "velocity_definition": "V_f (V_flat)",
            "upsilon_star_3p6um": 0.5,
            "slope": 3.85,
            "slope_err": 0.09,
        },
        "firewall": fw_meta,
        "features_X": ["log10_Vflat", "nuis_1", "nuis_2"],
        "target_y": "log10_Mbar_1e9",
        "nuisance_seed": NUISANCE_SEEDS[lake_name],
        "split_recipe": "Deterministic SHA-256 on galaxy ('SYMBOLIC_CTRL_C2_SPLIT:' + galaxy)[:8] % 100 < 70 -> fit else transfer (strictly within train-102)",
        "unit_of_independence": "galaxy",
        "counts": {
            "sparc_train_total": int(len(gal_train)),
            "excluded_train_no_vflat": int(len(excluded_train_no_vflat)),
            "selected_total": int(len(out_df)),
            "fit": int(len(fit_ids)),
            "transfer": int(len(tr_ids)),
        },
        "partition_hashes": {
            "selected_84_ids_sha256": _sha256_id_list(selected_ids),
            "excluded_train_18_ids_sha256": _sha256_id_list(excluded_train_no_vflat),
            "excluded_test_47_ids_sha256": fw_meta["excluded_test_47_ids_sha256"],
            "fit_ids_sha256": _sha256_id_list(fit_ids),
            "transfer_ids_sha256": _sha256_id_list(tr_ids),
        },
        "fit_affine_baseline_diagnostic": ols_diag,
        "built_utc": datetime.now(timezone.utc).isoformat(),
    }
    with open(os.path.join(prom_dir, "PROVENANCE.json"), "w", encoding="utf-8") as f:
        json.dump(prov, f, indent=2)

    root, manifest = _seal_lake_dir(lake_name, prom_dir, seal_dir, [csv_name, "PROVENANCE.json"])
    return {
        "lake": lake_name,
        "csv_file": csv_name,
        "csv_sha256": manifest[csv_name],
        "root_digest": root,
        "nuisance_seed": NUISANCE_SEEDS[lake_name],
        "counts": prov["counts"],
        "partition_hashes": prov["partition_hashes"],
        "fit_ols": ols_diag,
    }


def build_c3_kepler_control() -> dict:
    per_path = os.path.join(REPO, "P-Series", "fresh_exoplanets_raw.jsonl")
    rad_path = os.path.join(REPO, "P-Series", "P2_OrbitalRadius", "lake", "p2_orbital_radius_source.csv")
    per_sha = _sha256_file(per_path)
    rad_sha = _sha256_file(rad_path)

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
            })
    df_per = pd.DataFrame(per_rows)
    df_rad = pd.read_csv(rad_path)
    df_rad["pl_name"] = df_rad["pl_name"].astype(str).str.strip()
    df_rad["hostname"] = df_rad["hostname"].astype(str).str.strip()

    df_per["pl_orbper"] = pd.to_numeric(df_per["pl_orbper"], errors="coerce")
    df_rad["pl_orbsmax"] = pd.to_numeric(df_rad["pl_orbsmax"], errors="coerce")
    df_per = df_per[np.isfinite(df_per["pl_orbper"]) & (df_per["pl_orbper"] > 0.0)].drop_duplicates("pl_name")
    df_rad = df_rad[np.isfinite(df_rad["pl_orbsmax"]) & (df_rad["pl_orbsmax"] > 0.0)].drop_duplicates("pl_name")

    local_m = pd.merge(
        df_per[["pl_name", "pl_orbper"]],
        df_rad[["pl_name", "hostname", "pl_orbsmax", "disc_facility"]],
        on="pl_name",
        how="inner",
    )
    local_m = local_m[local_m["hostname"].str.len() > 0].copy()

    # Pull st_mass and provenance fields from NASA Exoplanet Archive pscomppars
    r = requests.get(TAP_URL, params={"query": TAP_QUERY, "format": "csv"}, timeout=60)
    r.raise_for_status()
    tap = pd.read_csv(io.StringIO(r.text))
    tap["pl_name"] = tap["pl_name"].astype(str).str.strip()
    tap["st_mass"] = pd.to_numeric(tap["st_mass"], errors="coerce")
    tap["pl_controv_flag"] = pd.to_numeric(tap["pl_controv_flag"], errors="coerce").fillna(0).astype(int)

    merged = pd.merge(
        local_m,
        tap[["pl_name", "discoverymethod", "st_mass", "pl_orbsmax_reflink", "pl_controv_flag"]].drop_duplicates("pl_name"),
        on="pl_name",
        how="inner",
    )
    n_before_cuts = len(merged)
    merged = merged[
        np.isfinite(merged["st_mass"]) & (merged["st_mass"] > 0.0) & (merged["pl_controv_flag"] == 0)
    ].copy()

    merged["log10_T"] = np.log10(merged["pl_orbper"].to_numpy(float))
    merged["log10_a"] = np.log10(merged["pl_orbsmax"].to_numpy(float))
    merged["log10_M_star"] = np.log10(merged["st_mass"].to_numpy(float))

    # Exact covariance statistics for the provenance record
    x = merged["log10_a"].to_numpy(float)
    ms = merged["log10_M_star"].to_numpy(float)
    var_x = float(np.var(x, ddof=1))
    var_m = float(np.var(ms, ddof=1))
    cov_xm = float(np.cov(x, ms, ddof=1)[0, 1])
    beta = cov_xm / var_x
    r2_bound_reduced = (9.0 * var_x) / (9.0 * var_x + var_m)

    lake_name = "C3_Kepler_Exoplanets"
    merged = merged.sort_values(["hostname", "pl_name"]).reset_index(drop=True)
    merged = _add_nuisance_columns(merged, NUISANCE_SEEDS[lake_name])

    def _c3_split(host: str) -> str:
        hv = hashlib.sha256(f"SYMBOLIC_CTRL_C3_SPLIT:{host}".encode("utf-8")).hexdigest()
        return "fit" if (int(hv[:8], 16) % 100) < 70 else "transfer"

    merged["ctrl_role"] = merged["hostname"].map(_c3_split)

    out_cols = [
        "pl_name", "hostname", "discoverymethod", "disc_facility",
        "pl_orbper", "pl_orbsmax", "st_mass",
        "log10_a", "log10_M_star", "log10_T",
        "nuis_1", "nuis_2", "ctrl_role",
    ]
    out_df = merged[out_cols].reset_index(drop=True)
    fit_hosts = sorted(out_df.loc[out_df["ctrl_role"] == "fit", "hostname"].unique().tolist())
    tr_hosts = sorted(out_df.loc[out_df["ctrl_role"] == "transfer", "hostname"].unique().tolist())

    base_dir = os.path.join(REPO, "lakes_vectorpull", lake_name, "lake")
    prom_dir = os.path.join(base_dir, "promoted")
    seal_dir = os.path.join(base_dir, "sealed")
    os.makedirs(prom_dir, exist_ok=True)

    csv_name = "C3_kepler_lake.csv"
    out_df.to_csv(os.path.join(prom_dir, csv_name), index=False)

    ols_diag = _ols_fit_diagnostic(
        out_df[out_df["ctrl_role"] == "fit"],
        ["log10_a", "log10_M_star", "nuis_1", "nuis_2"],
        "log10_T",
    )

    transit_rv_frac = float(out_df["discoverymethod"].isin(["Transit", "Radial Velocity"]).mean())

    prov = {
        "lake": lake_name,
        "role": "Symbolic recovery control C3 — Two-feature Kepler third-law algebraic transformation-recovery fixture (with two nuisance features)",
        "epistemic_scope_flag": "transformation_recovery_fixture_NOT_independent_geometric_measurement",
        "epistemic_scope_reason": (
            f"{100.0 * transit_rv_frac:.1f}% of rows are Transit or Radial Velocity discoveries in NASA Exoplanet Archive "
            "pscomppars, where literature pl_orbsmax is computed from pl_orbper and stellar mass via Kepler's third law. "
            "Consequently, recovering log10_T = 1.5*log10_a - 0.5*log10_M_star + c validates two-feature symbolic transformation "
            "recovery and nuisance rejection, not an independent physical measurement of semi-major axis."
        ),
        "branch_selected": "primary_two_feature_a3_over_Mstar",
        "sources": {
            "period_file": "P-Series/fresh_exoplanets_raw.jsonl",
            "period_sha256": per_sha,
            "radius_file": "P-Series/P2_OrbitalRadius/lake/p2_orbital_radius_source.csv",
            "radius_sha256": rad_sha,
            "stellar_mass_source": "NASA Exoplanet Archive TAP pscomppars (st_mass, pl_controv_flag == 0)",
        },
        "declared_cuts": [
            "finite positive pl_orbper > 0",
            "finite positive pl_orbsmax > 0",
            "finite positive st_mass > 0",
            "pl_controv_flag == 0 (non-controversial confirmed planets)",
            "non-empty hostname; unique pl_name",
        ],
        "covariance_audit": {
            "var_log10_a": round(var_x, 6),
            "var_log10_M_star": round(var_m, 6),
            "cov_log10_a_M_star": round(cov_xm, 6),
            "beta_cov_over_var_x": round(beta, 6),
            "reduced_form_implied_slope_1p5_minus_beta_over_2": round(1.5 - 0.5 * beta, 6),
            "reduced_form_population_r2_bound": round(r2_bound_reduced, 6),
        },
        "features_X": ["log10_a", "log10_M_star", "nuis_1", "nuis_2"],
        "target_y": "log10_T",
        "nuisance_seed": NUISANCE_SEEDS[lake_name],
        "split_recipe": "Deterministic SHA-256 on hostname ('SYMBOLIC_CTRL_C3_SPLIT:' + hostname)[:8] % 100 < 70 -> fit else transfer",
        "unit_of_independence": "hostname (planetary system)",
        "counts": {
            "matched_before_controv_and_stmass_cut": int(n_before_cuts),
            "n_planets": int(len(out_df)),
            "n_host_systems": int(out_df["hostname"].nunique()),
            "fit_planets": int((out_df["ctrl_role"] == "fit").sum()),
            "transfer_planets": int((out_df["ctrl_role"] == "transfer").sum()),
            "fit_systems": int(len(fit_hosts)),
            "transfer_systems": int(len(tr_hosts)),
        },
        "partition_hashes": {
            "fit_hosts_sha256": _sha256_id_list(fit_hosts),
            "transfer_hosts_sha256": _sha256_id_list(tr_hosts),
        },
        "fit_affine_baseline_diagnostic": ols_diag,
        "built_utc": datetime.now(timezone.utc).isoformat(),
    }
    with open(os.path.join(prom_dir, "PROVENANCE.json"), "w", encoding="utf-8") as f:
        json.dump(prov, f, indent=2)

    root, manifest = _seal_lake_dir(lake_name, prom_dir, seal_dir, [csv_name, "PROVENANCE.json"])
    return {
        "lake": lake_name,
        "csv_file": csv_name,
        "csv_sha256": manifest[csv_name],
        "root_digest": root,
        "nuisance_seed": NUISANCE_SEEDS[lake_name],
        "counts": prov["counts"],
        "partition_hashes": prov["partition_hashes"],
        "covariance_audit": prov["covariance_audit"],
        "fit_ols": ols_diag,
    }


def build_c4_sparc_planted_law(df_sparc_train: pd.DataFrame, fw_meta: dict) -> dict:
    """Build C4: real SPARC train-102 radial features (d=4) + 2 nuisance columns (d=6 total)
    with a synthetic 1-constant planted law at Vol 16 Arm B intrinsic scatter (0.0457 dex),
    split strictly by galaxy into 55 fit / 47 transfer galaxies (matching Part II's n_test=47)."""
    df = df_sparc_train.sort_values(["galaxy", "R_kpc"]).reset_index(drop=True)
    df["log10_g_bar"] = np.log10(df["g_bar"].to_numpy(float))
    df["log10_surface_brightness"] = np.log10(np.clip(df["surface_brightness"].to_numpy(float), 1e-6, None))

    lake_name = "C4_SPARC_Planted_Law"
    df = _add_nuisance_columns(df, NUISANCE_SEEDS[lake_name])

    # Synthetic planted target: y = 0.12 * gas_fraction + N(0, 0.0457)
    rng_y = np.random.default_rng(C4_TARGET_NOISE_SEED)
    signal = C4_PLANTED_COEFF * df["gas_fraction"].to_numpy(float)
    noise = rng_y.normal(0.0, C4_PLANTED_SIGMA_DEX, size=len(df))
    df["y_planted_dex"] = signal + noise

    # Deterministic galaxy-level split into EXACTLY 55 fit / 47 transfer galaxies inside train-102
    gals = sorted(df["galaxy"].unique().tolist())
    ranked = sorted(
        gals,
        key=lambda g: hashlib.sha256(f"SYMBOLIC_CTRL_C4_SPLIT:{g}".encode("utf-8")).hexdigest(),
    )
    fit_gals = set(ranked[:55])
    tr_gals = set(ranked[55:])
    assert len(fit_gals) == 55 and len(tr_gals) == 47
    df["ctrl_role"] = df["galaxy"].map(lambda g: "fit" if g in fit_gals else "transfer")

    out_cols = [
        "galaxy", "R_kpc",
        "log10_g_bar", "radius_norm", "log10_surface_brightness", "gas_fraction",
        "nuis_1", "nuis_2", "y_planted_dex", "ctrl_role",
    ]
    out_df = df[out_cols].reset_index(drop=True)

    base_dir = os.path.join(REPO, "lakes_vectorpull", lake_name, "lake")
    prom_dir = os.path.join(base_dir, "promoted")
    seal_dir = os.path.join(base_dir, "sealed")
    os.makedirs(prom_dir, exist_ok=True)

    csv_name = "C4_sparc_planted_lake.csv"
    out_df.to_csv(os.path.join(prom_dir, csv_name), index=False)

    feats = ["log10_g_bar", "radius_norm", "log10_surface_brightness", "gas_fraction", "nuis_1", "nuis_2"]
    ols_diag = _ols_fit_diagnostic(out_df[out_df["ctrl_role"] == "fit"], feats, "y_planted_dex")

    prov = {
        "lake": lake_name,
        "role": "Symbolic recovery dimension-matched control C4 — real SPARC train-102 features (d=4) + 2 nuisance columns (d=6 total) with a synthetic 1-constant planted law at Vol 16 intrinsic scatter",
        "firewall": fw_meta,
        "planted_law": {
            "formula": f"y_planted_dex = {C4_PLANTED_COEFF} * gas_fraction + Normal(0, {C4_PLANTED_SIGMA_DEX})",
            "true_active_feature": "gas_fraction",
            "true_coefficient": C4_PLANTED_COEFF,
            "noise_sigma_dex": C4_PLANTED_SIGMA_DEX,
            "noise_seed": C4_TARGET_NOISE_SEED,
        },
        "features_X": feats,
        "target_y": "y_planted_dex",
        "nuisance_seed": NUISANCE_SEEDS[lake_name],
        "split_recipe": "Deterministic SHA-256 rank sort on train-102 galaxy names ('SYMBOLIC_CTRL_C4_SPLIT:' + galaxy); first 55 galaxies -> fit, remaining 47 galaxies -> transfer (exact match to Part II n_test=47)",
        "unit_of_independence": "galaxy",
        "counts": {
            "galaxies_total": 102,
            "galaxies_fit": 55,
            "galaxies_transfer": 47,
            "rows_total": int(len(out_df)),
            "rows_fit": int((out_df["ctrl_role"] == "fit").sum()),
            "rows_transfer": int((out_df["ctrl_role"] == "transfer").sum()),
        },
        "partition_hashes": {
            "fit_55_galaxies_sha256": _sha256_id_list(list(fit_gals)),
            "transfer_47_galaxies_sha256": _sha256_id_list(list(tr_gals)),
            "excluded_sparc_test_47_ids_sha256": fw_meta["excluded_test_47_ids_sha256"],
        },
        "fit_affine_baseline_diagnostic": ols_diag,
        "built_utc": datetime.now(timezone.utc).isoformat(),
    }
    with open(os.path.join(prom_dir, "PROVENANCE.json"), "w", encoding="utf-8") as f:
        json.dump(prov, f, indent=2)

    root, manifest = _seal_lake_dir(lake_name, prom_dir, seal_dir, [csv_name, "PROVENANCE.json"])
    return {
        "lake": lake_name,
        "csv_file": csv_name,
        "csv_sha256": manifest[csv_name],
        "root_digest": root,
        "nuisance_seed": NUISANCE_SEEDS[lake_name],
        "target_noise_seed": C4_TARGET_NOISE_SEED,
        "counts": prov["counts"],
        "partition_hashes": prov["partition_hashes"],
        "fit_ols": ols_diag,
    }


def main():
    df_sparc_train, fw_meta = _load_sparc_train_with_firewall()
    c1 = build_c1_cepheid_control()
    c2 = build_c2_btfr_control(df_sparc_train, fw_meta)
    c3 = build_c3_kepler_control()
    c4 = build_c4_sparc_planted_law(df_sparc_train, fw_meta)

    summary = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "sparc_firewall": fw_meta,
        "controls": {"C1": c1, "C2": c2, "C3": c3, "C4": c4},
    }
    out_summary = os.path.join(REPO, "runs", "symbolic_control_lakes_manifest.json")
    os.makedirs(os.path.dirname(out_summary), exist_ok=True)
    with open(out_summary, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("=" * 80)
    print("SYMBOLIC RECOVERY CONTROL LAKES — SEALED MANIFEST (FULL 64-HEX DIGESTS)")
    print("=" * 80)
    print(f"[SPARC FIREWALL] {fw_meta['sparc_quality_cut_lineage']}")
    print(f"  P2_SPARC_lake.csv   : {fw_meta['source_csv_sha256']}")
    print(f"  P2_SPARC root       : {fw_meta['source_root_digest']}")
    print(f"  train-102 IDs sha256: {fw_meta['train_102_ids_sha256']}")
    print(f"  test-47   IDs sha256: {fw_meta['excluded_test_47_ids_sha256']}")
    print(f"  47-disjoint verified: {fw_meta['disjointness_verified_normalized_ids']}")

    for tag, d in [("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4)]:
        print(f"\n[{tag}] {d['lake']}  (nuisance_seed={d['nuisance_seed']})")
        print(f"  CSV sha256          : {d['csv_sha256']}")
        print(f"  Root digest         : {d['root_digest']}")
        print(f"  Counts              : {d['counts']}")
        for pk, pv in d["partition_hashes"].items():
            print(f"  {pk:28s}: {pv}")
        print(f"  Fit-only OLS diag   : R2={d['fit_ols']['r2_fit_ols']} | coefs={d['fit_ols']['coefficients']} | b={d['fit_ols']['intercept']}")

    print(f"\nManifest saved -> runs/symbolic_control_lakes_manifest.json")
    print("=" * 80)


if __name__ == "__main__":
    main()