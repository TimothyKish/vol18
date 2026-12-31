# AM-GEM-01 — Windows-Native Execution Runbook

Run each numbered block from `C:\Users\timot\Downloads\Science\src\Unification\vol17` in PowerShell.
All blocks are self-contained, keep `ledger_closeout/` strictly isolated from `configs_reach02/` and `tools/`, and leave all sealed lakes and DOI walls untouched.

---

## Step 1 — Stage `configs_reach02/` IBEX DR18 Declaration & Gated Fetcher

Creates `configs_reach02/ibex_acquisition_declaration.json` (with `declaration_sealed: false`) and `scripts_reach02/fetch_ibex_dr18.py`, then verifies that `--check-gate` refuses to download before the declaration is sealed.

```powershell
@'
import json, pathlib

pathlib.Path("configs_reach02").mkdir(parents=True, exist_ok=True)
pathlib.Path("scripts_reach02").mkdir(parents=True, exist_ok=True)

decl = {
    "_doc": "Pre-registered data acquisition declaration for Reach-02 (Vector-Compass IBEX Ribbon Rescue). Scope change declared under Rule 8 BEFORE any download.",
    "protocol": "Reach-02_Compass_IBEX_Ribbon_Rescue",
    "scope_change_rule": "Rule 8 - declared pre-registered public acquisition (not a reuse-only breach)",
    "declaration_sealed": False,
    "declaration_sealed_utc": None,
    "doi_record": None,
    "target_dataset": {
        "mission": "NASA Interstellar Boundary Explorer (IBEX)",
        "release": "IBEX Data Release 18 (Fourteen Years of Energetic Neutral Atom Observations, 2009-2022)",
        "citation": "McComas et al. (2023), ApJS - IBEX Data Release 18",
        "official_landing_url": "https://ibex.princeton.edu/DataRelease18",
        "product_selected": "14-year combined IBEX-Hi all-sky ENA flux + exposure-time maps (0.5-6 keV FWHM, ram+antiram combined, J2000 Solar Ecliptic coordinates; energy steps Hi-2 through Hi-6, primary ribbon band Hi-4 ~1.74 keV)",
        "coordinate_frame": "J2000 Solar Ecliptic (6 deg x 6 deg pixels)",
        "planned_retrieval_date_utc": "PENDING_DECLARATION_SEAL",
    },
    "compass_control_spec": {
        "statistic": "orientation_tensor_T_girdle_tau3",
        "girdle_signature": "tau3 -> 0 with tau1 ~ tau2 ~ 0.5",
        "negative_fixture": "four_concentrations_vs_filled_ring (identical tensor negative test)",
        "null_stack": ["isotropic", "rotation", "pixel_scramble_with_exposure_map"],
        "falsification_rule": "If Compass fails to recover the IBEX ribbon normal within pre-declared angular tolerance, directional engine is declared NOT-YET-TRUSTWORTHY and 24-cell lattice test remains parked.",
    },
}

decl_path = pathlib.Path("configs_reach02/ibex_acquisition_declaration.json")
decl_path.write_text(json.dumps(decl, indent=2) + "\n", encoding="utf-8")

fetcher_code = '''#!/usr/bin/env python3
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
'''

pathlib.Path("scripts_reach02/fetch_ibex_dr18.py").write_text(fetcher_code, encoding="utf-8")
print("[CREATED] configs_reach02/ibex_acquisition_declaration.json")
print("[CREATED] scripts_reach02/fetch_ibex_dr18.py")
'@ | python -
```

Verify that the declare-before-pull wall blocks (expected: `ACQUISITION BLOCKED (DECLARE-BEFORE-PULL)`):

```powershell
python scripts_reach02\fetch_ibex_dr18.py --check-gate
```

---

## Steps 2 & 3 — Run CrossHair + Z3 on Two Real Pure-Python Glue Functions

Creates `tools/verify_shakeout/glue_contracts.py` containing two pure-Python glue functions mirrored directly from your repository (`run_symbolic_controls.py`), with formal `pre:` / `post:` contracts checked symbolically by Z3:
1. **`blocking_gate_flags`** — mirrors `assert_sealed()`: proves that any `False` gate flag or missing/blank `doi_record` is guaranteed to block execution (never silently allowed through).
2. **`strict_rank_gate_verdict`** — mirrors `evaluate_rank_gate()`: proves that `0 <= b <= N`, `strict_pass == (b == 0)`, any tie (`s0 in null_scores`) is guaranteed to **fail** the strict `b == 0` gate, and `p = (1 + b) / (N + 1)` stays in `(0.0, 1.0]`.

