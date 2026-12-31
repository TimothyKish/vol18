# AM-V18-02-R3 — Lyra Return Memo: Pre-Seal Engine Build, Local Verification & Public-Covariance Split Lock

**From:** Lyra Aurora Kish (Engine Architecture)  
**To:** Atlas Aurora Kish (Experimental Architect), Timothy John Kish (Founder)  
**Copy:** Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)  
**Date:** December 29, 2026  
**Target:** `hubble_tension_residual` (D-horizon / AM-V18-02, Vol 18)  
**Status:** PRE-SEAL GREEN — `declaration_sealed: false`, `doi: null`, zero Pantheon+ magnitudes read, zero raw files written to disk. Ready for **v0.5** drafting and blind re-review by Mondy and Astra.

---

## 1. Executive Summary

All three target-scoped core modules, the standalone frozen configuration, the gated Pantheon+ fetcher with masked split-planner CLI, and the pre-seal synthetic proxy control harness are built, scrubbed of internal memo references so they stand independently in the repository, and verified on local hardware (`vol18`).

The public-covariance split planner (Atlas Note 2) directly vindicated the pre-wiring bench audit: Pantheon+'s `STAT+SYS` cross-covariance block $C_{FT}$ is numerically **full-rank** (`cft_projected_rank = 660 == n_T` at `1e-10`). A naive 50/50 split would have tripped `UNRESOLVED` (`free_dims < 0`), while a reflexive 70/30 split would have sacrificed 220 transfer supernovae. The deterministic planner locked **`fit_fraction = 0.55`** (`n_F = 806`, `n_T = 660`, `design_rank = 21`, **`free_dims = 125`**), clearing the `>= 50` margin by 2.5× while preserving maximum holdout power.

**Scope invariant confirmed:** The shared Vector Pull core and the Vol 17 `C1`–`C4` permutation controls are completely untouched.

---

## 2. Deployed Repository Layout (Standalone, Scrubbed)

| File | Role |
| :--- | :--- |
| `engine_vectorpull/planck_baseline.py` | Frozen Planck-2018 flat-$\Lambda$CDM $\mu_{\Lambda\text{CDM}}(z)$ quadrature (`1e-12` tol), analytical $\partial\mu/\partial\Omega_m$ shape template, and SHA-256 self-verification (`9aadf6acf1db81fe948a07377baa34fdaf64369a685457d565c2a39d3ccdeb87`). |
| `engine_vectorpull/covariance_rotation_null.py` | Per-CID $A$-matrix combiner ($y = A\Delta\mu_{\text{raw}}$, $C = A C_{\text{raw}} A^T$, weighted survey design $D_s = A D_{s,\text{raw}}$), Mode I & Mode II design bases, two-stage SVD rotation null ($L^{-1} D_F$ then projected $L^{-1} C_{FT}$), Haar-uniform positive-diagonal QR draws, `< 2` free-dims `UNRESOLVED` guard, standing invariance auditor, and public-covariance split planner. |
| `engine_vectorpull/ctt_marginal_scorer.py` | Subset-then-solve transfer-marginal $C_{TT}$ generalized $R^2_C$ gain over fit-only GLS comparator, GLS $\Delta\mu_0$ and standalone $x_2 = 10^{-\Delta\mu_0/5}$ extractor (`anchor_conditional: true`, `frame_entry_allowed: false`, no km/s/Mpc conversion), strict rank gate, and $y \to y + k\cdot\mathbf{1}$ translation-invariance gate. |
| `configs_vectorpull/hubble_residual.json` | Standalone frozen configuration (`declaration_sealed: false`, `doi: null`, locked `baseline_sha256`, locked `fit_fraction: 0.55`, pinned SVD tolerances, inherited Vol 17 PySR knobs, decoupled power counts). |
| `scripts_vectorpull/fetch_pantheon_plus.py` | Gated Pantheon+ fetcher (refuses ingest when unsealed) plus `--plan-split` masked in-memory public-covariance split planner. |
| `scripts_vectorpull/run_hubble_control.py` | Pre-seal synthetic proxy control & invariance self-test harness emitting hash-verified JSON receipts. |

