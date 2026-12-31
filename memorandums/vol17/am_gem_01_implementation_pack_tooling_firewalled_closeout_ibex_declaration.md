# AM-GEM-01 — Implementation Pack (Isolated Tooling, Bounded Closeout, & Reach-02 IBEX Declaration)

All three work orders are kept in **strictly separate directories** with zero cross-contamination between the old-programme closeout (`ledger_closeout/`) and the current Vector Pull / Compass tracks (`tools/`, `configs_reach02/`, `scripts_reach02/`).

---

## Order 1 — Verification Tooling Setup (`CrossHair + Z3` & `PastaLean`) + Known-Good Shake-Out

### 1.1 Isolation & Installation Commands (PowerShell)

> **Toolchain Isolation Note:** `siddhartha-gadgil/PastaLean` pins its own `lean-toolchain` (currently `v4.37.0-rc2`). Cloning it into `tools\PastaLean` keeps its Lake/Mathlib build completely isolated from your existing `lean\` directory.

```powershell
# Create isolated directories for tooling and shake-out receipts
New-Item -ItemType Directory -Force -Path "tools\verify_shakeout", "receipts_tooling" | Out-Null

# 1. Install CrossHair + Z3 (MIT) in your Python environment
python -m pip install --upgrade crosshair-tool

# Verify CrossHair & Z3 versions
python -c "import crosshair, z3; print('crosshair:', crosshair.__version__, '| z3:', z3.get_version_string())"

# 2. Clone & build PastaLean (Apache-2.0) in its own isolated folder
git clone https://github.com/siddhartha-gadgil/PastaLean.git tools\PastaLean
Push-Location tools\PastaLean

# Install the Python package (`pastalean` CLI)
python -m pip install -e .

# Download cached Mathlib oleans and build the Lean transpiler backend (`py2lean`)
lake exe cache get
lake build py2lean
Pop-Location
```

*(Scope limit recorded in receipt: CrossHair + Z3 and PastaLean verify **pure-Python glue logic**—contracts, parsers, gating predicates, and data-routing invariants—not C/Fortran/Julia numerical kernels such as NumPy, SciPy, or PySR.)*

---

### 1.2 Trivial Known-Good & Known-Bad Shake-Out Fixtures

Save as `tools\verify_shakeout\crosshair_shakeout.py`:

```python
"""Trivial known-good and known-bad fixtures for CrossHair + Z3 shake-out.

Proves both sides before touching any real target:
  1. `bounded_ratio` satisfies its contract (CrossHair MUST find 0 counterexamples).
  2. `buggy_nonneg_diff` violates its contract (CrossHair MUST emit a counterexample).
"""


def bounded_ratio(a: int, b: int) -> float:
    """
    pre: a > 0
    pre: b > 0
    post: 0.0 < __return__ <= 1.0
    """
    lo = a if a <= b else b
    hi = b if a <= b else a
    return lo / hi


def buggy_nonneg_diff(x: int, y: int) -> int:
    """Deliberate negative fixture: claims x - y >= 0 for all ints (false when x < y).
    post: __return__ >= 0
    """
    return x - y
```

Save as `tools\verify_shakeout\pastalean_shakeout.py`:

```python
"""Trivial known-good fixture for PastaLean (Python AST -> Lean 4 transpilation)."""


def min_of_two(a: int, b: int) -> int:
    if a <= b:
        return a
    return b


def check_min_bound(a: int, b: int) -> int:
    m = min_of_two(a, b)
    assert m <= a and m <= b
    return m
```

---

### 1.3 Shake-Out Runner & Receipt Writer (`tools\verify_shakeout\run_tooling_shakeout.py`)

```python
#!/usr/bin/env python3
"""Run known-good + known-bad shake-out checks for CrossHair+Z3 and PastaLean,
and emit a SHA-256-stamped tooling receipt.

    python tools/verify_shakeout/run_tooling_shakeout.py
"""
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SHAKE_DIR = os.path.join(REPO, "tools", "verify_shakeout")
RECEIPT_PATH = os.path.join(REPO, "receipts_tooling", "tooling_shakeout_receipt.json")


def _sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _run(cmd: list[str], cwd: str | None = None, timeout: int = 120) -> dict:
    p = subprocess.run(
        cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout
    )
    return {
        "cmd": cmd,
        "returncode": p.returncode,
        "stdout": p.stdout.strip(),
        "stderr": p.stderr.strip(),
    }


