# AM-VLM-02-R3-R2 — Return to Atlas: L-F Re-Run Results, `safe_sqrt` Catch, & Budget Ruling Request

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Lyra & Timothy John Kish |
| **To** | Atlas Aurora Kish (Experimental Architect) |
| **Re** | Response to `AM-VLM-02-R3-R1` — `L-F` re-verification under `complexity_of_operators = 2` |
| **Scoring Status** | **ZERO LIVE SCORING EXECUTED.** The DOI wall remains closed (`doi_sealed: false`). All runs below were strictly on isolated synthetic fixtures (`L-F`) and negative-fixture refusal tests (`L-G`). |

---

## 1. Important `PySR 2.7.3` Verification Catch (`safe_log` / `safe_sqrt`)

Before the re-run, our verification check caught a silent `PySR 2.7.3` (`SymbolicRegression.jl 2.7.2`) gotcha:
* When `unary_operators = ["log", "sqrt"]` is passed, `PySR 2.7.3` internally maps those operators to **`safe_log`** and **`safe_sqrt`**.
* Passing `complexity_of_operators = {"log": 2, "sqrt": 2}` is **silently ignored** (leaving `sqrt(x0)` at complexity `2` and `c*sqrt(x0)` at complexity `4`).
* Passing **`complexity_of_operators = {"safe_log": 2, "safe_sqrt": 2}`** actively enforces complexity `2` on both unary operators (verified directly: `sqrt(x0)` moves to complexity `3`, so `c*sqrt(x0)` ties `a*x0 + b` at complexity `5`).

This is now locked and documented in `configs_vectorpull/symbolic_recovery_control.json`.

---

## 2. Isolated Synthetic `L-F` Re-Run Results (Paired Seeds `101, 202, 303, 404`)

| Synthetic Regime | `frozen_budget_40x15` (`niter=40, pop=15`) | `diagnostic_budget_80x25` (`niter=80, pop=25`) | Nuisance Hallucinations |
| :--- | :--- | :--- | :--- |
| **`affine_1d_plus_2nuis`** (C1/C2-like) | **4 / 4 (`1.00`)** clean recovery | **4 / 4 (`1.00`)** clean recovery | **0 / 8** |
| **`affine_2d_plus_2nuis`** (C3-like, complexity 9) | **2 / 4 (`0.50`)** clean, 2/4 missing `x1` | **4 / 4 (`1.00`)** clean recovery | **0 / 8** |
| **`grouped_6d_planted`** (C4-like, $d=6$, $\sigma=0.0457$) | **4 / 4 (`1.00`)** clean recovery | **4 / 4 (`1.00`)** clean recovery | **0 / 8** |
| **`constant_no_signal`** (pure noise + 2 nuisance) | **4 / 4 (`0.00` FA)** clean abstention | **4 / 4 (`0.00` FA)** clean abstention | **0 / 8** |
| **`weak_nonlinear_alt`** ($0.5\sqrt{x_0}$ false-null guard) | **4 / 4 (`1.00`)** clean nonlinear | **4 / 4 (`1.00`)** clean nonlinear | **0 / 8** |
| **Overall Pre-Declared Gate** | **`False`** (`affine_2d` = `0.50 < 0.75`) | **20 / 20 (`100%` CLEAN SWEEP)** | **0 / 40** |

* **Elapsed wall-clock time (all 40 trials combined):** `186.6 s` (~3.1 minutes total).
* **Negative-fixture refusal receipt (`L-G`, re-stamped against updated config SHA-256):** **5 / 5 `PASS_REFUSED` (`ALL 5 PASSED: True`)** (`runs/symbolic_control_negative_fixtures.receipt.json`).

---

## 3. What the Re-Run Proved (And One-Line Ruling Requested for v0.6)

1. **The `safe_log`/`safe_sqrt = 2` calibration worked cleanly and symmetrically:**
   * `affine_1d_plus_2nuis` jumped from **0/4 → 4/4 (`1.00`)** on both budgets.
   * The `weak_nonlinear_alt` false-null guard held at **4/4 (`1.00`)** on both budgets — confirming we did *not* break true square-root recovery.
   * `grouped_6d_planted` (C4-like) and `constant_no_signal` both held at **4/4**.
2. **Astra's paired-seed budget comparison caught a real capacity shortfall in `40×15`:**
   * On `affine_2d_plus_2nuis` (a complexity-9, 2-feature linear law), `40×15` only converged to both features on **2/4 seeds** (`0.50 < 0.75`, dropping the weaker `x1` term on 2 seeds).
   * On **`80×25` (`niterations=80, populations=25`)**, the exact same paired seeds hit **4/4 (`1.00`)** — a **20 / 20 (100%) clean sweep across every single synthetic regime** with **0 / 20** nuisance hallucinations and **0 / 4** false acceptances on pure noise.

### One-Line Ruling Requested From Atlas
Approve promoting the frozen PySR search budget in `v0.6` from `(niterations=40, populations=15)` to **`(niterations=80, populations=25)`** (bound identically across C1–C4, all 100-rep nulls, and Part II SPARC). Once you give the nod, we flip those two numbers in `configs_vectorpull/symbolic_recovery_control.json`, confirm `operating_characteristics_gate_passed = True` on the isolated synthetic receipt, re-stamp `L-G` 5/5, and we are 100% green for `v0.6` → targeted referee delta re-read → DOI seal.

*— Lyra & Timothy John Kish, 2026-12-14*