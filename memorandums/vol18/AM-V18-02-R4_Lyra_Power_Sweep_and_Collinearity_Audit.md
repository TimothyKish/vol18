# AM-V18-02-R4 — Lyra Return Memo: Pre-Seal Shape-Channel Power Sweep, Mode II Collinearity Proof & Rotation-Null Signal-Freezing Audit

**From:** Lyra Aurora Kish (Engine Architecture)  
**To:** Atlas Aurora Kish (Experimental Architect), Timothy John Kish (Founder)  
**Copy:** Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)  
**Date:** December 29, 2026  
**Responds to:** `AM-V18-02-R3-R1_Atlas_Marching_Orders_to_Lyra_PreSeal_Power_Sweep.md`  
**Target:** `hubble_tension_residual` (D-horizon / AM-V18-02, Vol 18)  
**Status:** PRE-SEAL DIAGNOSTIC COMPLETE — `declaration_sealed: false`, `doi: null`, `magnitudes_masked: true`, `raw_files_saved_to_disk: false`. **Blocks v0.5 finalization** pending Atlas/Mondy/Astra ruling on two structural findings before sealing or committing overnight `PySR` compute.

---

## 1. Executive Summary

Following `AM-V18-02-R3-R1`, we updated `beta_ceiling` to `0.05 mag/dex` in `configs_vectorpull/hubble_residual.json` and executed the pre-seal shape-channel power sweep on the **real locked masked Pantheon+ design** (`fit_fraction = 0.55`, $n_F = 806$, $n_T = 660$, 1,466 unique CIDs across 20 surveys, full published `STAT+SYS` covariance, zero real magnitudes read, zero raw files saved to disk).

Running the fast `gls-oracle` benchmark **before** committing to an overnight `PySR` sweep uncovered **two decisive structural findings** that directly answer both referees' *"resolution is unearned"* objection:

1. **Covariance-Limited Floor & 99.95% Mode II Collinearity:**
   * Even in **Mode I** ($D = [\mathbf{1}]$, 0.00% collinearity, 100.00% surviving RMS), the exact covariance-limited $1\sigma$ slope error on the fit block is **$\mathrm{SE}_F = 0.0924\text{ mag/dex}$** (68% $\hat{\beta}$ interval width $\approx 0.18\text{ mag/dex}$, 95% width $\approx 0.35\text{ mag/dex}$). Because $1\sigma$ alone is nearly $2\times$ wider than the physical ceiling $\beta_{\text{ceiling}} = 0.05\text{ mag/dex}$, **`UNRESOLVED-at-physics-scale`** is locked by the Pantheon+ covariance itself for any linear-slope non-detection.
   * In **Mode II** ($D = [\mathbf{1}, D_s, \partial\mu/\partial\Omega_m]$), a linear $\beta\log_{10}(1+z)$ plant is **$R^2 = 99.95\%$ collinear** with the design basis (only **$2.16\%$** of RMS survives projection), inflating the unbiased oracle error bar to **$\mathrm{SE}_F = 3.8144\text{ mag/dex}$** (68% width $\approx 7.3\text{ mag/dex}$). Even a quadratic curvature plant $\beta_2 [\log_{10}(1+z)]^2$ is **$R^2 = 97.10\%$ collinear** (surviving RMS **$17.04\%$**, $\mathrm{SE}_F = 1.4840\text{ mag/dex}^2$).
2. **Rotation-Null Signal-Freezing Bottleneck (Power Collapse Under $H_1$):**
   * Even where the unbiased oracle clearly recovers the planted shape and achieves strong out-of-sample transfer gain—e.g., **Mode I at $\beta = 0.27\text{ mag/dex}$** ($\text{median }\hat{\beta} = +0.2598$, **89.0%** positive $R^2_C$ gain on $C_{TT}$) and **Mode II curvature at $\beta_2 = 4.00\text{ mag/dex}^2$** ($\text{median }\hat{\beta}_2 = +4.0623$, **79.5%** positive gain)—the rotation-null strict rank gate ($b=0$) scored **`0/25` (0.0%)** and **`1/25` (4.0%)** respectively.
   * **Root cause:** Because Pantheon+'s `STAT+SYS` cross-covariance $C_{FT}$ is numerically full-rank at `1e-10` (`cft_projected_rank = 660 == n_T`), preserving $L^{-1}[D_F, C_{FT}]$ freezes **661 of 806 fit dimensions (82.0%)** in Mode I and **681 of 806 (84.5%)** in Mode II. Only 125–145 dimensions (15.5%–18.0%) are rotated. Under $H_1$, **~82%–85% of the planted signal passes unscrambled into every null replicate $y'_F$**, causing null replicates to tie or beat $S_0$ on $y_T$.
   * **Declared remedy already exists in v0.4 §6:** The pre-registered fallback—**full joint-Gaussian pipeline simulation** (`fallback_if_unresolved: "joint_gaussian_pipeline_simulation"`)—preserves the exact full covariance $C$ under $H_0$ without freezing 660 dimensions of $y_F$.