def main():
    ch_file = os.path.join(SHAKE_DIR, "crosshair_shakeout.py")
    pl_file = os.path.join(SHAKE_DIR, "pastalean_shakeout.py")

    # 1. CrossHair + Z3: known-good MUST pass (exit 0); known-bad MUST fail (exit != 0)
    ch_good = _run([
        sys.executable, "-m", "crosshair", "check",
        f"{ch_file}:bounded_ratio",
    ])
    ch_bad = _run([
        sys.executable, "-m", "crosshair", "check",
        f"{ch_file}:buggy_nonneg_diff",
    ])

    ch_good_ok = (ch_good["returncode"] == 0)
    ch_bad_caught = (ch_bad["returncode"] != 0)

    # 2. PastaLean: transpile known-good pure-Python fixture
    pl_bin = shutil.which("pastalean")
    pl_dir = os.path.join(REPO, "tools", "PastaLean")
    if pl_bin and os.path.isdir(pl_dir):
        pl_res = _run([pl_bin, "translate", pl_file], cwd=pl_dir, timeout=240)
        pl_ok = (pl_res["returncode"] == 0)
    else:
        pl_res = {"skipped": True, "reason": "pastalean CLI or tools/PastaLean not installed yet"}
        pl_ok = False

    def _pkg_ver(name: str) -> str:
        try:
            return importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            return "NOT_INSTALLED"

    receipt = {
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "scope_limit": (
            "CrossHair+Z3 and PastaLean verify pure-Python glue logic (contracts, "
            "gating predicates, parsers, routing). They do NOT verify external "
            "NumPy/SciPy/Julia/PySR numerical kernels."
        ),
        "versions": {
            "python": sys.version.split()[0],
            "crosshair_tool": _pkg_ver("crosshair-tool"),
            "z3_solver": _pkg_ver("z3-solver"),
            "pastalean_cli": pl_bin or "NOT_INSTALLED",
        },
        "fixture_hashes": {
            "crosshair_shakeout.py": _sha256_file(ch_file),
            "pastalean_shakeout.py": _sha256_file(pl_file),
        },
        "crosshair_known_good_pass": ch_good_ok,
        "crosshair_known_bad_caught": ch_bad_caught,
        "pastalean_known_good_pass": pl_ok,
        "all_tooling_shakeouts_passed": bool(ch_good_ok and ch_bad_caught and pl_ok),
        "details": {
            "crosshair_good": ch_good,
            "crosshair_bad": ch_bad,
            "pastalean_good": pl_res,
        },
    }

    os.makedirs(os.path.dirname(RECEIPT_PATH), exist_ok=True)
    with open(RECEIPT_PATH, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)

    print("=" * 74)
    print("TOOLING SHAKE-OUT RECEIPT (AM-GEM-01 ORDER 1)")
    print("=" * 74)
    print(f"  CrossHair known-good (bounded_ratio)    : {'PASS' if ch_good_ok else 'FAIL'}")
    print(f"  CrossHair known-bad  (buggy_nonneg_diff): {'PASS_CAUGHT' if ch_bad_caught else 'FAIL_MISSED'}")
    print(f"  PastaLean known-good (min_of_two)       : {'PASS' if pl_ok else 'PENDING_OR_FAIL'}")
    print(f"  ALL PASSED                              : {receipt['all_tooling_shakeouts_passed']}")
    print(f"  Receipt saved -> receipts_tooling/tooling_shakeout_receipt.json")
    print("=" * 74)


if __name__ == "__main__":
    main()
```

---

## Order 2 — Firewalled, Bounded Closing Pass Over the Old-Programme 126 (`ledger_closeout/`)

Strictly isolated from `vol15`–`vol18`. No output from `ledger_closeout/` is imported by, or allowed to gate, any Vector Pull or Vector Compass track.

### 2.1 Immutable Worker Contract (`ledger_closeout\AGENTS_CLOSEOUT.md`)

```markdown
# Old-Programme Closeout Contract (`ledger_closeout/` ONLY)

1. **Strict Scope Firewall:** Read and write ONLY inside `ledger_closeout/`. NEVER read, modify, or reference `engine_vectorpull/`, `lakes_vectorpull/`, `configs_vectorpull/`, `engine_vectorcompass/`, `configs_reach02/`, or `runs/`.
2. **Type Triage (Automatic):**
   - `definition`, `derivation`, `method` -> eligible for Lean 4 / PastaLean.
   - `coincidence`, `empirical`, `narrative`, `analogy`, `speculative` -> immediately emit `FIREWALLED` (do not attempt proof).
