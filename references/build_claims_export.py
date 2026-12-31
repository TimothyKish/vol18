#!/usr/bin/env python3
"""
build_claims_export.py - Build references/claims_export.json for Inkling-2-Mini's
bounded closeout harness from references/lakeguide.json and the Claim Ledger.

Read-only on lakes. Enforces the Vol 17 firewall (never attaches head_redacted /
SEALED lakes to the old-programme closeout queue).
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

DEFAULT_BUDGET = {
    "max_strategies": 3,
    "max_attempts": 15,
    "timeout_sec": 600,
    "one_shot_lock": True,
}

# Maps Claim Ledger type -> (triage_bin, default_backing_mode)
TYPE_TRIAGE = {
    "definition": ("lean_docket", "formal_contract"),
    "derivation": ("lean_docket", "formal_contract"),
    "method": ("lean_docket", "formal_contract"),
    "structural_limit": ("lean_docket", "formal_contract"),
    "coincidence": ("engine_or_algebra_audit", "non_lake_arithmetic"),
    "empirical": ("engine_only", "lake_backed"),
    "prediction": ("engine_only", "lake_backed"),
    "analogy": ("firewalled", "firewalled_narrative"),
    "narrative": ("firewalled", "firewalled_narrative"),
    "speculative": ("firewalled", "firewalled_narrative"),
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def index_lakes_by_ledger_id(lakeguide: dict) -> dict:
    """Invert lakeguide.json: ledger_id -> list of non-redacted lake descriptors."""
    by_id = {}
    for entry in lakeguide.get("lakes", []):
        if entry.get("head_redacted"):
            # Hard firewall: sealed Vol 17 lakes never enter the closeout export
            continue
        meta = entry.get("meta") or {}
        for lid in meta.get("ledger_ids", []):
            by_id.setdefault(lid, []).append({
                "rel_path": entry["rel_path"],
                "sha256": entry["sha256"],
                "rows": entry["rows"],
                "format": entry["format"],
                "programme": meta.get("programme", "unclassified"),
                "role": meta.get("role", ""),
            })
    return by_id


def load_ledger_rows(ledger_csv: Path | None, by_id: dict) -> list[dict]:
    """Load all rows from a Claim Ledger CSV if supplied; else seed from lakeguide."""
    rows = []
    if ledger_csv and ledger_csv.exists():
        with ledger_csv.open("r", encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                lid = (r.get("ledger_id") or r.get("id") or "").strip()
                if not lid:
                    continue
                ctype = (r.get("claim_type") or r.get("type") or "coincidence").strip().lower()
                triage_bin, default_backing = TYPE_TRIAGE.get(
                    ctype, ("engine_or_algebra_audit", "non_lake_arithmetic")
                )
                lakes = by_id.get(lid, [])
                backing = "lake_backed" if (lakes and triage_bin != "firewalled") else default_backing
                rows.append({
                    "ledger_id": lid,
                    "source_volume": (r.get("source_volume") or r.get("origin") or "").strip(),
                    "claim_type": ctype,
                    "ledger_status": (r.get("status") or "").strip(),
                    "statement": (r.get("statement") or r.get("claim") or "").strip(),
                    "triage_bin": triage_bin,
                    "backing_mode": backing,
                    "lake_refs": lakes,
                    "lean_target_stub": (
                        f"lean/Closeout/{lid.replace('.', '_')}.lean"
                        if triage_bin in ("lean_docket", "engine_or_algebra_audit")
                        else None
                    ),
                    "budget": dict(DEFAULT_BUDGET),
                    "terminal_verdict": None,
                    "receipt_sha256": None,
                })
        return rows

    # Skeleton mode (no CSV passed yet): emit all lake-linked IDs + 3 worked templates
    seen = set()
    for lid in sorted(by_id.keys()):
        seen.add(lid)
        rows.append({
            "ledger_id": lid,
            "source_volume": lid.split(".")[0],
            "claim_type": "empirical",
            "ledger_status": "pending_ledger_csv_merge",
            "statement": "",
            "triage_bin": "engine_only",
            "backing_mode": "lake_backed",
            "lake_refs": by_id[lid],
            "lean_target_stub": f"lean/Closeout/{lid.replace('.', '_')}.lean",
            "budget": dict(DEFAULT_BUDGET),
            "terminal_verdict": None,
            "receipt_sha256": None,
        })

    # Worked non-lake examples so Inkling-2-Mini sees all three routing bins
    examples = [
        {
            "ledger_id": "V1.4",
            "source_volume": "V1",
            "claim_type": "coincidence",
            "ledger_status": "superseded_unit_dependent",
            "statement": "Early scalar Hubble offset H_local = H_early + 16/pi (retired Vol 17 Ch. 7).",
            "triage_bin": "engine_or_algebra_audit",
            "backing_mode": "non_lake_arithmetic",
            "lake_refs": [],
            "lean_target_stub": "lean/Closeout/V1_4.lean",
            "budget": dict(DEFAULT_BUDGET),
            "terminal_verdict": None,
            "receipt_sha256": None,
        },
        {
            "ledger_id": "VL.RES",
            "source_volume": "V12",
            "claim_type": "derivation",
            "ledger_status": "current_ruler",
            "statement": "Resolution-criterion algebra and lock-floor identity s_floor(N) = (N/pi)/48.",
            "triage_bin": "lean_docket",
            "backing_mode": "formal_contract",
            "lake_refs": [],
            "lean_target_stub": "lean/KishLattice/ResolutionCriterion.lean",
            "budget": dict(DEFAULT_BUDGET),
            "terminal_verdict": None,
            "receipt_sha256": None,
        },
    ]
    for ex in examples:
        if ex["ledger_id"] not in seen:
            rows.append(ex)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lakeguide", default="references/lakeguide.json")
    ap.add_argument("--ledger-csv", default=None, help="Optional row Claim Ledger CSV")
    ap.add_argument("--out", default="references/claims_export.json")
    args = ap.parse_args()

    lg_path = Path(args.lakeguide)
    lakeguide = json.loads(lg_path.read_text(encoding="utf-8"))
    by_id = index_lakes_by_ledger_id(lakeguide)
    claims = load_ledger_rows(Path(args.ledger_csv) if args.ledger_csv else None, by_id)

    payload = {
        "schema_version": "1.0",
        "claim_ledger_doi": "10.5281/zenodo.24655786",
        "lakeguide_path": str(lg_path).replace("\\", "/"),
        "lakeguide_sha256": sha256_file(lg_path),
        "firewall": "OLD_PROGRAMME_CLOSEOUT_ONLY; Vol 17 Part I/II sealed lakes excluded",
        "claim_count": len(claims),
        "claims": claims,
    }

    out_path = Path(args.out)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}: {len(claims)} claim(s), SHA-256 {sha256_file(out_path)}")


if __name__ == "__main__":
    main()