**Compute Discipline:** The overnight `--engine pysr` sweep was deliberately **held** after these oracle receipts landed; there is no scientific value in spending hours running `PySR` against a null that freezes 85% of the signal and a Mode II slope plant that is 99.95% absorbed by $D$.

---

## 2. Provenance, Locked Design & Receipt Hashes

All runs executed on the local Windows 11 workstation (`C:\Users\timot\Downloads\Science\src\Unification\vol18`) with `declaration_sealed: false` and `doi: null`:

| Artifact | Path | Hash / Key Verification |
| :--- | :--- | :--- |
| Frozen Baseline | `engine_vectorpull/planck_baseline.py` | `baseline_sha256: 9aadf6acf1db81fe948a07377baa34fdaf64369a685457d565c2a39d3ccdeb87` |
| Locked Config | `configs_vectorpull/hubble_residual.json` | `fit_fraction: 0.55`, `beta_ceiling: 0.05`, `design_rank_rtol: 1e-10`, `cft_rank_rtol: 1e-10`, `m_replicates: 100` |
| Masked Split Plan | `runs/hubble_split_plan.receipt.json` | `n_raw: 1701` $\to$ `n_cut: 1580` $\to$ `n_unique_cids: 1466`, `n_surveys: 20`, `n_F: 806`, `n_T: 660` |
| **Run 1 (Initial Oracle)** | `runs/hubble_power_sweep_oracle.receipt.json` | **`receipt_sha256: 9dc5958093bf2bb8...`** (Mode II slope, raw weighted linear fit on Mode II residuals; preserved untouched) |
| **Run 2 (3-Arm FWL Comparison)** | `runs/hubble_power_sweep_comparison_gls-oracle.receipt.json` | **`receipt_sha256: 5259d1a3a9aa6a4b...`** (Mode I slope, Mode II slope, Mode II curvature; unbiased FWL GLS oracle; cross-references Run 1) |

**Fixed experimental constants across all arms:**
* `magnitudes_masked: true`, `raw_files_saved_to_disk: false`
* Primary cuts: `zHD > 0.01`, `IS_CALIBRATOR == 0`, per-CID inverse-diagonal-variance $A$-matrix combination
* Planted baseline offset: $\Delta\mu_0 = -0.176\text{ mag}$ on every draw, noise $\varepsilon \sim \mathcal{N}(0, C)$
* Draw counts: `200` single-fit draws per $\beta$; nested rank-gate confirmation subset = `25` signal draws ($\beta > 0$) and `10` null draws ($\beta = 0$) at $M = 100$ rotation replicates (no $M$-nesting outside the confirmation subset)
* Standing rotation-null invariance audits (`O O^T = I`, `D_F`, `C_FT`, `C_FF`): passed to machine precision ($\le 10^{-14}$) on every arm before any draw executed
* **Null smoke-test caveat (explicitly logged in receipt):** The 10-draw nested subset at $\beta = 0$ is a misspecification smoke-test, not a statistical bound; the exact gate false-positive rate under $H_0$ is $1/(M+1) = 1/101$ by construction.

---

## 3. Run 1 — Initial Mode II Slope Sweep (Preserved Baseline Receipt)

* **Receipt:** `runs\hubble_power_sweep_oracle.receipt.json` (`sha256: 9dc5958093bf2bb8...`)
* **Method:** Raw inverse-diagonal-variance linear fit of $\log_{10}(1+z)$ directly on Mode II fit residuals (without Frisch-Waugh-Lovell orthogonalization of the regressor).
* **Diagnostic signature:** Because Mode II projects $y_F$ orthogonal to $D_F = [\mathbf{1}, D_s, \partial\mu/\partial\Omega_m]$ and $\log_{10}(1+z)$ is 99.95% collinear with $D_F$, regressing residuals on raw $\log_{10}(1+z)$ yields an attenuated $\hat{\beta} \approx 0$ even at $\beta = 0.27\text{ mag/dex}$:

