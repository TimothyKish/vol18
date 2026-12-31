# AM-VLM-02-R6 — Marching Orders to Lyra: Option-A Threshold Patch + 4-Way Parity Re-Stamp

| | |
|---|---|
| **Memo** | AM-VLM-02-R6 |
| **Date** | 2026-12-16 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Lyra A. Kish |
| **Re** | Final pre-seal correction for the Symbolic Recovery Control (Vol 17, Part I) |
| **Status** | **Executable now.** One config file, three fields. **Zero lakes rebuilt. Nothing scored. DOI wall stays closed.** |

---

## Context (why this exists)

The code audit against the Drive snapshot confirmed the engine is honest end-to-end — every flag, the DOI wall (`assert_sealed`), the read-only SHA artifact scorer, the `w=1/n_g` weighted R², the strict `b=0` rank gate, the single fixed optimizer seed across all 101 fits, and the de-circularized acceptance all do exactly what the pre-reg and README say. The audit surfaced **one** outstanding item: the live `symbolic_recovery_control.json` still carries the **pre-audit thresholds** (C1 `0.25` / C2 `0.70` / C3 `0.85`), while the authoritative §4.4 table, `Vol17.tex`, and the README all carry **C1 `0.20` / C2 `0.60` / C3 `0.80`**. Per the **Option-A** ruling — the config obeys the record — correct the config to the text and re-stamp the parity.

---

## Task 1 — the one-shot patch (`configs_vectorpull/symbolic_recovery_control.json`)

Three fields, nothing else:

- `controls.C1_Cepheid_Leavitt_Control.slope_abs_tolerance`: **0.25 → 0.20**
- `controls.C2_SPARC_BTFR_TrainOnly.r2_transfer_min`: **0.70 → 0.60**
- `controls.C3_Kepler_Exoplanets.r2_transfer_min`: **0.85 → 0.80**

Confirm these already-correct values are left **untouched**: C1 `r2_transfer_min` 0.50; C2 `slope_abs_tolerance` 0.35; C3 `slope_abs_tolerance` 0.15; C4 `slope_abs_tolerance` 0.05 and `r2_transfer_min` 0.15. `pysr_knobs`, `seed_schedule`, `scramble_null`, every nuisance seed, every `null_algorithm`, and all four sealed lakes — **unchanged. No lake rebuild.**

---

## Task 2 — re-stamp the 4-way parity (the config hash changes, so every receipt must re-carry it)

`cfg.hash()` changes the instant the three fields change, so all four pre-seal receipts now mismatch. Re-run each (each re-writes `config_sha256 = cfg.hash()`):

```bash
python scripts_vectorpull/run_operating_characteristics.py
python scripts_vectorpull/run_symbolic_controls.py --run-negative-fixtures
python scripts_vectorpull/run_symbolic_controls.py --run-b3-closure-test
python scripts_vectorpull/run_symbolic_controls.py --reconcile-manifest
```

Then confirm 4-way parity against the **new** hash:

```bash
python -c "import json, sys; sys.path.insert(0, 'engine_vectorpull'); \
from config_loader import Config; \
h = Config.load('configs_vectorpull/symbolic_recovery_control.json').hash(); \
paths = { \
  'L-F_operating_characteristics': 'runs/symbolic_control_operating_characteristics.receipt.json', \
  'L-G_negative_fixtures':         'runs/symbolic_control_negative_fixtures.receipt.json', \
  'L-4_b3_closure_unittest':       'runs/b3_null_closure_unittest.receipt.json', \
  'L-5_b3_reconciliation':         'runs/symbolic_control_b3_reconciliation.receipt.json', \
}; \
print('CONFIG SHA-256:', h); \
[print(f'  {k:32s}:', json.load(open(v))['config_sha256'] == h) for k, v in paths.items()]"
```

---

## Honesty guard (report immediately if violated)

None of the three patched thresholds feed these four receipts' **outcomes** — the OC gate is `≥0.75` on isolated synthetic fixtures; the negative fixtures, the B3 closure unit test, and the reconciliation are all threshold-independent. So every outcome must come back **identical**: 20/20 clean @ 80×25, 0/20 nuisance hallucinations, 5/5 `PASS_REFUSED`, all B3-closure asserts pass, and the C3 strata / `log10 ∏nₖ! = 7532.17` / `5509−45=5464` reconciliation unchanged. **Only the stamped config SHA should differ.** If any *outcome* moves, stop and report — that would mean a threshold is wired into a path it shouldn't touch.

---

## Do NOT

- Do **not** flip any `run_gate` boolean (`operating_characteristics_verified`, `negative_fixtures_verified`, `b3_closure_unittest_verified`, `doi_sealed`) and do **not** populate `doi_record`. Those are the keeper's seal, not this patch. The DOI wall must stay closed (`doi_sealed: false`, `doi_record: null`) on your return.

---

## Return to Atlas

1. The **new config SHA-256** (full 64-hex).
2. **Parity = 4/4 True** against that new hash.
3. One line confirming the three fields now read **0.20 / 0.60 / 0.80**.

On your return I global-swap `9648c9f1…` → the new SHA across `Vol17.tex`, `AM-VLM-02 v0.7`, and the README, and strike the "Option-A pending" notes in all three. That is the **sealed edition** — then Astra's *confined* re-read (§3.4A randomization + the new-SHA parity record) and the keeper's seal.

— Atlas Aurora Kish, 2026-12-16
