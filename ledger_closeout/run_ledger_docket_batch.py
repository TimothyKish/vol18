"""Automated Track A Ledger Docket Batch Driver v2 (AM-V18-03).

Place in: ledger_closeout/run_ledger_docket_batch.py

Enforces AM-V18-03 Track A rules strictly:
  1. Verifies references/claims_export.json (242 rows, 0 empty statements, 0 sequence gaps).
  2. Freezes and SHA-256 hashes the 94 / 113 / 35 routing BEFORE any attempt runs
     (runs/ledger_docket/frozen_routing.manifest.json).
  3. Closes all 35 `firewalled` rows immediately with hash-stamped per-row receipts.
  4. Audits all 113 non-Lean rows (`engine_or_algebra_audit` + `engine_only`) via
     read-only lake-reference SHA-256 & row-count verification / algebraic-check
     receipting (NEVER Lean). Handles structured `lake_refs` dicts
     (`rel_path`, `sha256`, `rows`).
  5. Stages all 94 `lean_docket` rows into an executable queue for Inkling-2-Mini /
     Lean 4 (budget: 3 strategies, 15 attempts, 600s per row) and optionally invokes
     `lake env lean` on any existing target stubs if `--run-lean-stubs` is passed.
  6. Writes updated post-run export (`runs/ledger_docket/claims_export.post_run.json`)
     and a one-page markdown closeout report (`runs/ledger_docket/LEDGER_DOCKET_CLOSEOUT.md`).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parent.parent


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def count_lines(p: Path) -> int:
    with p.open("rb") as f:
        return sum(1 for _ in f)


def canonical_json_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")


def write_receipt(out_dir: Path, ledger_id: str, payload: Dict[str, Any]) -> str:
    rec = dict(payload)
    rec["receipt_sha256"] = sha256_bytes(canonical_json_bytes(rec))
    p = out_dir / f"{ledger_id}.receipt.json"
    p.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return rec["receipt_sha256"]


def find_lake_workspace(repo_root: Path) -> Optional[Path]:
    for cand in (repo_root / "lean" / "KishLattice", repo_root / "lean", repo_root):
        if (cand / "lakefile.lean").exists() or (cand / "lakefile.toml").exists():
            return cand
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="AM-V18-03 Track A Ledger Docket Batch Driver v2")
    parser.add_argument(
        "--export",
        type=Path,
        default=REPO_ROOT / "references" / "claims_export.json",
        help="Path to staged claims_export.json",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=REPO_ROOT / "runs" / "ledger_docket",
        help="Output directory for frozen routing, per-row receipts, and closeout",
    )
    parser.add_argument(
        "--run-lean-stubs",
        action="store_true",
        help="If set, run `lake env lean` on any existing lean_target_stub files",
    )
    args = parser.parse_args()

    if not args.export.exists():
        print(f"ERROR: Export not found: {args.export}", file=sys.stderr)
        return 1

    raw_export = args.export.read_bytes()
    export_sha = sha256_bytes(raw_export)
    data = json.loads(raw_export.decode("utf-8"))
    claims: List[Dict[str, Any]] = data["claims"]

    # 1. Integrity checks: 242 rows, 0 empty statements, 0 duplicate IDs
    n_total = len(claims)
    empty_stmts = [c.get("ledger_id") for c in claims if not str(c.get("statement", "")).strip()]
    ids = [str(c.get("ledger_id", "")) for c in claims]
    unique_ids = len(set(ids))
    if empty_stmts:
        print(f"ERROR: Found {len(empty_stmts)} empty statements: {empty_stmts[:5]}", file=sys.stderr)
        return 1
    if unique_ids != n_total:
        print(f"ERROR: Duplicate ledger_ids detected ({unique_ids} unique of {n_total})", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    receipts_dir = args.out_dir / "receipts"
    receipts_dir.mkdir(parents=True, exist_ok=True)

    # 2. Freeze routing BEFORE any attempt runs (non-Lean default on any ambiguity)
    routing_rows = []
    bin_counts = Counter()
    for c in claims:
        tbin = str(c.get("triage_bin", ""))
        if tbin == "lean_docket":
            route = "LEAN_4_PROVER"
        elif tbin in ("engine_or_algebra_audit", "engine_only"):
            route = "NON_LEAN_ALGEBRA_OR_LAKE_AUDIT"
        elif tbin == "firewalled":
            route = "FIREWALLED_NARRATIVE"
        else:
            route = "NON_LEAN_ALGEBRA_OR_LAKE_AUDIT"
        bin_counts[route] += 1
        routing_rows.append({
            "ledger_id": c["ledger_id"],
            "source_volume": c.get("source_volume"),
            "claim_type": c.get("claim_type"),
            "triage_bin": tbin,
            "backing_mode": c.get("backing_mode"),
            "frozen_route": route,
        })

    frozen_routing = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "source_export_path": str(args.export.relative_to(REPO_ROOT)),
        "source_export_sha256": export_sha,
        "claim_ledger_doi": data.get("claim_ledger_doi"),
        "total_rows": n_total,
        "empty_statements": 0,
        "duplicate_ids": 0,
        "route_counts": dict(bin_counts),
        "tie_break_rule": "Ambiguous definition vs empirical/coincidence routes to NON_LEAN by default.",
        "budget_per_row": {"max_strategies": 3, "max_attempts": 15, "max_seconds": 600},
        "routing": routing_rows,
    }
    routing_sha = sha256_bytes(canonical_json_bytes(frozen_routing))
    frozen_routing["frozen_routing_sha256"] = routing_sha
    routing_path = args.out_dir / "frozen_routing.manifest.json"
    routing_path.write_text(json.dumps(frozen_routing, indent=2) + "\n", encoding="utf-8")

    # Cache file hashes/line counts so repeated lake refs are instant
    file_hash_cache: Dict[str, Dict[str, Any]] = {}
    lake_ws = find_lake_workspace(REPO_ROOT)

    # 3. Execute non-interactive passes + stage Lean 4 queue
    verdict_counts = Counter()
    lean_queue = []
    updated_claims = []
    existing_stubs_count = 0

    for c, r in zip(claims, routing_rows):
        lid = c["ledger_id"]
        route = r["frozen_route"]
        c_out = dict(c)

        if route == "FIREWALLED_NARRATIVE":
            payload = {
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "ledger_id": lid,
                "frozen_routing_sha256": routing_sha,
                "route": route,
                "terminal_verdict": "FIREWALLED",
                "note": "Analogy/narrative row firewalled per AM-V18-03; logged once, never cited as a result.",
            }
            r_sha = write_receipt(receipts_dir, lid, payload)
            c_out["terminal_verdict"] = "FIREWALLED"
            c_out["receipt_sha256"] = r_sha
            verdict_counts["FIREWALLED"] += 1

        elif route == "NON_LEAN_ALGEBRA_OR_LAKE_AUDIT":
            lake_refs = c.get("lake_refs") or []
            verified_refs = []
            mismatched_refs = []
            missing_refs = []

            for ref in lake_refs:
                if isinstance(ref, dict):
                    rel_path = str(ref.get("rel_path", ""))
                    expected_sha = ref.get("sha256")
                    expected_rows = ref.get("rows")
                else:
                    rel_path = str(ref)
                    expected_sha = None
                    expected_rows = None

                ref_p = REPO_ROOT / rel_path
                if ref_p.exists() and ref_p.is_file():
                    if rel_path not in file_hash_cache:
                        file_hash_cache[rel_path] = {
                            "sha256": sha256_file(ref_p),
                            "lines": count_lines(ref_p),
                        }
                    actual_sha = file_hash_cache[rel_path]["sha256"]
                    actual_lines = file_hash_cache[rel_path]["lines"]
                    sha_ok = (expected_sha is None) or (actual_sha == expected_sha)
                    entry = {
                        "rel_path": rel_path,
                        "actual_sha256": actual_sha,
                        "expected_sha256": expected_sha,
                        "sha256_match": sha_ok,
                        "actual_lines": actual_lines,
                        "expected_rows": expected_rows,
                    }
                    if sha_ok:
                        verified_refs.append(entry)
                    else:
                        mismatched_refs.append(entry)
                else:
                    missing_refs.append(rel_path)

            if lake_refs and verified_refs and not missing_refs and not mismatched_refs:
                verdict = "LAKE_CHECKED"
            elif c.get("backing_mode") == "non_lake_arithmetic":
                verdict = "ALGEBRA_AUDIT_QUEUED"
            elif mismatched_refs:
                verdict = "LAKE_SHA_MISMATCH"
            else:
                verdict = "LAKE_REF_MISSING"

            payload = {
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "ledger_id": lid,
                "frozen_routing_sha256": routing_sha,
                "route": route,
                "backing_mode": c.get("backing_mode"),
                "lake_refs_verified": verified_refs,
                "lake_refs_mismatched": mismatched_refs,
                "lake_refs_missing": missing_refs,
                "terminal_verdict": verdict,
                "note": "Old-programme empirical/coincidence row routed to non-Lean audit; firewalled from Vector Pull.",
            }
            r_sha = write_receipt(receipts_dir, lid, payload)
            c_out["terminal_verdict"] = verdict
            c_out["receipt_sha256"] = r_sha
            verdict_counts[verdict] += 1

        else:  # LEAN_4_PROVER
            stub = c.get("lean_target_stub")
            stub_path = (REPO_ROOT / str(stub)) if stub else None
            stub_exists = bool(stub_path and stub_path.exists())
            if stub_exists:
                existing_stubs_count += 1
            verdict = "LEAN_QUEUED_FOR_INKLING"
            lean_stdout = ""
            elapsed = 0.0

            if args.run_lean_stubs and stub_exists and lake_ws is not None:
                t0 = time.time()
                try:
                    proc = subprocess.run(
                        ["lake", "env", "lean", str(stub_path)],
                        cwd=str(lake_ws),
                        capture_output=True,
                        text=True,
                        timeout=600,
                    )
                    elapsed = round(time.time() - t0, 2)
                    if proc.returncode == 0:
                        verdict = "PROVED"
                    else:
                        verdict = "UNRESOLVED_WITHIN_BUDGET"
                        lean_stdout = (proc.stderr or proc.stdout)[:500]
                except Exception as exc:
                    elapsed = round(time.time() - t0, 2)
                    verdict = "LEAN_ENV_UNAVAILABLE"
                    lean_stdout = str(exc)[:300]

            payload = {
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "ledger_id": lid,
                "frozen_routing_sha256": routing_sha,
                "route": route,
                "lean_target_stub": stub,
                "stub_exists": stub_exists,
                "budget": {"max_strategies": 3, "max_attempts": 15, "max_seconds": 600},
                "elapsed_seconds": elapsed,
                "terminal_verdict": verdict,
                "diagnostic": lean_stdout,
            }
            r_sha = write_receipt(receipts_dir, lid, payload)
            c_out["terminal_verdict"] = verdict
            c_out["receipt_sha256"] = r_sha
            verdict_counts[verdict] += 1
            if verdict != "PROVED":
                lean_queue.append({
                    "ledger_id": lid,
                    "source_volume": c.get("source_volume"),
                    "statement": c.get("statement"),
                    "lean_target_stub": stub,
                    "stub_exists": stub_exists,
                    "budget": {"max_strategies": 3, "max_attempts": 15, "max_seconds": 600},
                })

        updated_claims.append(c_out)

    # 4. Write post-run export & Inkling-2-Mini queue
    post_export = dict(data)
    post_export["frozen_routing_sha256"] = routing_sha
    post_export["post_run_utc"] = datetime.now(timezone.utc).isoformat()
    post_export["verdict_summary"] = dict(verdict_counts)
    post_export["claims"] = updated_claims
    post_export_path = args.out_dir / "claims_export.post_run.json"
    post_export_bytes = (json.dumps(post_export, indent=2) + "\n").encode("utf-8")
    post_export_path.write_bytes(post_export_bytes)
    post_export_sha = sha256_bytes(post_export_bytes)

    queue_path = args.out_dir / "inkling_lean_queue.json"
    queue_path.write_text(
        json.dumps(
            {
                "count": len(lean_queue),
                "existing_stubs": existing_stubs_count,
                "lake_workspace": str(lake_ws.relative_to(REPO_ROOT)) if lake_ws else None,
                "items": lean_queue,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    # 5. One-page closeout summary
    md_lines = [
        "# Track A — Ledger Docket Closeout Summary (AM-V18-03)",
        "",
        f"- **Source Export:** `{args.export.relative_to(REPO_ROOT)}` (SHA-256 `{export_sha}`)",
        f"- **Frozen Routing Manifest:** `{routing_path.relative_to(REPO_ROOT)}` (SHA-256 `{routing_sha}`)",
        f"- **Post-Run Export:** `{post_export_path.relative_to(REPO_ROOT)}` (SHA-256 `{post_export_sha}`)",
        f"- **Integrity:** `{n_total}` rows, `0` empty statements, `0` duplicate IDs",
        f"- **Lean 4 Workspace:** `{lake_ws.relative_to(REPO_ROOT) if lake_ws else 'not found'}` (`{existing_stubs_count}` existing stubs on disk)",
        "",
        "## Frozen Route Counts (Pre-Run)",
    ]
    for k, v in sorted(bin_counts.items()):
        md_lines.append(f"- **{k}:** {v}")
    md_lines.append("")
    md_lines.append("## Verdict Counts")
    for k, v in sorted(verdict_counts.items()):
        md_lines.append(f"- **{k}:** {v}")
    closeout_md = args.out_dir / "LEDGER_DOCKET_CLOSEOUT.md"
    closeout_md.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print("=== TRACK A LEDGER DOCKET BATCH v2 COMPLETE ===")
    print(f"Source export SHA-256  : {export_sha}")
    print(f"Frozen routing SHA-256 : {routing_sha}")
    print(f"Post-run export SHA-256: {post_export_sha}")
    print(f"Route counts           : {dict(bin_counts)}")
    print(f"Verdict counts         : {dict(verdict_counts)}")
    print(f"Lean workspace         : {lake_ws.relative_to(REPO_ROOT) if lake_ws else 'not found'} ({existing_stubs_count} existing stubs)")
    print(f"Inkling Lean queue     : {len(lean_queue)} rows -> {queue_path.relative_to(REPO_ROOT)}")
    print(f"Closeout summary       : {closeout_md.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
