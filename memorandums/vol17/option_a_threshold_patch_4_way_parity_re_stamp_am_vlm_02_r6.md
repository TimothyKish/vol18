# Option-A Threshold Patch & 4-Way Parity Re-Stamp (`AM-VLM-02-R6`)

**Hard Rules Enforced:**
* **Zero lakes rebuilt.** All four sealed control lakes (`C1`–`C4`) and historical `P1b`/`P2_SPARC` lakes stay untouched.
* **Nothing scored.** Zero live control runs execute.
* **DOI wall stays closed.** No `run_gate` boolean is flipped (`doi_sealed: false`, `doi_record: null`).

---

## Step 1 — Apply the 3-Field Option-A Patch & Verify Invariants (PowerShell)

Run from `C:\Users\timot\Downloads\Science\src\Unification\vol17` (make sure the closing `'@ | python -` starts at column 1):

```powershell
@'
import json, pathlib

p = pathlib.Path("configs_vectorpull/symbolic_recovery_control.json")
cfg = json.loads(p.read_text(encoding="utf-8"))

# Verify expected pre-patch values before mutating
c1 = cfg["controls"]["C1_Cepheid_Leavitt_Control"]
c2 = cfg["controls"]["C2_SPARC_BTFR_TrainOnly"]
c3 = cfg["controls"]["C3_Kepler_Exoplanets"]
c4 = cfg["controls"]["C4_SPARC_Planted_Law"]

c1["slope_abs_tolerance"] = 0.20
c2["r2_transfer_min"] = 0.60
c3["r2_transfer_min"] = 0.80

# Assert untouched thresholds & closed DOI wall
assert c1["r2_transfer_min"] == 0.50, f"Unexpected C1 r2_transfer_min: {c1['r2_transfer_min']}"
assert c2["slope_abs_tolerance"] == 0.35, f"Unexpected C2 slope_abs_tolerance: {c2['slope_abs_tolerance']}"
assert c3["slope_abs_tolerance"] == 0.15, f"Unexpected C3 slope_abs_tolerance: {c3['slope_abs_tolerance']}"
assert c4["slope_abs_tolerance"] == 0.05, f"Unexpected C4 slope_abs_tolerance: {c4['slope_abs_tolerance']}"
assert c4["r2_transfer_min"] == 0.15, f"Unexpected C4 r2_transfer_min: {c4['r2_transfer_min']}"
assert cfg["run_gate"]["doi_sealed"] is False, "DOI wall must remain closed!"
assert cfg["doi_record"] is None, "doi_record must remain null!"

p.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
print("[PATCHED] Option-A thresholds synced -> C1 tol=0.20 | C2 r2_min=0.60 | C3 r2_min=0.80")
print("[VERIFIED] Untouched fields intact; doi_sealed=False, doi_record=None")
'@ | python -
```

---

## Step 2 — Re-Stamp All Four Pre-Seal Receipts (~2.5 Minutes Total)

Run from `C:\Users\timot\Downloads\Science\src\Unification\vol17`:

```powershell
# 1. L-4: B3 null closure unit test (~1 sec)
python scripts_vectorpull\run_symbolic_controls.py --run-b3-closure-test

# 2. L-5: C4 i.i.d. check, C3 multiplicity strata, & full 64-hex reconciliation (~1 sec)
python scripts_vectorpull\run_symbolic_controls.py --reconcile-manifest

# 3. L-G: 5/5 negative-fixture refusal tests (~5 sec)
python scripts_vectorpull\run_symbolic_controls.py --run-negative-fixtures

# 4. L-F: Isolated synthetic operating-characteristics benchmark (~2.5 min)
python scripts_vectorpull\run_operating_characteristics.py
```

---

## Step 3 — Confirm 4-Way 64-Hex Parity & Honesty Guard (~1 sec)

```powershell
@'
import json, sys
sys.path.insert(0, "engine_vectorpull")
from config_loader import Config

cfg = Config.load("configs_vectorpull/symbolic_recovery_control.json")
h = cfg.hash()
paths = {
    "L-F_operating_characteristics": "runs/symbolic_control_operating_characteristics.receipt.json",
    "L-G_negative_fixtures":         "runs/symbolic_control_negative_fixtures.receipt.json",
    "L-4_b3_closure_unittest":       "runs/b3_null_closure_unittest.receipt.json",
    "L-5_b3_reconciliation":         "runs/symbolic_control_b3_reconciliation.receipt.json",
}

print("NEW CONFIG SHA-256:", h)
all_match = True
for k, v in paths.items():
    ok = (json.load(open(v, encoding="utf-8"))["config_sha256"] == h)
    all_match = all_match and ok
    print(f"  {k:32s}: {ok}")

c = cfg._d["controls"]
print("THRESHOLDS        :",
      "C1_tol=", c["C1_Cepheid_Leavitt_Control"]["slope_abs_tolerance"],
      "| C2_r2=", c["C2_SPARC_BTFR_TrainOnly"]["r2_transfer_min"],
      "| C3_r2=", c["C3_Kepler_Exoplanets"]["r2_transfer_min"])
print("DOI WALL CLOSED   :", cfg._d["run_gate"]["doi_sealed"] is False and cfg._d["doi_record"] is None)
print("4-WAY PARITY      :", all_match)
'@ | python -
```