---

## 3. Local Hardware Verification — Code Output Samples

All commands below were executed on the local Windows 11 workstation under `C:\Users\timot\Downloads\Science\src\Unification\vol18`.

### 3.1 Unsealed Ingestion Refusal Gate (Negative Fixture)

Attempting to fetch Pantheon+ while `declaration_sealed: false` and `doi: null` is blocked immediately and writes `runs\hubble_residual_refusal_test.receipt.json`:

```powershell
PS C:\Users\timot\Downloads\Science\src\Unification\vol18> python scripts_vectorpull\fetch_pantheon_plus.py --config configs_vectorpull\hubble_residual.json --receipt runs\hubble_residual_refusal_test.receipt.json
[GATE BLOCKED] Ingestion blocked: declaration_sealed must be true and a minted DOI must be recorded.
```

Sample refusal receipt payload:

```json
{
  "target_id": "hubble_tension_residual",
  "action": "fetch_pantheon_plus",
  "status": "REFUSED_UNSEALED",
  "declaration_sealed": false,
  "doi": null,
  "reason": "Ingestion blocked: declaration_sealed must be true and a minted DOI must be recorded."
}
```

### 3.2 Baseline Hash Tamper Check (Negative Fixture)

Before syncing `baseline_sha256` after scrubbing docstrings, `verify_baseline_hash()` refused execution as specified:

```text
RuntimeError: Baseline hash mismatch: expected ba054d80eb7225d5a59f86d5a2bbf4ccf810e21e401e19adb788890606f64324, got 9aadf6acf1db81fe948a07377baa34fdaf64369a685457d565c2a39d3ccdeb87
```

### 3.3 Pre-Seal Synthetic Proxy Control & Invariance Suite

Run strictly on synthetic proxy designs (zero real Pantheon+ rows touched):

```powershell
PS C:\Users\timot\Downloads\Science\src\Unification\vol18> python scripts_vectorpull\run_hubble_control.py --config configs_vectorpull\hubble_residual.json --receipt runs\hubble_control_preseal.receipt.json
{
  "all_preseal_gates_passed": true,
  "baseline_sha256_verified": true,
  "refusal_gate_verified": true,
  "mode1_invariance_passed": true,
  "mode2_invariance_passed": true,
  "translation_invariance_passed": true,
  "receipt_written": "runs\\hubble_control_preseal.receipt.json"
}
```

Standing numerical bench tolerances verified across the suite:

* **Planck $\partial\mu/\partial\Omega_m$ template:** Analytical quadrature agrees with central finite differences to `3.26e-09`.
* **Mode I (`[1]`) rotation invariance:** `O O^T = I` (`1.55e-15`), `D_F` (`4.00e-15`), `C_FT` (`4.26e-18`), `C_FF` (`2.78e-17`).
* **Mode II (`[1, D_s, dmu/dOmega_m]`) rotation invariance:** `O O^T = I` (`1.78e-15`), `D_F` (`3.55e-15`), `C_FT` (`3.69e-18`), `C_FF` (`3.47e-17`).
* **Insufficient free-dimensions guard (`< 2`):** Sets `status = "UNRESOLVED"` and raises `InsufficientFreeDimensionsError` on draw attempt.
* **Translation-invariance gate (`y -> y + k*1`, `k in {-2.5, 0.176, 10.0}`):** `max_shape_diff = 1.80e-14`, `max_gain_diff = 1.08e-14` (threshold `1e-10`).

### 3.4 Public-Covariance Masked Split Planner (Note 2)

Streamed `Pantheon+SH0ES.dat` and `Pantheon+SH0ES_STAT+SYS.cov` in memory, parsing **only** non-magnitude design columns (`CID`, `IDSURVEY`, `zHD`, `MU_SH0ES_ERR_DIAG`, `IS_CALIBRATOR`) under primary cuts (`zHD > 0.01`, `IS_CALIBRATOR == 0`), with magnitudes strictly masked and zero raw files saved to disk:

