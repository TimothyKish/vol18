#!/usr/bin/env python3
"""Bounded, firewalled state-machine tracker for the 126-claim ledger closeout.

Usage:
  python ledger_closeout/ledger_closeout_runner.py --init ledger_closeout/claims_126.csv
  python ledger_closeout/ledger_closeout_runner.py --record CLM-001 --verdict UNRESOLVED-WITHIN-BUDGET --strategies 3 --attempts 15 --elapsed 600 --note "..."
  python ledger_closeout/ledger_closeout_runner.py --summarize
  python ledger_closeout/ledger_closeout_runner.py --selftest
"""
import argparse
import csv
import hashlib
import json
import os
import shutil
import tempfile
from collections import Counter
from datetime import datetime, timezone

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DEFAULT_STATE_PATH = os.path.join(BASE_DIR, "receipts", "closeout_state.json")
DEFAULT_RECEIPT_PATH = os.path.join(BASE_DIR, "receipts", "old_programme_closeout.receipt.json")

LEAN_ELIGIBLE_TYPES = {"definition", "derivation", "method"}
VALID_TERMINAL_VERDICTS = {
    "PROVED",
    "REFUTED",
    "UNPROVABLE-IN-SET",
    "UNRESOLVED-WITHIN-BUDGET",
    "FIREWALLED",
}
BUDGET = {
    "max_distinct_strategies": 3,
    "max_lean_compiler_attempts": 15,
    "max_wall_clock_seconds": 600,
}


def _sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def init_state(csv_path: str, state_path: str = DEFAULT_STATE_PATH):
    if os.path.exists(state_path):
        raise RuntimeError(f"REFUSED: closeout state already exists at {state_path} (one-pass rule).")
    os.makedirs(os.path.dirname(state_path), exist_ok=True)

    claims = {}
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            cid = row["claim_id"].strip()
            ctype = row["claim_type"].strip().lower()
            eligible = ctype in LEAN_ELIGIBLE_TYPES
            claims[cid] = {
                "claim_id": cid,
                "claim_type": ctype,
                "summary": row.get("summary", "").strip(),
                "lean_eligible": eligible,
                "terminal_verdict": None if eligible else "FIREWALLED",
                "locked": not eligible,
                "strategies_used": 0,
                "attempts_used": 0,
                "elapsed_sec": 0.0,
                "artifact_path": None,
                "note": "" if eligible else f"Auto-firewalled by type ({ctype}).",
                "closed_utc": None if eligible else datetime.now(timezone.utc).isoformat(),
            }

    state = {
        "initialized_utc": datetime.now(timezone.utc).isoformat(),
        "source_csv": os.path.abspath(csv_path),
        "source_csv_sha256": _sha256_file(csv_path),
        "budget": BUDGET,
        "claims": claims,
    }
    with open(state_path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)

    n_elig = sum(1 for c in claims.values() if c["lean_eligible"])
    return len(claims), n_elig, len(claims) - n_elig


def record_verdict(
    cid: str,
    verdict: str,
    strategies: int,
    attempts: int,
    elapsed: float,
    artifact: str | None = None,
    note: str = "",
    state_path: str = DEFAULT_STATE_PATH,
):
    if verdict not in VALID_TERMINAL_VERDICTS:
        raise ValueError(f"INVALID VERDICT: {verdict}")
    state = json.load(open(state_path, encoding="utf-8"))
    if cid not in state["claims"]:
        raise KeyError(f"UNKNOWN CLAIM ID: {cid}")

    rec = state["claims"][cid]
    if rec["locked"]:
        raise RuntimeError(
            f"NO-REENTRY VIOLATION: {cid} is already locked at terminal verdict '{rec['terminal_verdict']}'."
        )
    if (
        strategies > BUDGET["max_distinct_strategies"]
        or attempts > BUDGET["max_lean_compiler_attempts"]
        or elapsed > BUDGET["max_wall_clock_seconds"]
    ):
        raise RuntimeError(f"BUDGET VIOLATION on {cid}: exceeded contract ceiling ({BUDGET}).")

    rec.update({
        "terminal_verdict": verdict,
        "locked": True,
        "strategies_used": int(strategies),
        "attempts_used": int(attempts),
        "elapsed_sec": round(float(elapsed), 2),
        "artifact_path": artifact,
        "note": note,
        "closed_utc": datetime.now(timezone.utc).isoformat(),
    })
    with open(state_path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
    return rec


def summarize(state_path: str = DEFAULT_STATE_PATH, receipt_path: str = DEFAULT_RECEIPT_PATH):
    state = json.load(open(state_path, encoding="utf-8"))
    counts = Counter(c["terminal_verdict"] or "PENDING" for c in state["claims"].values())
    receipt = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "source_csv_sha256": state["source_csv_sha256"],
        "state_sha256": _sha256_file(state_path),
        "budget": state["budget"],
        "total_claims": len(state["claims"]),
        "verdict_counts": dict(sorted(counts.items())),
        "pass_complete": counts.get("PENDING", 0) == 0,
        "interpretive_firewall": (
            "PROVED certifies logical derivability in Lean 4 given stated postulates; "
            "it does not validate physical reality. Old-programme closeout is strictly "
            "isolated from Vol 15-18 engines."
        ),
    }
    os.makedirs(os.path.dirname(receipt_path), exist_ok=True)
    with open(receipt_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)
    return receipt