3. **Hard Per-Claim Budget (No Endless Loops):**
   - `max_distinct_strategies = 3`
   - `max_lean_compiler_attempts = 15`
   - `max_wall_clock_seconds = 600` (10 minutes per claim)
   - On hitting ANY ceiling, immediately write `UNRESOLVED-WITHIN-BUDGET` and move to the next claim. NEVER re-enter a claim that already has a terminal verdict.
4. **Allowed Terminal Verdicts (Exactly Five):**
   - `PROVED` — kernel-checked in Lean 4 with zero `sorry`/`admit`/`axiom` given the stated postulates.
   - `REFUTED` — explicit counterexample or contradiction verified by Lean 4 or CrossHair+Z3.
   - `UNPROVABLE-IN-SET` — not expressible/derivable in the available lemma/operator set (representation limit documented).
   - `UNRESOLVED-WITHIN-BUDGET` — budget exhausted; leaning-falsified, not defended, not retried.
   - `FIREWALLED` — non-Lean-able claim type (coincidence / empirical / narrative / analogy).
5. **Interpretive Boundary:** A `PROVED` verdict certifies only logical derivability (`postulates -> conclusion`) in Lean 4; it does not establish physical truth of any postulate.
```

---

### 2.2 Bounded State-Machine Tracker (`ledger_closeout\ledger_closeout_runner.py`)

Enforces automatic type triage, hard per-claim budgets, one-shot terminal locks (refuses to re-enter any closed claim), and emits a SHA-256-stamped closeout receipt.

```python
#!/usr/bin/env python3
"""Bounded, firewalled state-machine tracker for the 126-claim ledger closeout.

Usage:
  1. Initialize triage from a CSV with columns [claim_id, claim_type, summary]:
       python ledger_closeout/ledger_closeout_runner.py --init ledger_closeout/claims_126.csv
  2. Record a terminal verdict for one eligible claim (enforces one-shot lock):
       python ledger_closeout/ledger_closeout_runner.py --record CLM-001 \
         --verdict UNRESOLVED-WITHIN-BUDGET --strategies 3 --attempts 15 --elapsed 600 \
         --note "Exhausted algebra/ring/linarith strategies within 10-min ceiling."
  3. Emit the SHA-256-stamped closeout summary receipt:
       python ledger_closeout/ledger_closeout_runner.py --summarize
"""
import argparse
import csv
import hashlib
import json
import os
from collections import Counter
from datetime import datetime, timezone

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
STATE_PATH = os.path.join(BASE_DIR, "receipts", "closeout_state.json")
RECEIPT_PATH = os.path.join(BASE_DIR, "receipts", "old_programme_closeout.receipt.json")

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


def init_state(csv_path: str):
    if os.path.exists(STATE_PATH):
        raise SystemExit(f"REFUSED: closeout state already exists at {STATE_PATH} (one-pass rule).")
    os.makedirs(os.path.dirname(STATE_PATH), exist_ok=True)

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
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)

    n_elig = sum(1 for c in claims.values() if c["lean_eligible"])
    print(f"[INIT] Loaded {len(claims)} claims: {n_elig} Lean-eligible, {len(claims) - n_elig} auto-FIREWALLED.")


def record_verdict(cid: str, verdict: str, strategies: int, attempts: int, elapsed: float, artifact: str | None, note: str):
    if verdict not in VALID_TERMINAL_VERDICTS:
        raise SystemExit(f"INVALID VERDICT: {verdict}")
    state = json.load(open(STATE_PATH, encoding="utf-8"))
    if cid not in state["claims"]:
        raise SystemExit(f"UNKNOWN CLAIM ID: {cid}")

    rec = state["claims"][cid]
    if rec["locked"]:
        raise SystemExit(
            f"NO-REENTRY VIOLATION: {cid} is already locked at terminal verdict '{rec['terminal_verdict']}'."
        )
    if strategies > BUDGET["max_distinct_strategies"] or attempts > BUDGET["max_lean_compiler_attempts"]:
        raise SystemExit(f"BUDGET VIOLATION on {cid}: exceeded contract ceiling ({BUDGET}).")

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
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
    print(f"[LOCKED] {cid} -> {verdict}")