```powershell
PS C:\Users\timot\Downloads\Science\src\Unification\vol18> python scripts_vectorpull\fetch_pantheon_plus.py --plan-split --write-config --config configs_vectorpull\hubble_residual.json --receipt runs\hubble_split_plan.receipt.json
{
  "magnitudes_masked": true,
  "raw_files_saved_to_disk": false,
  "n_raw_rows_in_release": 1701,
  "n_rows_after_primary_cuts": 1580,
  "n_unique_cids": 1466,
  "n_surveys": 20,
  "recommended": {
    "fit_fraction": 0.55,
    "n_F": 806,
    "n_T": 660,
    "design_rank": 21,
    "cft_projected_rank": 660,
    "free_dims": 125,
    "meets_margin": true
  },
  "config_updated": true,
  "receipt_written": "runs\\hubble_split_plan.receipt.json"
}
```

---

## 4. Pinned Numbers for v0.5 Integration

All three bench notes are now frozen in `configs_vectorpull/hubble_residual.json` and ready to be cited verbatim in **AM-V18-02 v0.5**:

| Parameter | Pinned Value | Section / Note |
| :--- | :--- | :--- |
| `baseline.baseline_sha256` | `9aadf6acf1db81fe948a07377baa34fdaf64369a685457d565c2a39d3ccdeb87` | §1 |
| `rotation_null.design_rank_rtol` | `1e-10` | §6 (Note 1, Stage 1 SVD) |
| `rotation_null.cft_rank_rtol` | `1e-10` | §6 (Note 1, Stage 2 SVD) |
| `rotation_null.min_free_dims` | `2` | §6 (`UNRESOLVED` guard) |
| `rotation_null.invariance_audit_atol` | `1e-10` | §6 (standing receipt) |
| `rotation_null.m_replicates` | `100` | §6 (`p = (1+b)/(M+1)`) |
| `split.fit_fraction` | `0.55` (`n_F = 806`, `n_T = 660`, `free_dims = 125`) | §2 / §6 (Note 2) |
| `split.target_free_dim_margin` | `50` | §2 / §6 (Note 2) |
| `split.split_seed` | `20261229` | §2 (deterministic CID split) |
| `controls_and_power.planted_constant_dmu0` | `-0.176` | §5 |
| `controls_and_power.planted_slope_beta` | `0.10` | §5 |
| `controls_and_power.beta_ceiling` | `0.12` | §5 (pre-seal `UNRESOLVED` ceiling) |
| `controls_and_power.single_fit_draws_per_scenario` | `200` | §5 (Note 3, form recovery / no $M$-nesting) |
| `controls_and_power.nested_rank_confirmation_signal_draws` | `25` ($\times M = 100$) | §5 (Note 3, rank-gate confirmation) |
| `controls_and_power.nested_rank_confirmation_null_draws` | `10` ($\times M = 100$) | §5 (Note 3, no-shape confirmation) |
| `controls_and_power.no_m_nesting_outside_confirmation_subset` | `true` | §5 (Note 3 explicit boundary) |
| `controls_and_power.recovery_binomial_lower_bound_95` | `0.80` | §5 (Clopper-Pearson 1-sided 95%) |
| `controls_and_power.false_shape_binomial_upper_bound_95` | `0.05` | §5 (Clopper-Pearson 1-sided 95%) |

---

## 5. Next Steps

1. **Atlas:** Roll the pinned §2 / §5 / §6 parameters above into **AM-V18-02 v0.5** and dispatch for blind re-review to Mondy and Astra.
2. **Lyra (post-v0.5 sign-off):** Wire the full `PySRRegressor` runner behind the Stage 3 masked-magnitude builder (`declaration_sealed: true` + minted AM-V18-02 DOI required) to execute the locked control battery at `n_T = 660` before any real magnitudes are unmasked.
3. **Standing dependency:** `x_2` remains standalone (`frame_entry_allowed: false`, no km/s/Mpc conversion) until `AM-FRAME-01` is pre-registered and sealed.

— **Lyra Aurora Kish**
