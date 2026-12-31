"""Pre-mint closure script for AM-V18-02 v0.6 masked instrument characterization.

Place in: scripts_vectorpull/run_premint_closure.py

Closes all five engine/provenance items from AM-V18-02-R7-R1 without reading
any real supernova magnitudes:
  1. N-2: Full 64-hex SHA-256 of configs_vectorpull/hubble_residual.json.
  2. N-3 / Astra check 2: Executed-file SHA-256 of run_hubble_v06_diagnostics.py,
     full receipt SHA-256 of runs/hubble_v06_diagnostics.receipt.json, and git
     commit / status linkage.
  3. Astra check 1: Separate permissions test — tests a simulated masked DOI
     with `science_magnitude_access_authorized: false` and writes the refusal
     receipt (`runs/hubble_masked_doi_refusal_test.receipt.json`).
  4. Astra check 3: Magnitude-free reproducibility manifest
     (`runs/hubble_v06_reproducibility_manifest.json`) bundling design/covariance
     IDs, split recipe, nuisance basis, channel & multiplicity rules, software
     versions, seeds, full power grid + crossings, projection conventions, and P3 spec.
  5. v0.4 SHA match: Compares SHA-256 of v0.4.md vs duplicate v0.4 (1).md.
"""

from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import scipy

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts_vectorpull.fetch_pantheon_plus import (
    UnsealedDeclarationError,
    check_seal_gate,
    load_config,
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info(repo_root: Path) -> Dict[str, Any]:
    def _run(args: List[str]) -> Optional[str]:
        try:
            out = subprocess.check_output(
                ["git"] + args, cwd=str(repo_root), stderr=subprocess.DEVNULL
            )
            return out.decode("utf-8", errors="replace").strip()
        except Exception:
            return None

    return {
        "head_commit": _run(["rev-parse", "HEAD"]),
        "branch": _run(["rev-parse", "--abbrev-ref", "HEAD"]),
        "status_short": _run(["status", "--short"]),
    }


def main() -> int:
    cfg_path = REPO_ROOT / "configs_vectorpull" / "hubble_residual.json"
    diag_script = REPO_ROOT / "scripts_vectorpull" / "run_hubble_v06_diagnostics.py"
    diag_receipt_path = REPO_ROOT / "runs" / "hubble_v06_diagnostics.receipt.json"
    refusal_receipt_path = REPO_ROOT / "runs" / "hubble_masked_doi_refusal_test.receipt.json"
    manifest_path = REPO_ROOT / "runs" / "hubble_v06_reproducibility_manifest.json"

    cfg = load_config(cfg_path)
    # Ensure explicit science_magnitude_access_authorized: false is present in config
    if "science_magnitude_access_authorized" not in cfg:
        cfg["science_magnitude_access_authorized"] = False
        cfg_path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")

    # 1. N-2: Config digest
    cfg_sha256 = sha256_file(cfg_path)

    # 2. N-3 / Astra check 2: E-4 provenance
    diag_script_sha256 = sha256_file(diag_script)
    diag_receipt_file_sha256 = sha256_file(diag_receipt_path) if diag_receipt_path.exists() else None
    diag_rec = json.loads(diag_receipt_path.read_text(encoding="utf-8")) if diag_receipt_path.exists() else {}
    diag_internal_sha256 = diag_rec.get("receipt_sha256")
    line301_fixed = "np.dot(w_1[:, 0], w_g)" in diag_script.read_text(encoding="utf-8")

    # 3. Astra check 1: Separate permissions — test masked DOI with NO science authorization
    masked_doi_cfg = dict(cfg)
    masked_doi_cfg["declaration_sealed"] = True
    masked_doi_cfg["doi"] = "10.5281/zenodo.MASKED-TEST-ONLY"
    masked_doi_cfg["science_magnitude_access_authorized"] = False

    masked_refusal_passed = False
    masked_refusal_msg = ""
    try:
        check_seal_gate(masked_doi_cfg, receipt_path=refusal_receipt_path)
    except UnsealedDeclarationError as exc:
        masked_refusal_passed = True
        masked_refusal_msg = str(exc)

    refusal_sha256 = sha256_file(refusal_receipt_path) if refusal_receipt_path.exists() else None

    # 5. v0.4 SHA match
    v04_matches = sorted(REPO_ROOT.rglob("*PreRegistration_v0.4*.md"))
    v04_hashes = [
        {"path": str(p.relative_to(REPO_ROOT)), "bytes": p.stat().st_size, "sha256": sha256_file(p)}
        for p in v04_matches
    ]
    v04_identical = (
        len({h["sha256"] for h in v04_hashes}) == 1 if len(v04_hashes) >= 2 else None
    )

    # 4. Astra check 3: Magnitude-free reproducibility manifest
    sweep_files = sorted((REPO_ROOT / "runs").glob("hubble_power_sweep*.receipt.json"))
    power_sweeps = []
    for sf in sweep_files:
        sdata = json.loads(sf.read_text(encoding="utf-8"))
        power_sweeps.append({
            "file": str(sf.relative_to(REPO_ROOT)),
            "file_sha256": sha256_file(sf),
            "internal_receipt_sha256": sdata.get("receipt_sha256"),
            "mode": sdata.get("mode"),
            "null_method": sdata.get("null_method", "rotation"),
            "magnitudes_masked": sdata.get("magnitudes_masked", True),
            "beta_80": sdata.get("beta_80"),
        })

    manifest: Dict[str, Any] = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "manifest_type": "AM-V18-02_v0.6_masked_reproducibility_bundle",
        "magnitudes_included": False,
        "science_magnitude_access_authorized": False,
        "access_disclosure": cfg.get("access_record", {}).get("disclosure"),
        "software_environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
        },
        "git_provenance": git_info(REPO_ROOT),
        "config_provenance": {
            "path": "configs_vectorpull/hubble_residual.json",
            "sha256": cfg_sha256,
            "config_version": cfg.get("config_version"),
            "baseline_sha256": cfg.get("baseline", {}).get("baseline_sha256"),
        },
        "e4_script_and_receipt_provenance": {
            "script_path": "scripts_vectorpull/run_hubble_v06_diagnostics.py",
            "script_sha256": diag_script_sha256,
            "line_301_numpy2_fix_present": line301_fixed,
            "receipt_path": "runs/hubble_v06_diagnostics.receipt.json",
            "receipt_file_sha256": diag_receipt_file_sha256,
            "receipt_internal_sha256": diag_internal_sha256,
        },
        "masked_doi_permission_refusal_test": {
            "passed": masked_refusal_passed,
            "message": masked_refusal_msg,
            "receipt_path": "runs/hubble_masked_doi_refusal_test.receipt.json",
            "receipt_sha256": refusal_sha256,
        },
        "v04_chronology_sha_match": {
            "files": v04_hashes,
            "all_identical_sha256": v04_identical,
        },
        "design_and_covariance": {
            "dataset": cfg.get("dataset", {}).get("name"),
            "data_url": cfg.get("dataset", {}).get("data_url"),
            "cov_url": cfg.get("dataset", {}).get("cov_url"),
            "cov_sha256": diag_rec.get("public_covariance_meta", {}).get("cov_sha256"),
            "cuts": cfg.get("dataset", {}).get("cuts"),
            "split": cfg.get("split"),
            "design_summary": diag_rec.get("design"),
            "nuisance_basis": {
                "independent_design_basis": True,
                "drop_reference_survey_idx": cfg.get("null_model", {}).get("drop_reference_survey_idx", 0),
                "mode_1": "[1]",
                "mode_2": "[1, D_s_indep (19 cols), dmu/dOmega_m]",
            },
        },
        "channels_and_multiplicity": cfg.get("decision_contract"),
        "null_and_scorer": {
            "primary_null": cfg.get("null_model", {}).get("primary_null"),
            "m_replicates": cfg.get("null_model", {}).get("m_replicates"),
            "h0_empirical_fpr_draws": cfg.get("null_model", {}).get("h0_empirical_fpr_draws"),
            "primary_statistic": cfg.get("scorer", {}).get("primary_statistic"),
            "secondary_statistic": cfg.get("scorer", {}).get("descriptive_secondary_statistic"),
        },
        "model_to_slope_projection_convention": {
            "unweighted": "OLS of Delta_mu(z) on [1, log10(1+z)] across N=1466 unique CIDs",
            "gls": "GLS (C^-1 metric) of Delta_mu(z) on [1, log10(1+z)] across N=1466 unique CIDs",
            "derived_physics_models": diag_rec.get("block_c_e3_derived_physics_ceiling"),
        },
        "p3_sharpness_map_spec_and_results": diag_rec.get("block_f_e9_paired_sharpness_map"),
        "power_sweep_receipts": power_sweeps,
        "v06_diagnostics_blocks": {
            "block_a_analytical": diag_rec.get("block_a_analytical_checks"),
            "block_b_invariance_and_fpr": diag_rec.get("block_b_e1_invariance_and_h0_fpr"),
            "block_d_collinearity": diag_rec.get("block_d_e4_collinearity_recompute"),
            "block_e_information_benchmark": diag_rec.get("block_e_e6_information_benchmark"),
        },
    }
    raw = json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode("utf-8")
    manifest["manifest_sha256"] = hashlib.sha256(raw).hexdigest()

    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    print("=== PRE-MINT CLOSURE SUMMARY (ITEMS 1-5) ===")
    print(f"1. [N-2]  configs_vectorpull/hubble_residual.json SHA-256:\n   {cfg_sha256}")
    print(f"2. [N-3]  run_hubble_v06_diagnostics.py SHA-256 (line 301 fixed={line301_fixed}):\n   {diag_script_sha256}")
    print(f"          hubble_v06_diagnostics.receipt.json internal SHA-256:\n   {diag_internal_sha256}")
    print(f"          hubble_v06_diagnostics.receipt.json file SHA-256:\n   {diag_receipt_file_sha256}")
    print(f"3. [A-1]  Masked-DOI refusal (no science auth): passed={masked_refusal_passed}")
    print(f"          Refusal receipt SHA-256: {refusal_sha256}")
    print(f"4. [A-3]  Reproducibility manifest written: {manifest_path.relative_to(REPO_ROOT)}")
    print(f"          Manifest SHA-256: {manifest['manifest_sha256']}")
    print(f"5. [v0.4] Identical SHA-256 across duplicates: {v04_identical}")
    for h in v04_hashes:
        print(f"          {h['path']} ({h['bytes']} B) -> {h['sha256']}")
    return 0 if masked_refusal_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