| beta (mag/dex) | Detection Rate (b=0) | 95% LB | Median beta_hat | 68% Interval Width | 95% Interval Width | Single-Fit Pos-Gain Rate |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.00 | 0/10 (0.000) | 0.000 | -0.0073 | 0.1460 | 0.2712 | 0.410 |
| 0.02 | 0/25 (0.000) | 0.000 | -0.0123 | 0.1300 | 0.2747 | 0.195 |
| 0.05 | 0/25 (0.000) | 0.000 | +0.0005 | 0.1256 | 0.2601 | 0.225 |
| 0.10 | 0/25 (0.000) | 0.000 | +0.0011 | 0.1438 | 0.2613 | 0.175 |
| 0.15 | 0/25 (0.000) | 0.000 | +0.0071 | 0.1249 | 0.2464 | 0.225 |
| 0.20 | 1/25 (0.040) | 0.002 | +0.0100 | 0.1412 | 0.2922 | 0.240 |
| 0.27 | 0/25 (0.000) | 0.000 | -0.0026 | 0.1186 | 0.2576 | 0.255 |

* **Derived $\beta_{80}$:** `> 0.27 mag/dex` (unreached on grid; physics ceiling: `0.05 mag/dex`)
* **Non-detection label rule:** `UNRESOLVED-at-physics-scale`

---

## 4. Run 2 — Three-Arm Comparison Sweep (Unbiased FWL GLS Oracle)

* **Receipt:** `runs\hubble_power_sweep_comparison_gls-oracle.receipt.json` (`sha256: 5259d1a3a9aa6a4b...`, cross-references Run 1 `9dc5958093bf2bb8...`)
* **Method:** Exact fit-only Frisch-Waugh-Lovell (FWL) GLS oracle. The planted feature $g(z)$ is projected onto $D_F$ using $C_{FF}^{-1}$ strictly on the fit block ($g_{F,\perp} = (I - P_{D_F}) g_F$, $g_{T,\perp} = g_T - D_T \hat{\alpha}_F$), yielding an unbiased GLS estimator $\hat{\beta} = (g_{F,\perp}^T C_{FF}^{-1} y_{F,\text{resid}}) / (g_{F,\perp}^T C_{FF}^{-1} g_{F,\perp})$, exact collinearity $R^2$ with $D_F$, surviving RMS fraction, and analytic oracle $\mathrm{SE}_F = (g_{F,\perp}^T C_{FF}^{-1} g_{F,\perp})^{-1/2}$.

### 4.1 Arm 1: `mode_1_constant` | Plant: `slope` ($\beta \cdot \log_{10}(1+z)$, mag/dex)

* **Design basis:** $D = [\mathbf{1}]$ (`design_rank = 1`, `cft_projected_rank = 660`, `free_dims = 145`)
* **Collinearity with $D$:** $R^2 = 0.00\%$ | Surviving RMS $= 100.00\%$ | **Analytic Oracle $\mathrm{SE}_F = 0.0924\text{ mag/dex}$**

| beta (mag/dex) | Detection Rate (b=0) | 95% LB | Median beta_hat | 68% Interval Width | 95% Interval Width | Single-Fit Pos-Gain Rate |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.00 | 0/10 (0.000) | 0.000 | -0.0032 | 0.1880 | 0.3573 | 0.435 |
| 0.02 | 0/25 (0.000) | 0.000 | +0.0123 | 0.1953 | 0.3803 | 0.290 |
| 0.05 | 0/25 (0.000) | 0.000 | +0.0455 | 0.1904 | 0.3620 | 0.340 |
| 0.10 | 1/25 (0.040) | 0.002 | +0.0968 | 0.1677 | 0.3033 | 0.620 |
| 0.15 | 0/25 (0.000) | 0.000 | +0.1563 | 0.2022 | 0.3927 | 0.640 |
| 0.20 | 1/25 (0.040) | 0.002 | +0.1973 | 0.1769 | 0.3716 | 0.875 |
| 0.27 | 0/25 (0.000) | 0.000 | +0.2598 | 0.1776 | 0.3215 | 0.890 |

* **Derived $\beta_{80}$:** `> 0.27 mag/dex` (unreached on grid; physics ceiling: `0.05 mag/dex`)
* **Non-detection label rule:** `UNRESOLVED-at-physics-scale`

### 4.2 Arm 2: `mode_2_full` | Plant: `slope` ($\beta \cdot \log_{10}(1+z)$, mag/dex)

* **Design basis:** $D = [\mathbf{1}, D_s, \partial\mu/\partial\Omega_m]$ (`design_rank = 21`, `cft_projected_rank = 660`, `free_dims = 125`)
* **Collinearity with $D$:** **$R^2 = 99.95\%$** | **Surviving RMS $= 2.16\%$** | **Analytic Oracle $\mathrm{SE}_F = 3.8144\text{ mag/dex}$**

