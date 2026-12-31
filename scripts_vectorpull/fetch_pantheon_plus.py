"""Gated fetcher and public-covariance split planner for the Pantheon+ lake.

Enforces the pre-registration firewall:
  - Default mode refuses to download or ingest Pantheon+ magnitudes while
    `declaration_sealed` is False or `doi` is empty, emitting a timestamped
    JSON refusal receipt.
  - `--plan-split` mode streams ONLY the public covariance matrix and
    non-magnitude design columns (CID, IDSURVEY, zHD, IS_CALIBRATOR, diagonal
    error) in memory—magnitudes are strictly masked and no raw data file is
    written to disk—to deterministically select the smallest `fit_fraction`
    meeting `target_free_dim_margin`.

Place in: scripts_vectorpull/fetch_pantheon_plus.py
Config:   configs_vectorpull/hubble_residual.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np

# Ensure repository root is on sys.path when run as a script
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine_vectorpull.covariance_rotation_null import (
    build_cid_combination_matrix,
    build_design_matrix,
    plan_split_fraction_from_public_covariance,
)
from engine_vectorpull.planck_baseline import omega_m_template


class UnsealedDeclarationError(RuntimeError):
    """Raised when ingestion is attempted before the pre-registration is sealed."""


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_config(config_path: Path) -> Dict[str, Any]:
    with config_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def check_seal_gate(config: Dict[str, Any], receipt_path: Path | None = None) -> None:
    """Enforce BOTH (1) sealed declaration + minted DOI AND (2) explicit science magnitude authorization.

    A masked-study DOI seals the instrument characterization only and MUST leave
    the magnitude reader disabled (`science_magnitude_access_authorized: false`).
    """
    sealed = bool(config.get("declaration_sealed", False))
    doi = config.get("doi")
    sci_auth = bool(config.get("science_magnitude_access_authorized", False))

    if not sealed or not doi:
        receipt = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "target_id": config.get("target_id", "unknown"),
            "action": "fetch_pantheon_plus",
            "status": "REFUSED_UNSEALED",
            "declaration_sealed": sealed,
            "doi": doi,
            "science_magnitude_access_authorized": sci_auth,
            "reason": "Ingestion blocked: declaration_sealed must be true and a minted DOI must be recorded.",
        }
        if receipt_path is not None:
            receipt_path.parent.mkdir(parents=True, exist_ok=True)
            receipt_path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        raise UnsealedDeclarationError(receipt["reason"])

    if not sci_auth:
        receipt = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "target_id": config.get("target_id", "unknown"),
            "action": "fetch_pantheon_plus",
            "status": "REFUSED_NO_SCIENCE_AUTHORIZATION",
            "declaration_sealed": sealed,
            "doi": doi,
            "science_magnitude_access_authorized": sci_auth,
            "reason": (
                "Ingestion blocked: masked-study DOI does not authorize supernova magnitude access. "
                "Requires explicit science_magnitude_access_authorized == true."
            ),
        }
        if receipt_path is not None:
            receipt_path.parent.mkdir(parents=True, exist_ok=True)
            receipt_path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        raise UnsealedDeclarationError(receipt["reason"])


def fetch_raw_pantheon_plus(config: Dict[str, Any], receipt_path: Path | None = None) -> Dict[str, Any]:
    """Download Pantheon+ data and covariance files ONLY after seal verification."""
    check_seal_gate(config, receipt_path=receipt_path)

    ds = config["dataset"]
    raw_dir = Path(ds["local_raw_dir"])
    raw_dir.mkdir(parents=True, exist_ok=True)

    dat_path = raw_dir / "Pantheon+SH0ES.dat"
    cov_path = raw_dir / "Pantheon+SH0ES_STAT+SYS.cov"

    urllib.request.urlretrieve(ds["data_url"], dat_path)
    urllib.request.urlretrieve(ds["cov_url"], cov_path)

    receipt = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "target_id": config.get("target_id"),
        "status": "INGESTED_SEALED",
        "doi": config.get("doi"),
        "files": {
            dat_path.name: {"path": str(dat_path), "sha256": sha256_file(dat_path)},
            cov_path.name: {"path": str(cov_path), "sha256": sha256_file(cov_path)},
        },
    }
    if receipt_path is not None:
        receipt_path.parent.mkdir(parents=True, exist_ok=True)
        receipt_path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return receipt


def _read_bytes_from_url_or_path(url: str, local_path: Path | None = None) -> bytes:
    if local_path is not None:
        return local_path.read_bytes()
    with urllib.request.urlopen(url) as resp:
        return resp.read()


def parse_masked_pantheon_design(
    dat_bytes: bytes,
    cov_bytes: bytes,
    config: Dict[str, Any],
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, Dict[str, Any]]:
    """Parse ONLY non-magnitude design columns and public covariance in memory.

    Magnitude/distance-modulus columns (e.g. MU_SH0ES, m_b_corr) are never read.
    """
    fields = config["dataset"]["fields"]
    cuts = config["dataset"]["cuts"]

    lines = [ln.strip() for ln in dat_bytes.decode("utf-8").splitlines() if ln.strip()]
    header = lines[0].split()
    col_idx = {name: i for i, name in enumerate(header)}

    req_cols = [
        fields["cid"],
        fields["survey_id"],
        fields["z_cmb"],
        fields["mu_err_diag"],
        fields["is_calibrator"],
    ]
    missing = [c for c in req_cols if c not in col_idx]
    if missing:
        raise ValueError(f"Missing required design columns in Pantheon+ table: {missing}")

    rows = lines[1:]
    n_total_raw = len(rows)

    cids_all = []
    surveys_all = []
    z_cmb_all = np.empty(n_total_raw, dtype=np.float64)
    err_diag_all = np.empty(n_total_raw, dtype=np.float64)
    is_cal_all = np.empty(n_total_raw, dtype=np.int64)

    ic = col_idx[fields["cid"]]
    isrv = col_idx[fields["survey_id"]]
    iz = col_idx[fields["z_cmb"]]
    ie = col_idx[fields["mu_err_diag"]]
    ical = col_idx[fields["is_calibrator"]]

    for i, ln in enumerate(rows):
        parts = ln.split()
        cids_all.append(parts[ic])
        surveys_all.append(parts[isrv])
        z_cmb_all[i] = float(parts[iz])
        err_diag_all[i] = float(parts[ie])
        is_cal_all[i] = int(float(parts[ical]))

    # Parse public covariance (first token is N, followed by N*N floats)
    cov_tokens = cov_bytes.decode("utf-8").split()
    n_cov = int(cov_tokens[0])
    if n_cov != n_total_raw:
        raise ValueError(f"Covariance dimension {n_cov} != table row count {n_total_raw}")
    C_full_raw = np.array(cov_tokens[1 : 1 + n_cov * n_cov], dtype=np.float64).reshape((n_cov, n_cov))

    # Apply frozen primary sample cuts
    keep = np.isfinite(z_cmb_all) & np.isfinite(err_diag_all) & (err_diag_all > 0.0)
    keep &= z_cmb_all > float(cuts["primary_z_cmb_min"])
    if cuts.get("exclude_calibrators", True):
        keep &= is_cal_all == 0

    keep_idx = np.flatnonzero(keep)
    cids = np.array([cids_all[i] for i in keep_idx])
    surveys = np.array([surveys_all[i] for i in keep_idx])
    z_cmb = z_cmb_all[keep_idx]
    diag_variances = err_diag_all[keep_idx] ** 2
    C_cut = C_full_raw[np.ix_(keep_idx, keep_idx)]

    meta = {
        "n_raw_rows_in_release": int(n_total_raw),
        "n_rows_after_primary_cuts": int(len(keep_idx)),
        "primary_z_cmb_min": float(cuts["primary_z_cmb_min"]),
        "exclude_calibrators": bool(cuts.get("exclude_calibrators", True)),
        "cov_sha256": sha256_bytes(cov_bytes),
        "raw_files_saved_to_disk": False,
        "magnitudes_masked": True,
    }
    return cids, diag_variances, surveys, z_cmb, C_cut, meta


def run_masked_split_planner(
    config: Dict[str, Any],
    cids: np.ndarray,
    diag_variances: np.ndarray,
    survey_ids: np.ndarray,
    z_cmb: np.ndarray,
    C_raw: np.ndarray,
    receipt_path: Path | None = None,
    extra_meta: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    """Run the deterministic split planner with magnitudes strictly masked (y_raw=None)."""
    comb = build_cid_combination_matrix(
        cids=cids,
        diag_variances=diag_variances,
        survey_ids=survey_ids,
        C_raw=C_raw,
        y_raw=None,
    )
    z_cid = comb.A @ np.asarray(z_cmb, dtype=np.float64)
    om_tmpl = omega_m_template(z_cid)
    D_full = build_design_matrix(
        mode="mode_2_full",
        n_rows=len(comb.unique_cids),
        D_s=comb.D_s,
        omega_m_tmpl=om_tmpl,
    )

    sp = config["split"]
    rn = config["rotation_null"]
    plan = plan_split_fraction_from_public_covariance(
        C_full=comb.C,
        D_full=D_full,
        candidate_fit_fractions=sp["candidate_fit_fractions"],
        target_free_dim_margin=sp["target_free_dim_margin"],
        design_rank_rtol=rn["design_rank_rtol"],
        cft_rank_rtol=rn["cft_rank_rtol"],
        split_seed=sp["split_seed"],
    )
    result: Dict[str, Any] = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "target_id": config.get("target_id"),
        "magnitudes_masked": True,
        "cid_combination_receipt": comb.receipt,
        "split_plan": plan,
    }
    if extra_meta:
        result["public_covariance_meta"] = extra_meta
    if receipt_path is not None:
        receipt_path.parent.mkdir(parents=True, exist_ok=True)
        receipt_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Gated Pantheon+ fetcher and masked public-covariance split planner."
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("configs_vectorpull/hubble_residual.json"),
        help="Path to hubble_residual.json config.",
    )
    parser.add_argument(
        "--receipt",
        type=Path,
        default=Path("runs/hubble_residual_fetch.receipt.json"),
        help="Path to write the JSON receipt.",
    )
    parser.add_argument(
        "--plan-split",
        action="store_true",
        help="Stream public covariance & masked design columns in memory to lock fit_fraction (no magnitudes read, no raw files saved).",
    )
    parser.add_argument(
        "--write-config",
        action="store_true",
        help="When used with --plan-split, write the recommended fit_fraction into the config JSON.",
    )
    parser.add_argument(
        "--local-dat",
        type=Path,
        default=None,
        help="Optional local .dat path for offline testing with --plan-split.",
    )
    parser.add_argument(
        "--local-cov",
        type=Path,
        default=None,
        help="Optional local .cov path for offline testing with --plan-split.",
    )
    args = parser.parse_args()
    cfg = load_config(args.config)

    if args.plan_split:
        ds = cfg["dataset"]
        dat_bytes = _read_bytes_from_url_or_path(ds["data_url"], args.local_dat)
        cov_bytes = _read_bytes_from_url_or_path(ds["cov_url"], args.local_cov)
        cids, diag_var, surveys, z_cmb, C_cut, meta = parse_masked_pantheon_design(
            dat_bytes, cov_bytes, cfg
        )
        result = run_masked_split_planner(
            cfg,
            cids=cids,
            diag_variances=diag_var,
            survey_ids=surveys,
            z_cmb=z_cmb,
            C_raw=C_cut,
            receipt_path=args.receipt,
            extra_meta=meta,
        )
        rec = result["split_plan"]["recommended"]
        if args.write_config and rec is not None:
            cfg["split"]["fit_fraction"] = float(rec["fit_fraction"])
            args.config.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
            result["config_updated_fit_fraction"] = float(rec["fit_fraction"])

        print(json.dumps({
            "magnitudes_masked": True,
            "raw_files_saved_to_disk": False,
            "n_raw_rows_in_release": meta["n_raw_rows_in_release"],
            "n_rows_after_primary_cuts": meta["n_rows_after_primary_cuts"],
            "n_unique_cids": result["cid_combination_receipt"]["n_unique_cids"],
            "n_surveys": result["cid_combination_receipt"]["n_surveys"],
            "recommended": rec,
            "config_updated": bool(args.write_config and rec is not None),
            "receipt_written": str(args.receipt),
        }, indent=2))
        return 0 if rec is not None else 1

    try:
        receipt = fetch_raw_pantheon_plus(cfg, receipt_path=args.receipt)
        print(json.dumps(receipt, indent=2))
        return 0
    except UnsealedDeclarationError as exc:
        print(f"[GATE BLOCKED] {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