def run_selftest():
    """Verify auto-firewalling, one-shot lock, no-reentry, and budget-cap enforcement in a temp dir."""
    tmp = tempfile.mkdtemp(prefix="ledger_closeout_selftest_")
    try:
        csv_p = os.path.join(tmp, "sample.csv")
        st_p = os.path.join(tmp, "state.json")
        rc_p = os.path.join(tmp, "receipt.json")
        with open(csv_p, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["claim_id", "claim_type", "summary"])
            w.writerow(["C-1", "derivation", "Sample algebraic derivation"])
            w.writerow(["C-2", "coincidence", "Sample coincidence row"])
            w.writerow(["C-3", "narrative", "Sample narrative row"])

        tot, elig, fw = init_state(csv_p, state_path=st_p)
        assert (tot, elig, fw) == (3, 1, 2), f"Unexpected triage: {(tot, elig, fw)}"

        # 1. Budget overflow MUST fail
        try:
            record_verdict("C-1", "PROVED", strategies=4, attempts=1, elapsed=10.0, state_path=st_p)
            raise AssertionError("Budget overflow was NOT blocked!")
        except RuntimeError as e:
            assert "BUDGET VIOLATION" in str(e)

        # 2. Valid close MUST lock
        record_verdict("C-1", "UNRESOLVED-WITHIN-BUDGET", strategies=3, attempts=15, elapsed=600.0, note="smoke test", state_path=st_p)

        # 3. Re-entry into locked claim MUST fail
        try:
            record_verdict("C-1", "PROVED", strategies=1, attempts=1, elapsed=5.0, state_path=st_p)
            raise AssertionError("Re-entry was NOT blocked!")
        except RuntimeError as e:
            assert "NO-REENTRY VIOLATION" in str(e)

        # 4. Re-entry into auto-firewalled claim MUST fail
        try:
            record_verdict("C-2", "PROVED", strategies=1, attempts=1, elapsed=5.0, state_path=st_p)
            raise AssertionError("Firewalled claim re-entry was NOT blocked!")
        except RuntimeError as e:
            assert "NO-REENTRY VIOLATION" in str(e)

        rc = summarize(state_path=st_p, receipt_path=rc_p)
        assert rc["pass_complete"] is True
        assert rc["verdict_counts"] == {"FIREWALLED": 2, "UNRESOLVED-WITHIN-BUDGET": 1}
        print("=" * 72)
        print("LEDGER CLOSEOUT STATE-MACHINE SELFTEST : ALL PASS")
        print("  Auto-firewall triage (3 -> 1 eligible, 2 FIREWALLED) : PASS")
        print("  Budget ceiling enforcement (strategies > 3 refused)  : PASS")
        print("  One-shot terminal lock / no-reentry refused          : PASS")
        print("  Firewalled claim lock enforced                       : PASS")
        print(f"  Summary receipt counts                               : {rc['verdict_counts']}")
        print("=" * 72)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", help="Path to claims_126.csv")
    ap.add_argument("--record", help="Claim ID to close")
    ap.add_argument("--verdict", choices=sorted(VALID_TERMINAL_VERDICTS))
    ap.add_argument("--strategies", type=int, default=0)
    ap.add_argument("--attempts", type=int, default=0)
    ap.add_argument("--elapsed", type=float, default=0.0)
    ap.add_argument("--artifact", default=None)
    ap.add_argument("--note", default="")
    ap.add_argument("--summarize", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        run_selftest()
    elif args.init:
        tot, elig, fw = init_state(args.init)
        print(f"[INIT] Loaded {tot} claims: {elig} Lean-eligible, {fw} auto-FIREWALLED.")
    elif args.record:
        if not args.verdict:
            raise SystemExit("--verdict is required with --record")
        rec = record_verdict(args.record, args.verdict, args.strategies, args.attempts, args.elapsed, args.artifact, args.note)
        print(f"[LOCKED] {rec['claim_id']} -> {rec['terminal_verdict']}")
    elif args.summarize:
        print(json.dumps(summarize(), indent=2))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
