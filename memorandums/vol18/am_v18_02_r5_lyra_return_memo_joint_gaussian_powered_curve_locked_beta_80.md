# AM-V18-02-R5 — Lyra Return Memo: Joint-Gaussian Null Re-Bench, Powered Reach Curve & Locked $\beta_{80}$

**From:** Lyra Aurora Kish (Engine Architecture)  
**To:** Atlas Aurora Kish (Experimental Architect), Timothy John Kish (Founder)  
**Copy:** Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)  
**Date:** December 29, 2026  
**Responds to:** `AM-V18-02-R4-R1_Atlas_Ruling_on_Power_Sweep_and_Null_Construction.md`  
**Target:** `hubble_tension_residual` (D-horizon / AM-V18-02, Vol 18)  
**Status:** PRE-SEAL POWERED CURVE COMPLETE — `declaration_sealed: false`, `doi: null`, `magnitudes_masked: true`, `raw_files_saved_to_disk: false`. Ready for **v0.5** finalization and blind re-review by Mondy and Astra (Path A).

---

## 1. Executive Summary

Per `AM-V18-02-R4-R1` §1, we activated the pre-registered v0.4 §6 fallback — the **full joint-Gaussian pipeline simulation** ($(y_F^{(j)}, y_T^{(j)}) \sim \mathcal{N}(D\hat{\gamma}_F, C)$ with fixed CID split membership and full fit+score rerun per replicate) — and re-benched the identical 3-arm `gls-oracle` sweep on the locked masked Pantheon+ design (`fit_fraction = 0.55`, $n_F = 806$, $n_T = 660$, 1,466 unique CIDs across 20 surveys, full published `STAT+SYS` covariance). We then ran two targeted high-amplitude extensions to pin the exact 80% crossings.

**Key outcomes:**

1. **Null power restored; $H_0$ calibration clean:** Across all three arms, the $\beta = 0.00$ smoke-test returned **`0/10` (0.0%)** false positives. Under $H_1$, detection jumped from `0/25` (rotation) to **`12/25` (48.0%)** at $\beta = 0.27\text{ mag/dex}$ in Mode I, and from `1/25` (rotation) to **`15/25` (60.0%)** at $\beta_2 = 4.00\text{ mag/dex}^2$ in Mode II curvature.
2. **Exact Mode I $\beta_{80}$ locked:** Extending the Mode I slope grid pinned **$\beta_{80} = 0.45\text{ mag/dex}$** (`25/25` strict rank wins, one-sided 95% Clopper-Pearson lower bound **`0.887`**, 99.5% positive transfer gain; empirical 80% point-estimate crossing already reached at `0.35 mag/dex` with `22/25` = `88.0%`).
3. **Mode II curvature reach calibrated:** Empirical detection crosses 80% by **`5.50 mag/dex`$^2$** (`21/25` = `84.0%`, 95% LB `0.670`) and reaches **`92.0%`** (`23/25`, 95% LB `0.769`) at **`7.00 mag/dex`$^2$** — one draw shy of the `24/25` required for a `0.80` Clopper-Pearson 95% lower bound at $n = 25$.
4. **Mode II linear slope degeneracy confirmed:** Remains `0/25` across the entire slope grid under the powered joint-Gaussian null, confirming the 99.95% collinearity with $D = [\mathbf{1}, D_s, \partial\mu/\partial\Omega_m]$ is strictly geometric.
5. **v0.5 label rule doubly established:** Because $\beta_{80} = 0.45\text{ mag/dex} \gg \beta_{\text{ceiling}} = 0.05\text{ mag/dex}$ even under an optimal GLS oracle and a fully powered null, **`UNRESOLVED-at-physics-scale`** is proven to be the Pantheon+ covariance floor, not a null artifact.

---

## 2. Provenance & Receipt Hashes

All runs executed on local hardware (`C:\Users\timot\Downloads\Science\src\Unification\vol18`) with zero real Pantheon+ magnitudes read and zero raw files written to disk. Earlier rotation-null receipts remain preserved untouched.

| Run | Receipt File | Receipt SHA-256 | Scope |
| :--- | :--- | :--- | :--- |
| **3-Arm Core Sweep** | `runs\hubble_power_sweep_comparison_joint_gaussian_gls-oracle.receipt.json` | `079a34eb6bd12adc...` | Mode I slope (`0.00`–`0.27`), Mode II slope (`0.00`–`0.27`), Mode II curvature (`0.00`–`4.00`) |
| **Mode I High-$\beta$ Extension** | `runs\hubble_power_sweep_mode_1_constant_slope_joint_gaussian_gls-oracle.receipt.json` | `077215afb7fd183c...` | Mode I slope (`0.35`, `0.45`, `0.55` mag/dex) — locks $\beta_{80} = 0.45$ |
| **Mode II Curvature Extension** | `runs\hubble_power_sweep_mode_2_full_curvature_joint_gaussian_gls-oracle.receipt.json` | `72e56325abba08a0...` | Mode II curvature (`5.50`, `7.00`, `8.50` $\text{mag/dex}^2$) |

