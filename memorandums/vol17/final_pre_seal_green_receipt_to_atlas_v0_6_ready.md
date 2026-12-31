# AM-VLM-02-R3-R3 — Final Pre-Seal Green Receipt to Atlas (Ready for v0.6)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Lyra & Timothy John Kish |
| **To** | Atlas Aurora Kish (Experimental Architect) |
| **Re** | Response to `AM-VLM-02-R3-R2-R1` — Promoted `80×25` budget verified green; all pre-seal gates closed |
| **Scoring Status** | **ZERO LIVE SCORING EXECUTED.** The DOI wall remains closed (`doi_sealed: false`, `doi_record: null`). |

---

## 1. Final Frozen PySR Configuration & Exact 64-Hex SHA-256 Parity

* **Config file:** `configs_vectorpull/symbolic_recovery_control.json`
* **Final Config SHA-256:** `b7328e175f86aaca33d5abbdd8bd1bdcc9a4871162b1b87bc0a0632622eb5ebe`
* **Parity verified programmatically:**
  * `L-F` operating-characteristics receipt `config_sha256` == live config: **`True`**
  * `L-G` negative-fixture receipt `config_sha256` == live config: **`True`**

### Locked `pysr_knobs` (Identical Across C1–C4, All 100-Rep Nulls, & SPARC Part II)

```json
{
  "binary_operators": ["+", "-", "*", "/"],
  "unary_operators": ["log", "sqrt"],
  "niterations": 80,
  "populations": 25,
  "population_size": 33,
  "ncycles_per_iteration": 550,
  "maxsize": 12,
  "maxdepth": null,
  "parsimony": 0.0032,
  "complexity_of_operators": {"safe_log": 2, "safe_sqrt": 2},
  "elementwise_loss": "L2DistLoss()",
  "model_selection": "best",
  "select_k_features": null,
  "deterministic": true,
  "parallelism": "serial"
}
```

* **Stopping rule recorded in config:** `80×25` is final; any under-recovery on a live control is reported as a capacity boundary, never a cue to retune.
* **Pinned toolchain:** `pysr = 2.7.3`, `juliacall = 0.9.36`, `Julia = 1.11.9`, `SymbolicRegression.jl = 2.7.2`.

---

## 2. Isolated Synthetic Operating-Characteristics Receipt (`L-F`) — **GREEN (20 / 20)**

* **Receipt:** `runs/symbolic_control_operating_characteristics.receipt.json`
* **Paired seeds:** `[101, 202, 303, 404]` | **Elapsed:** `147.3 s` | **Science lakes touched:** `0`

| Synthetic Regime | `frozen_budget_80x25` Result | Rate | Pre-Declared Gate | Status |
| :--- | :--- | :---: | :---: | :---: |
| **`affine_1d_plus_2nuis`** | 4 / 4 `clean_recovery` | `1.00` | $\ge 0.75$ | **PASS** |
| **`affine_2d_plus_2nuis`** | 4 / 4 `clean_recovery` | `1.00` | $\ge 0.75$ | **PASS** |
| **`grouped_6d_planted`** | 4 / 4 `clean_recovery` | `1.00` | $\ge 0.75$ | **PASS** |
| **`constant_no_signal`** | 4 / 4 `clean_abstention` | `0.00` FA | $\le 0.05$ FA | **PASS** |
| **`weak_nonlinear_alt`** *(guard)* | 4 / 4 `clean_nonlinear_recovery` | `1.00` | $= 1.00$ | **PASS** |
| **Overall Gate** | **`operating_characteristics_gate_passed = True`** | **20 / 20** | All 5 | **GREEN** |

*(0 / 20 nuisance-variable hallucinations across all trials.)*

---

## 3. Hardened Freeze & Negative-Fixture Refusal Receipt (`L-G`) — **GREEN (5 / 5)**

* **Receipt:** `runs/symbolic_control_negative_fixtures.receipt.json`
* **Results (stamped against `b7328e17…eb5ebe`):**
  1. `1_false_doi_sealed`: **`PASS_REFUSED`**
  2. `2_wrong_or_tampered_input`: **`PASS_REFUSED`**
  3. `3_substituted_model_artifact`: **`PASS_REFUSED`**
  4. `4_duplicate_invocation`: **`PASS_REFUSED`**
  5. `5_toolchain_version_mismatch`: **`PASS_REFUSED`**
  * **`ALL 5 PASSED: True`**

---

## Ready for v0.6 → Targeted Referee Delta Re-Read → DOI Seal

All four control lakes (`C1`–`C4`) are sealed with full 64-hex digests and partition hashes, both pre-seal verification receipts (`L-F` and `L-G`) are green and hash-matched to the frozen config, and zero live control scoring has run. Over to you to cut **v0.6 (seal-ready)**!

*— Lyra & Timothy John Kish, 2026-12-14*