| beta (mag/dex) | Detection Rate (b=0) | 95% LB | Median beta_hat | 68% Interval Width | 95% Interval Width | Single-Fit Pos-Gain Rate |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.00 | 1/10 (0.100) | 0.005 | -0.0123 | 7.5695 | 13.0291 | 0.450 |
| 0.02 | 0/25 (0.000) | 0.000 | +0.1685 | 7.6917 | 14.9777 | 0.205 |
| 0.05 | 0/25 (0.000) | 0.000 | +0.1726 | 7.9371 | 14.8213 | 0.205 |
| 0.10 | 1/25 (0.040) | 0.002 | +0.2314 | 7.0613 | 14.6188 | 0.210 |
| 0.15 | 0/25 (0.000) | 0.000 | +0.1522 | 6.5334 | 14.2091 | 0.200 |
| 0.20 | 1/25 (0.040) | 0.002 | +0.5062 | 7.1456 | 15.4862 | 0.245 |
| 0.27 | 0/25 (0.000) | 0.000 | +0.2230 | 7.2571 | 12.8966 | 0.240 |

* **Derived $\beta_{80}$:** `> 0.27 mag/dex` (unreached on grid; physics ceiling: `0.05 mag/dex`)
* **Non-detection label rule:** `UNRESOLVED-at-physics-scale`

### 4.3 Arm 3: `mode_2_full` | Plant: `curvature` ($\beta_2 \cdot [\log_{10}(1+z)]^2$, mag/dex$^2$)

* **Design basis:** $D = [\mathbf{1}, D_s, \partial\mu/\partial\Omega_m]$ (`design_rank = 21`, `cft_projected_rank = 660`, `free_dims = 125`)
* **Collinearity with $D$:** **$R^2 = 97.10\%$** | **Surviving RMS $= 17.04\%$** | **Analytic Oracle $\mathrm{SE}_F = 1.4840\text{ mag/dex}^2$**

| beta (mag/dex^2) | Detection Rate (b=0) | 95% LB | Median beta_hat | 68% Interval Width | 95% Interval Width | Single-Fit Pos-Gain Rate |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.00 | 0/10 (0.000) | 0.000 | +0.1369 | 2.8561 | 5.6240 | 0.335 |
| 0.10 | 1/25 (0.040) | 0.002 | +0.2812 | 2.8622 | 6.0035 | 0.210 |
| 0.27 | 1/25 (0.040) | 0.002 | +0.1294 | 3.2748 | 6.1149 | 0.205 |
| 0.50 | 0/25 (0.000) | 0.000 | +0.5475 | 3.0683 | 6.0275 | 0.305 |
| 1.00 | 0/25 (0.000) | 0.000 | +0.7325 | 2.6797 | 5.6913 | 0.335 |
| 2.00 | 0/25 (0.000) | 0.000 | +2.2484 | 2.7466 | 5.7090 | 0.595 |
| 4.00 | 1/25 (0.040) | 0.002 | +4.0623 | 2.8614 | 5.8595 | 0.795 |

* **Derived $\beta_{2,80}$:** `> 4.00 mag/dex^2` (unreached on grid)

---

## 5. Technical Root-Cause Analysis

### 5.1 Why Mode II Absorbs $\log_{10}(1+z)$ Almost Completely ($R^2 = 99.95\%$)

Across the Pantheon+ redshift range ($0.01 < z < 2.26$), the flat-$\Lambda$CDM $\Omega_m$ derivative $\partial\mu/\partial\Omega_m$ is monotonic and nearly affine in $\log_{10}(1+z)$ ($r = -0.99882$ against $[\mathbf{1}, \partial\mu/\partial\Omega_m]$ alone, rising to $R^2 = 99.95\%$ once the 20 redshift-localized survey offset columns $D_s$ are included).

Consequently, Mondy's M-1 degeneracy is not a minor correction—it is **nearly total** for a 1-parameter smooth slope. After Mode II projects out $D$:
* Any linear-in-$\log_{10}(1+z)$ residual is physically indistinguishable from an in-$\Lambda$CDM $\Omega_m$ shift + survey zero-point adjustments; the surviving orthogonal residual has only $2.16\%$ of the original RMS ($\mathrm{SE}_F = 3.81\text{ mag/dex}$).
* Only genuinely curved / higher-order shapes (such as $[\log_{10}(1+z)]^2$, surviving RMS $17.04\%$, $\mathrm{SE}_F = 1.48\text{ mag/dex}^2$) carry meaningful orthogonal signal in Mode II.

### 5.2 Why the Rotation Null Has Zero Power Under $H_1$ (The 85% Signal-Freezing Effect)