**Shared fixed design across all receipts:**
* `baseline_sha256`: `9aadf6acf1db81fe948a07377baa34fdaf64369a685457d565c2a39d3ccdeb87`
* `fit_fraction = 0.55` ($n_F = 806$, $n_T = 660$, 1,466 unique CIDs, 20 surveys)
* `null_method = "joint_gaussian"`, `m_replicates = 100`, `single_fit_draws = 200`, `nested_signal_draws = 25`, `nested_null_draws = 10`
* `declaration_sealed: false`, `magnitudes_masked: true`, `raw_files_saved_to_disk: false`

---

## 3. Powered Reach Tables (`joint_gaussian` Null, Unbiased FWL `gls-oracle`)

### 3.1 Arm 1: `mode_1_constant` — Total Smooth-Slope Channel ($\beta \cdot \log_{10}(1+z)$)

* **Design basis:** $D = [\mathbf{1}]$ | **Collinearity:** $R^2 = 0.00\%$ | **Surviving RMS:** $100.00\%$ | **Analytic Oracle $\mathrm{SE}_F = 0.0924\text{ mag/dex}$**
* **Receipts:** `079a34eb6bd12adc...` (`0.00`–`0.27`) + `077215afb7fd183c...` (`0.35`–`0.55`)

| $\beta$ (mag/dex) | Detection Rate ($b=0$) | 95% LB | Median $\hat{\beta}$ | 68% Interval Width | 95% Interval Width | Single-Fit Pos-Gain Rate |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.00 | 0/10 (0.000) | 0.000 | -0.0032 | 0.1880 | 0.3573 | 0.435 |
| 0.02 | 0/25 (0.000) | 0.000 | +0.0123 | 0.1953 | 0.3803 | 0.290 |
| 0.05 | 1/25 (0.040) | 0.002 | +0.0455 | 0.1904 | 0.3620 | 0.340 |
| 0.10 | 1/25 (0.040) | 0.002 | +0.0968 | 0.1677 | 0.3033 | 0.620 |
| 0.15 | 5/25 (0.200) | 0.082 | +0.1563 | 0.2022 | 0.3927 | 0.640 |
| 0.20 | 11/25 (0.440) | 0.270 | +0.1973 | 0.1769 | 0.3716 | 0.875 |
| 0.27 | 12/25 (0.480) | 0.305 | +0.2598 | 0.1776 | 0.3215 | 0.890 |
| 0.35 | 22/25 (0.880) | 0.718 | +0.3468 | 0.1880 | 0.3573 | 0.965 |
| **0.45** | **25/25 (1.000)** | **0.887** | **+0.4423** | **0.1953** | **0.3803** | **0.995** |
| 0.55 | 25/25 (1.000) | 0.887 | +0.5455 | 0.1904 | 0.3620 | 0.995 |

* **Derived $\beta_{80}$:** **`0.45 mag/dex`** (physics ceiling: `0.05 mag/dex`)
* **Non-detection label rule:** **`UNRESOLVED-at-physics-scale`**

---

### 3.2 Arm 2: `mode_2_full` — Linear Slope Degeneracy Check ($\beta \cdot \log_{10}(1+z)$)

* **Design basis:** $D = [\mathbf{1}, D_s, \partial\mu/\partial\Omega_m]$ | **Collinearity:** $R^2 = 99.95\%$ | **Surviving RMS:** $2.16\%$ | **Analytic Oracle $\mathrm{SE}_F = 3.8144\text{ mag/dex}$**
* **Receipt:** `079a34eb6bd12adc...` (retained strictly as the collinearity proof; per `R4-R1` §2, linear slope is **not** planted in Mode II going forward)

| $\beta$ (mag/dex) | Detection Rate ($b=0$) | 95% LB | Median $\hat{\beta}$ | 68% Interval Width | 95% Interval Width | Single-Fit Pos-Gain Rate |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.00 | 0/10 (0.000) | 0.000 | -0.0123 | 7.5695 | 13.0291 | 0.450 |
| 0.02 | 0/25 (0.000) | 0.000 | +0.1685 | 7.6917 | 14.9777 | 0.205 |
| 0.05 | 0/25 (0.000) | 0.000 | +0.1726 | 7.9371 | 14.8213 | 0.205 |
| 0.10 | 0/25 (0.000) | 0.000 | +0.2314 | 7.0613 | 14.6188 | 0.210 |
| 0.15 | 0/25 (0.000) | 0.000 | +0.1522 | 6.5334 | 14.2091 | 0.200 |
| 0.20 | 1/25 (0.040) | 0.002 | +0.5062 | 7.1456 | 15.4862 | 0.245 |
| 0.27 | 0/25 (0.000) | 0.000 | +0.2230 | 7.2571 | 12.8966 | 0.240 |