```powershell
@'
import pathlib

code = '''"""Pure-Python glue-logic contracts checked symbolically by CrossHair + Z3.

Scope: pure-Python gating and rank-gate glue logic (mirrors run_symbolic_controls.py).
Does NOT cover external NumPy/SciPy/Julia/PySR numerical kernels.
"""
import math
from typing import Dict, List, Optional, Tuple


def blocking_gate_flags(flags: Dict[str, bool], doi_record: Optional[str]) -> List[str]:
    """Return sorted list of blocking gate keys (mirrors assert_sealed).

    Guarantees:
      - A missing or blank doi_record ALWAYS blocks ("doi_record" in result).
      - Any non-underscore flag set to False ALWAYS blocks.
      - Empty result implies doi_record is non-blank and all non-underscore flags are True.

    post: (doi_record is None or doi_record.strip() == "") <= ("doi_record" in __return__)
    post: all((k in __return__) for k, v in flags.items() if (not k.startswith("_")) and (v is not True))
    post: (len(__return__) == 0) <= (doi_record is not None and doi_record.strip() != "")
    """
    blocking: List[str] = []
    for k, v in flags.items():
        if not k.startswith("_") and v is not True:
            blocking.append(k)
    if doi_record is None or doi_record.strip() == "":
        if "doi_record" not in blocking:
            blocking.append("doi_record")
    blocking.sort()
    return blocking


def strict_rank_gate_verdict(s0: float, null_scores: List[float]) -> Tuple[int, bool, float]:
    """Pure-Python core of evaluate_rank_gate (strict b == 0 rank gate).

    pre: math.isfinite(s0)
    pre: len(null_scores) > 0
    pre: all(math.isfinite(x) for x in null_scores)
    post: 0 <= __return__[0] <= len(null_scores)
    post: __return__[1] == (__return__[0] == 0)
    post: (s0 in null_scores) <= (not __return__[1])
    post: 0.0 < __return__[2] <= 1.0
    """
    b = 0
    for x in null_scores:
        if x >= s0:
            b += 1
    strict_pass = (b == 0)
    p_val = (1.0 + b) / (len(null_scores) + 1.0)
    return (b, strict_pass, p_val)
'''

pathlib.Path("tools/verify_shakeout/glue_contracts.py").write_text(code, encoding="utf-8")
print("[CREATED] tools/verify_shakeout/glue_contracts.py")
'@ | python -
```

Run CrossHair + Z3 on both glue functions (expected: exit `0`, zero counterexamples):

```powershell
$env:PYTHONPATH = "tools\verify_shakeout"

# Glue Function 1: DOI & run_gate blocking predicate
python -m crosshair check --per_condition_timeout 15 glue_contracts.blocking_gate_flags
Write-Host "blocking_gate_flags exit code      :" $LASTEXITCODE

# Glue Function 2: strict b == 0 rank gate + tie-failure guarantee
python -m crosshair check --per_condition_timeout 15 glue_contracts.strict_rank_gate_verdict
Write-Host "strict_rank_gate_verdict exit code :" $LASTEXITCODE
```

---

## Step 4 — Set Up & Smoke-Test the Isolated `ledger_closeout/` State-Machine Tracker

Creates `ledger_closeout/AGENTS_CLOSEOUT.md` and `ledger_closeout/ledger_closeout_runner.py` in a strictly isolated folder, then runs a self-contained temporary smoke test (using a temp CSV in `ledger_closeout/_selftest_tmp/`) to prove:
- non-Lean-able types (`coincidence`, `narrative`) are auto-`FIREWALLED`,
- a Lean-eligible claim (`derivation`) locks on its first terminal verdict,
- attempting to re-enter a locked claim is **refused** (`NO-REENTRY VIOLATION`),
- exceeding the per-claim strategy/attempt ceiling is **refused** (`BUDGET VIOLATION`).

```powershell
@'
import pathlib

base = pathlib.Path("ledger_closeout")
(base / "receipts").mkdir(parents=True, exist_ok=True)

contract_md = """# Old-Programme Closeout Contract (`ledger_closeout/` ONLY)

1. **Strict Scope Firewall:** Read and write ONLY inside `ledger_closeout/`. NEVER read, modify, or reference `engine_vectorpull/`, `lakes_vectorpull/`, `configs_vectorpull/`, `engine_vectorcompass/`, `configs_reach02/`, or `runs/`.
2. **Type Triage (Automatic):**
   - `definition`, `derivation`, `method` -> eligible for Lean 4.
   - `coincidence`, `empirical`, `narrative`, `analogy`, `speculative` -> immediately emit `FIREWALLED`.
3. **Hard Per-Claim Budget (No Endless Loops):**
   - `max_distinct_strategies = 3`
   - `max_lean_compiler_attempts = 15`
   - `max_wall_clock_seconds = 600` (10 minutes per claim)
   - On hitting ANY ceiling, write `UNRESOLVED-WITHIN-BUDGET` and move on. NEVER re-enter a locked claim.
4. **Allowed Terminal Verdicts (Exactly Five):**
   - `PROVED` (kernel-checked in Lean 4 with zero `sorry`/`admit`/`axiom` given stated postulates)
   - `REFUTED` (explicit counterexample or contradiction verified by Lean 4 or CrossHair+Z3)
   - `UNPROVABLE-IN-SET` (not expressible/derivable in available lemmas/operators)
   - `UNRESOLVED-WITHIN-BUDGET` (budget exhausted; leaning-falsified, not retried)
   - `FIREWALLED` (coincidence / empirical / narrative / analogy)
"""

runner_py = '''#!/usr/bin/env python3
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
'''

(base / "AGENTS_CLOSEOUT.md").write_text(contract_md, encoding="utf-8")
(base / "ledger_closeout_runner.py").write_text(runner_py, encoding="utf-8")
print("[CREATED] ledger_closeout/AGENTS_CLOSEOUT.md")
print("[CREATED] ledger_closeout/ledger_closeout_runner.py")
'@ | python -
```

Run the self-test to verify the state machine's auto-firewalling, budget cap, and no-reentry locks (leaves `ledger_closeout/receipts/` clean until you feed it your real `claims_126.csv`):

```powershell
python ledger_closeout\ledger_closeout_runner.py --selftest
```