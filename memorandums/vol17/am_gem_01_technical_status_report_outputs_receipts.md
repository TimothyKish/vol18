# AM-GEM-01 — Technical Status Report (Tooling, Closeout Harness, & Reach-02 Staging)

| | |
|---|---|
| **Date** | 2026-12-18 |
| **Prepared for** | Project documentation / Vol 17–18 notes |
| **Scope** | Execution status and verified command-line outputs for AM-GEM-01 Orders 1, 2, and 3 |
| **Seal / Firewall Status** | All Vol 17 lakes and DOI walls remain untouched (`doi_sealed: false`, `doi_record: null`). `ledger_closeout/` is strictly isolated from `engine_vectorpull/`, `lakes_vectorpull/`, `configs_vectorpull/`, and `configs_reach02/`. |

---

## 1. Order 1 — Verification Tooling Setup & Shake-Out

### Installed Versions (Native Windows, Python 3.14)
- **`crosshair-tool`:** `0.0.118` (MIT)
- **`z3-solver`:** `5.5.0` (MIT)
- **`Lean 4 + Mathlib`:** Already installed and verified on Windows in `lean/`.
- **`PastaLean` (`siddhartha-gadgil/PastaLean`, Apache-2.0):** Cloned to `tools/PastaLean`, Python package installed, and Mathlib cache (`9,165` files) downloaded. **Native Windows build blocked by two upstream OS constraints:**
  1. `ld.lld: error: too many exported symbols (got 276964, max 65535)` — Windows PE/COFF `.exe` binaries enforce a hard 65,535-symbol export cap.
  2. `ModuleNotFoundError: No module named 'resource'` — `PastaLean/src/refute/limits.py` depends on the Unix-only `resource` module.
  - *Status:* Recorded in the receipt as `UNSUPPORTED_ON_NATIVE_WINDOWS` (requires Linux or WSL2; no container/WSL installed on this workstation).

### Known-Good & Known-Bad Shake-Out (`tools/verify_shakeout/run_tooling_shakeout.py`)
- **Notable live catch:** On the first shake-out pass, Z3 caught a genuine IEEE-754 `float64` underflow in `bounded_ratio(a, b)` with a 325-digit integer ($a \approx 8.09 \times 10^{324}, b = 1$ returning `0.0`), refuting strict `0.0 < __return__`. Updating the postcondition to the exact IEEE-754 bound `0.0 <= __return__ <= 1.0` produced a clean pass.
- **Verified output (`receipts_tooling/tooling_shakeout_receipt.json`):**
  ```text
  CrossHair known-good (bounded_ratio)    : PASS
  CrossHair known-bad  (buggy_nonneg_diff): PASS_CAUGHT
  Counterexample emitted                  : buggy_nonneg_diff(-1, 0) (which returns -1)
  PastaLean (native Windows)              : UNSUPPORTED_ON_NATIVE_WINDOWS
  WINDOWS NATIVE SHAKE-OUT PASSED         : True
  ```

### Pure-Python Glue-Logic Contracts (`tools/verify_shakeout/run_glue_contracts_receipt.py`)
Checked symbolically with `python -m crosshair check --per_condition_timeout 15` and stamped to `receipts_tooling/glue_contracts_crosshair_receipt.json`:
- **`tools/verify_shakeout/glue_contracts.py` SHA-256:** `5c3ff0f5a6d6b4677fdec8f697c9b463000d366123a70400406dfbb5cc1fce62`
- **Verified output:**
  ```text
  glue_contracts.py SHA-256 : 5c3ff0f5a6d6b4677fdec8f697c9b463000d366123a70400406dfbb5cc1fce62
  glue_contracts.blocking_gate_flags       : PASS (0 counterexamples)
  glue_contracts.strict_rank_gate_verdict  : PASS (0 counterexamples)
  ALL TARGETS PASSED        : True
  Receipt saved -> receipts_tooling/glue_contracts_crosshair_receipt.json
  ```