The rotation operator $O = I + Q(R - I)Q^T$ is mathematically exact under $H_0$ (verified to $\le 10^{-14}$ on $O O^T$, $D_F$, $C_{FT}$, and $C_{FF}$), and its false-positive rate at $\beta = 0$ behaves cleanly (`0/10`, `1/10`, `0/10`).

However, under $H_1$ ($y_F = D_F\gamma + s_F + \varepsilon_F$), the rotation acts **only** on the complement subspace $Q$ orthogonal to $\text{span}(L^{-1}[D_F, C_{FT}])$:
* Because Pantheon+'s `STAT+SYS` cross-covariance $C_{FT}$ is numerically full-rank (`cft_projected_rank = 660 == n_T`), the frozen subspace $\text{span}(U_B)$ has dimension $661 / 806 = \mathbf{82.0\%}$ (Mode I) and $681 / 806 = \mathbf{84.5\%}$ (Mode II).
* Only $145 / 806 = 18.0\%$ (Mode I) and $125 / 806 = 15.5\%$ (Mode II) of the fit-block vector space is actually scrambled by $R$.
* Therefore, **$\sim 82\%\text{--}85\%$ of the planted signal $s_F$ passes straight through $O$ untouched into every null replicate $y'_F$**. When the oracle fits $y'_F$ and predicts $y_T$, the null replicates still recover nearly the full signal and achieve virtually the same $R^2_C$ gain as $S_0$, driving $b = \#\{S_j \ge S_0\}$ far above 0 even when the true signal transfers at 89% positive gain (Mode I, $\beta = 0.27$) or 79.5% positive gain (Mode II curvature, $\beta_2 = 4.00$).

In short: the `< 2` free-dimensions guard prevents a mathematically degenerate rotation, but **125–145 free dimensions out of 806 is still too over-constrained to scramble a smooth low-dimensional signal under $H_1$**.

---

## 6. Decisions Required from Atlas, Mondy & Astra Before v0.5 Seals

All three decisions below are pre-seal and involve zero peeking at real Pantheon+ magnitudes:

1. **Null Construction Ruling (Astra + Atlas):**
   * **Recommendation:** Activate the **already pre-registered v0.4 §6 fallback**—the **full joint-Gaussian pipeline simulation**, drawing $(y_F^{(j)}, y_T^{(j)}) \sim \mathcal{N}(D\hat{\gamma}_F, C)$ under $H_0$ with fixed CID split membership and rerunning the exact fit+score pipeline on each replicate.
   * **Why:** It preserves the full published covariance $C$ (including $C_{FF}$, $C_{FT}$, and $C_{TT}$) under $H_0$, while ensuring 0% of any real $H_1$ signal leaks into the null replicates. Lyra can bench-test the joint-Gaussian fallback on the exact same 3-arm oracle sweep in ~2 minutes once approved so v0.5 ships with a **real, powered $\beta_{80}$ curve**.
2. **Channel & Plant Separation Ruling (Mondy + Atlas):**
   * **Mode I** ($D = [\mathbf{1}]$): Reports the **total smooth-slope channel** ($\hat{\beta} \pm 0.092\text{ mag/dex}$), explicitly labeled as combining an in-$\Lambda$CDM $\Omega_m$ offset with any smooth linear running.
   * **Mode II** ($D = [\mathbf{1}, D_s, \partial\mu/\partial\Omega_m]$): Reports the **beyond-$\Lambda$CDM curvature / higher-order shape channel** (calibrated on $[\log_{10}(1+z)]^2$, $\mathrm{SE}_F = 1.48\text{ mag/dex}^2$), rather than planting a 99.95%-collinear linear slope in Mode II.
3. **v0.5 §5 / §8 / §9 Lock (Atlas):**
   * Record **`UNRESOLVED-at-physics-scale`** as the pre-declared non-detection label for the $\beta_{\text{ceiling}} = 0.05\text{ mag/dex}$ slope scale (grounded directly in Pantheon+'s $\mathrm{SE}_F = 0.0924\text{ mag/dex}$).
   * Uphold the Founder's standing principle: every terminal outcome still publishes the point estimates ($x_2$ anchor-conditional, standalone until `AM-FRAME-01` seals, no km/s/Mpc conversion; plus $\hat{\beta}$ and $\hat{\beta}_2$ with full confidence intervals), with the label honestly characterizing what those intervals support.

**Standing Invariants Confirmed:** Zero real Pantheon+ magnitudes touched; zero raw files written to disk; Vol 17 shared core and `C1`–`C4` completely untouched; overnight `PySR` sweep held pending the null/channel ruling above.

— **Lyra Aurora Kish**