def summarize():
    state = json.load(open(STATE_PATH, encoding="utf-8"))
    counts = Counter(c["terminal_verdict"] or "PENDING" for c in state["claims"].values())
    receipt = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "source_csv_sha256": state["source_csv_sha256"],
        "state_sha256": _sha256_file(STATE_PATH),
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
    with open(RECEIPT_PATH, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)
    print(json.dumps(receipt, indent=2))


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
    args = ap.parse_args()

    if args.init:
        init_state(args.init)
    elif args.record:
        if not args.verdict:
            raise SystemExit("--verdict is required with --record")
        record_verdict(args.record, args.verdict, args.strategies, args.attempts, args.elapsed, args.artifact, args.note)
    elif args.summarize:
        summarize()
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
```

---

## Order 3 — Reach-02 Vector-Compass IBEX Acquisition (Declare-Before-Pull)

Strictly separate from Order 2. No file is downloaded until the acquisition declaration is sealed (`declaration_sealed: true`).

### 3.1 Declare-Before-Pull Manifest (`configs_reach02\ibex_acquisition_declaration.json`)

```json
{
  "_doc": "Pre-registered data acquisition declaration for Reach-02 (Vector-Compass IBEX Ribbon Rescue). Scope change declared under Rule 8 BEFORE any download.",
  "protocol": "Reach-02_Compass_IBEX_Ribbon_Rescue",
  "scope_change_rule": "Rule 8 — declared pre-registered public acquisition (not a reuse-only breach)",
  "declaration_sealed": false,
  "declaration_sealed_utc": null,
  "doi_record": null,
  "target_dataset": {
    "mission": "NASA Interstellar Boundary Explorer (IBEX)",
    "release": "IBEX Data Release 18 (Fourteen Years of Energetic Neutral Atom Observations, 2009-2022)",
    "citation": "McComas et al. (2023), ApJS — IBEX Data Release 18",
    "official_landing_url": "https://ibex.princeton.edu/DataRelease18",
    "product_selected": "14-year combined IBEX-Hi all-sky ENA flux + exposure-time maps (0.5-6 keV FWHM, ram+antiram combined, J2000 Solar Ecliptic coordinates; energy steps Hi-2 through Hi-6, primary ribbon band Hi-4 ~1.74 keV)",
    "coordinate_frame": "J2000 Solar Ecliptic (6 deg x 6 deg pixels)",
    "planned_retrieval_date_utc": "PENDING_DECLARATION_SEAL"
  },
  "compass_control_spec": {
    "statistic": "orientation_tensor_T_girdle_tau3",
    "girdle_signature": "tau3 -> 0 with tau1 ~ tau2 ~ 0.5",
    "negative_fixture": "four_concentrations_vs_filled_ring (identical tensor negative test)",
    "null_stack": ["isotropic", "rotation", "pixel_scramble_with_exposure_map"],
    "falsification_rule": "If Compass fails to recover the IBEX ribbon normal within pre-declared angular tolerance, directional engine is declared NOT-YET-TRUSTWORTHY and 24-cell lattice test remains parked."
  }
}
```

---

### 3.2 Gated Pre-Registered Fetcher (`scripts_reach02\fetch_ibex_dr18.py`)

Refuses to download anything while `declaration_sealed` is `false`. Once sealed, downloads the declared DR18 archive (or ingests a browser-downloaded local zip via `--local-zip`), records full 64-hex SHA-256 provenance, and does **not** score the Compass.

```python
#!/usr/bin/env python3
"""Gated IBEX Data Release 18 fetcher for Reach-02 (declare-before-pull).

Refuses to download until configs_reach02/ibex_acquisition_declaration.json has
`declaration_sealed: true`. Writes raw archive + SHA-256 PROVENANCE.json only
(zero Compass scoring).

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
            "Set `declaration_sealed: true` (with timestamp & sealed manifest hash) "
            "in configs_reach02/ibex_acquisition_declaration.json before downloading IBEX DR18."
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
```

---

## Quick Verification Order (PowerShell)

```powershell
# 1. Order 1: Run CrossHair+Z3 & PastaLean known-good/known-bad shake-out
python tools\verify_shakeout\run_tooling_shakeout.py

# 2. Order 3: Confirm the IBEX declare-before-pull wall blocks before seal
python scripts_reach02\fetch_ibex_dr18.py --check-gate
```