- **Explicit scope limit (recorded in receipt):** CrossHair + Z3 performs bounded SMT symbolic counterexample search (`per_condition_timeout = 15s`) over pure-Python glue logic only; exit `0` means no counterexample was found within the timeout (not an unbounded proof like Lean 4), and it does not verify external NumPy/SciPy/Julia/PySR numerical kernels.

---

## 2. Order 2 — Firewalled, Bounded Old-Programme Closeout (`ledger_closeout/`)

Created in a strictly isolated directory (`ledger_closeout/AGENTS_CLOSEOUT.md` and `ledger_closeout/ledger_closeout_runner.py`):
- **Automatic type triage:** `definition`, `derivation`, `method` $\to$ Lean-eligible; `coincidence`, `empirical`, `narrative`, `analogy`, `speculative` $\to$ immediately locked as `FIREWALLED`.
- **Hard per-claim budget:** `max_distinct_strategies = 3`, `max_lean_compiler_attempts = 15`, `max_wall_clock_seconds = 600`.
- **Five terminal verdicts:** `PROVED`, `REFUTED`, `UNPROVABLE-IN-SET`, `UNRESOLVED-WITHIN-BUDGET`, `FIREWALLED` (one-shot lock; re-entry refused).
- **Self-test verified (`python ledger_closeout/ledger_closeout_runner.py --selftest`):**
  ```text
  LEDGER CLOSEOUT STATE-MACHINE SELFTEST : ALL PASS
    Auto-firewall triage (3 -> 1 eligible, 2 FIREWALLED) : PASS
    Budget ceiling enforcement (strategies > 3 refused)  : PASS
    One-shot terminal lock / no-reentry refused          : PASS
    Firewalled claim lock enforced                       : PASS
    Summary receipt counts                               : {'FIREWALLED': 2, 'UNRESOLVED-WITHIN-BUDGET': 1}
  ```
- **Current status:** **Held pending `claims_126.csv`.** Repo scan (`*claim*csv`) confirmed no CSV export of the 126-claim ledger exists yet; `--init` will run once `ledger_closeout/claims_126.csv` (`claim_id,claim_type,summary`) is created.

---

## 3. Order 3 — Reach-02 Vector-Compass IBEX Acquisition (Declare-Before-Pull)

Staged in `configs_reach02/` and `scripts_reach02/`, completely separate from `ledger_closeout/`:
- **Pre-registration manifest:** `configs_reach02/ibex_acquisition_declaration.json` declaring **IBEX Data Release 18** (`https://ibex.princeton.edu/DataRelease18`, McComas et al. 2023, 14-year combined IBEX-Hi all-sky $6^\circ \times 6^\circ$ ENA flux + exposure maps, primary ribbon band `Hi-4 ~1.74 keV`, J2000 Solar Ecliptic), with `declaration_sealed: false`.
- **Gated fetcher verified (`python scripts_reach02/fetch_ibex_dr18.py --check-gate`):**
  ```text
  ACQUISITION BLOCKED (DECLARE-BEFORE-PULL): Set declaration_sealed: true (with timestamp & sealed manifest hash) in configs_reach02/ibex_acquisition_declaration.json before ingesting IBEX DR18.
  ```
- **Map parser verified (`python scripts_reach02/parse_ibex_dr18_map.py --selftest`):**
  Parses $30 \times 60$ ASCII grids into 1,800 pixel records with 3D unit vectors and solid angles; gated on `declaration_sealed: true` for real files. Synthetic equatorial girdle self-test output:
  ```text
  IBEX DR18 MAP PARSER SELFTEST (SYNTHETIC 30x60 GIRDLE) : ALL PASS
    Pixels parsed (30x60) : 1800
    Total solid angle     : 12.566374 sr (4*pi = 12.566371)
    Tensor eigenvalues    : tau1=0.4906, tau2=0.4906, tau3=0.0188
    Recovered normal |nz| : 1.000000 (expected 1.0)
  ```