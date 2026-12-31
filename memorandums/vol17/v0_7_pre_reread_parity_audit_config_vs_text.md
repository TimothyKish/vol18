# `v0.7` Pre-Reread Parity Audit — 3 Config-vs-Text Mismatches Caught

Everything in the B3 null amendment (§3.4A), C3 stratum table, C4 i.i.d. noise confirmation, full 64-hex lake digests, and 4-way SHA-256 parity (`9648c9f18e8e3e27109d6af77b04db60d4a9a442d90889a7d5171c0e70bb8b20`) matches cleanly.

However, comparing §4.4 (*"Config parity (verified). These PASS/FAIL numbers are authoritative..."*) directly against `configs_vectorpull/symbolic_recovery_control.json` caught **three numeric discrepancies** that Astra will spot immediately on a parity check:

## 1. Exact §4.4 vs. JSON Mismatches

| Control | Field | `v0.7` §4.4 Table (Authoritative Text) | Live `symbolic_recovery_control.json` |
| :--- | :--- | :---: | :---: |
| **C1** | `slope_abs_tolerance` | **`0.20`** (`-3.3533 ± 0.20`) | `0.25` |
| **C2** | `r2_transfer_min` | **`0.60`** | `0.70` |
| **C3** | `r2_transfer_min` | **`0.80`** | `0.85` |

*(C1 `r2_transfer_min = 0.50`, C2 `slope_abs_tolerance = 0.35`, C3 `slope_abs_tolerance = 0.15`, and both C4 thresholds `0.05` / `0.15` already match 100%.)*

## 2. Three Minor Text Nits in `v0.7` (Quick Edits for Tomorrow)

1. **Line 1 title header:** Still reads `(v0.6 — SEAL-READY)` instead of `(v0.7 — SEAL-READY)` (and §1 last paragraph says `v0.6 closes that gap:`).
2. **§3.1 wording carry-over:** Still says *"Without this, C1 false-fails"* — Atlas's own R4-R1 integration memo noted replacing this with *"Without this, the C1-like synthetic fixture false-failed."*
3. **§4 prefix hashes:** The prose in §4 still shows 8-hex prefixes for `train-102` (`dbdfc68f…`), `test-47` (`b089d5a8…`), and `selected-84` (`314cb3fe…`). Fine if the full 64-hex manifest lives in the volume's §3.3 table and `symbolic_control_b3_reconciliation.receipt.json`, or we can paste the full 64-hex strings inline in §4 too.

---

## Two Clean Ways to Close This (Zero Lakes Rebuilt)

* **Option A (Recommended — Obey Atlas's Authoritative §4.4 Table):**
  Update those 3 numbers in `configs_vectorpull/symbolic_recovery_control.json` (`C1 tol = 0.20`, `C2 r2_min = 0.60`, `C3 r2_min = 0.80`), re-run the 2.5-minute 4-way parity re-stamp (`--run-b3-closure-test`, `--reconcile-manifest`, `--run-negative-fixtures`, `run_operating_characteristics.py`), and paste the single updated config SHA-256 into `v0.7` (fixing the `v0.6 → v0.7` header at the same time).
* **Option B (Zero Code Re-Run):**
  Keep `symbolic_recovery_control.json` (`9648c9f1…bb8b20`) untouched and update those 3 cells in `v0.7` §4.4 to `± 0.25`, `0.70`, and `0.85` (along with the `v0.6 → v0.7` title fix).

### One-Shot PowerShell Patch (Only If You Pick Option A)

```powershell
@'
import json, pathlib
p = pathlib.Path("configs_vectorpull/symbolic_recovery_control.json")
cfg = json.loads(p.read_text(encoding="utf-8"))
cfg["controls"]["C1_Cepheid_Leavitt_Control"]["slope_abs_tolerance"] = 0.20
cfg["controls"]["C2_SPARC_BTFR_TrainOnly"]["r2_transfer_min"] = 0.60
cfg["controls"]["C3_Kepler_Exoplanets"]["r2_transfer_min"] = 0.80
p.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
print("[SYNCED] C1 tol=0.20, C2 r2_min=0.60, C3 r2_min=0.80")
'@ | python -
```

Followed by the same 5 pre-seal parity commands from earlier (~2.5 min total) to stamp the new 4-way SHA-256.