#!/usr/bin/env python3
"""Gated IBEX Data Release 18 fetcher for Reach-02 (declare-before-pull).

Refuses to ingest until configs_reach02/ibex_acquisition_declaration.json has
declaration_sealed == true. Writes raw archive + SHA-256 RAW_PROVENANCE.json only.

    python scripts_reach02/fetch_ibex_dr18.py --check-gate
    python scripts_reach02/fetch_ibex_dr18.py --local-zip path/to/DataRelease18.zip
"""
import argparse
import hashlib
import json
import os
import shutil
from datetime import datetime, timezone

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECL_PATH = os.path.join(REPO, "configs_reach02", "ibex_acquisition_declaration.json")
RAW_DIR = os.path.join(REPO, "lakes_vectorcompass", "Reach02_IBEX_DR18", "lake", "raw")


def _sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def assert_declaration_sealed(decl: dict):
    if decl.get("declaration_sealed") is not True:
        raise SystemExit(
            "ACQUISITION BLOCKED (DECLARE-BEFORE-PULL): "
            "Set declaration_sealed: true (with timestamp & sealed manifest hash) "
            "in configs_reach02/ibex_acquisition_declaration.json before ingesting IBEX DR18."
        )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=DECL_PATH)
    ap.add_argument("--check-gate", action="store_true", help="Verify declare-before-pull gate blocks.")
    ap.add_argument("--local-zip", default=None, help="Ingest downloaded IBEX DR18 zip after declaration seal.")
    args = ap.parse_args()

    decl = json.load(open(args.config, encoding="utf-8"))
    if args.check_gate:
        assert_declaration_sealed(decl)
        print("[GATE OPEN] declaration_sealed == True; ready for pre-registered IBEX DR18 ingest.")
        return

    assert_declaration_sealed(decl)
    if not args.local_zip or not os.path.isfile(args.local_zip):
        raise SystemExit(
            "Download the declared IBEX DR18 archive from https://ibex.princeton.edu/DataRelease18 "
            "and pass --local-zip <path> to hash-stamp and ingest it into lake/raw/."
        )

    os.makedirs(RAW_DIR, exist_ok=True)
    dest = os.path.join(RAW_DIR, os.path.basename(args.local_zip))
    shutil.copy2(args.local_zip, dest)

    prov = {
        "ingested_utc": datetime.now(timezone.utc).isoformat(),
        "declaration_path": os.path.relpath(args.config, REPO).replace(os.sep, "/"),
        "declaration_sha256": _sha256_file(args.config),
        "raw_archive_file": os.path.basename(dest),
        "raw_archive_size_bytes": os.path.getsize(dest),
        "raw_archive_sha256": _sha256_file(dest),
        "target_dataset": decl["target_dataset"],
    }
    prov_path = os.path.join(RAW_DIR, "RAW_PROVENANCE.json")
    with open(prov_path, "w", encoding="utf-8") as f:
        json.dump(prov, f, indent=2)

    print(f"[INGESTED] {dest}")
    print(f"  raw_archive_sha256 : {prov['raw_archive_sha256']}")
    print(f"  declaration_sha256 : {prov['declaration_sha256']}")
    print(f"  Provenance written -> {prov_path}")


if __name__ == "__main__":
    main()