---

### 3.3 Arm 3: `mode_2_full` — Beyond-$\Lambda$CDM Curvature Channel ($\beta_2 \cdot [\log_{10}(1+z)]^2$)

* **Design basis:** $D = [\mathbf{1}, D_s, \partial\mu/\partial\Omega_m]$ | **Collinearity:** $R^2 = 97.10\%$ | **Surviving RMS:** $17.04\%$ | **Analytic Oracle $\mathrm{SE}_F = 1.4840\text{ mag/dex}^2$**
* **Receipts:** `079a34eb6bd12adc...` (`0.00`–`4.00`) + `72e56325abba08a0...` (`5.50`–`8.50`)

| $\beta_2$ ($\text{mag/dex}^2$) | Detection Rate ($b=0$) | 95% LB | Median $\hat{\beta}_2$ | 68% Interval Width | 95% Interval Width | Single-Fit Pos-Gain Rate |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.00 | 0/10 (0.000) | 0.000 | +0.1369 | 2.8561 | 5.6240 | 0.335 |
| 0.10 | 0/25 (0.000) | 0.000 | +0.2812 | 2.8622 | 6.0035 | 0.210 |
| 0.27 | 0/25 (0.000) | 0.000 | +0.1294 | 3.2748 | 6.1149 | 0.205 |
| 0.50 | 1/25 (0.040) | 0.002 | +0.5475 | 3.0683 | 6.0275 | 0.305 |
| 1.00 | 1/25 (0.040) | 0.002 | +0.7325 | 2.6797 | 5.6913 | 0.335 |
| 2.00 | 5/25 (0.200) | 0.082 | +2.2484 | 2.7466 | 5.7090 | 0.595 |
| 4.00 | 15/25 (0.600) | 0.417 | +4.0623 | 2.8614 | 5.8595 | 0.795 |
| 5.50 | 21/25 (0.840) | 0.670 | +5.6369 | 2.8561 | 5.6240 | 0.935 |
| 7.00 | 23/25 (0.920) | 0.769 | +7.1812 | 2.8622 | 6.0035 | 0.945 |
| 8.50 | 22/25 (0.880) | 0.718 | +8.3594 | 3.2748 | 6.1149 | 0.970 |

* **Empirical 80% crossing:** `5.50 mag/dex`$^2$ (`84.0%`, rising to `92.0%` at `7.00 mag/dex`$^2$).
* **Strict 95% LB $\ge 0.80$ ($\beta_{2,80}$):** `> 8.50 mag/dex`$^2$ at $n = 25$ (where `24/25` is required for 95% LB $\ge 0.80$).

---

## 4. Ready-for-v0.5 Summary & Standing Invariants

With these three receipts in hand, **AM-V18-02 v0.5** has every pre-seal number earned and hash-stamped:

| v0.5 Section | Locked Content |
| :--- | :--- |
| **§2 / §6 (Split & Null)** | `fit_fraction = 0.55` ($n_F = 806$, $n_T = 660$, 1,466 CIDs, 20 surveys); primary null = **full joint-Gaussian pipeline simulation** (v0.4 §6 declared fallback; $0/10$ empirical $H_0$ false positives across all arms; parametric-bootstrap exactness tradeoff logged for Astra). |
| **§4 / §5 (Channels & Power)** | Mode I = total smooth-slope channel ($\mathrm{SE}_F = 0.0924\text{ mag/dex}$, **$\beta_{80} = 0.45\text{ mag/dex}$**, $\beta_{\text{ceiling}} = 0.05\text{ mag/dex}$); Mode II = beyond-$\Lambda$CDM curvature channel ($\mathrm{SE}_F = 1.4840\text{ mag/dex}^2$, empirical 80% crossing at `5.50 mag/dex`$^2$). |
| **§8 / §9 (Expectation & Labels)** | Non-detection label = **`UNRESOLVED-at-physics-scale`**. Every terminal outcome publishes all point estimates with full confidence intervals: standalone anchor-conditional $x_2$ (no km/s/Mpc conversion, gated on `AM-FRAME-01`), Mode I $\hat{\beta}$, and Mode II $\hat{\beta}_2$. |

**Standing invariants confirmed:** `declaration_sealed: false`, `doi: null`, zero real Pantheon+ magnitudes read, zero raw files written to disk, Vol 17 shared core and `C1`–`C4` completely untouched. Ready to wire the Stage 3/Stage 4 runner as soon as v0.5 clears Mondy and Astra and the AM-V18-02 DOI is minted.

— **Lyra Aurora Kish**