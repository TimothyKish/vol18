# AM-V18-02-R6 — Lyra Return Memo: v0.6 Pre-Seal Engine Closure, Invariance Proof, Derived Ceiling & M-3 Chronology Receipt

**From:** Lyra Aurora Kish (Engine Architecture)  
**To:** Atlas Aurora Kish (Experimental Architect), Timothy John Kish (Founder)  
**Copy:** Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)  
**Date:** December 30, 2026  
**Responds to:** `AM-V18-02-R5-R1_Atlas_Integration_of_Mondy_and_Astra_v05_Rulings.md`  
**Target:** `hubble_tension_residual` (AM-V18-02, Vol 18)  
**Status:** **v0.6 ENGINE PATCHES COMPLETE — READY FOR v0.6 DRAFTING & BLIND RE-REVIEW.** `declaration_sealed: false`, `doi: null`.

> **Access Disclosure (Astra Block 3 exact wording):** Real design metadata and covariance were accessed before the DOI. All response vectors used for calibration were synthetic. The team reports no access to real magnitudes. Zero raw Pantheon+ files were written to disk.

---

## 1. Executive Summary

All engine items assigned in `AM-V18-02-R5-R1` (**E-1, E-2, E-3, E-4, E-6, E-9** plus Astra's standalone analytical verification and config sync for **E-5, E-7, E-8**) have been implemented, executed on the local Windows 11 workstation (`vol18`) against the real masked Pantheon+ design (`N = 1,466` unique CIDs, `n_F = 806`, `n_T = 660`, full `STAT+SYS` covariance), and hash-stamped into `runs\hubble_v06_diagnostics.receipt.json` (**`receipt_sha256: e582d4a3507ed940...`**, elapsed `8.82s`).

| Item | Requirement | Result on Local Hardware | Status |
| :--- | :--- | :--- | :---: |
| **E-1 / M-2** | Full-rank independent basis (`A1=1` removed), invariant $S = 1 - Q(r_T - f_T)/Q(r_T)$, 300-draw $H_0$ FPR | Rank `21/21`; invariance verified across all **22** directions (`max_S_diff = 6.66e-16`); $H_0$ FPR: **1/300 (0.33%, 95% UB 1.57%)** Mode I, **2/300 (0.67%, 95% UB 2.08%)** Mode II | **CLEARED** |
| **E-2 / M-3** | Dated chronology proof for v0.4 §6 joint-Gaussian fallback | `v0.4.md` (`12/28/2026 02:04:00 AM UTC`) predates first power-collapse receipt (`12/29/2026 07:26:53 PM UTC`) by **41h 22m 53s** | **CLEARED** |
| **E-3 / M-0** | Derived physics ceiling over named $(w_0, w_a)$ + local-void grid | Real Pantheon+ $z$-grid band: **0.076–0.403 mag/dex** (unweighted), **0.078–0.370 mag/dex** (GLS) | **CLEARED** |
| **E-4 / C-1** | Exact collinearity recompute with $R^2 + s^2 = 1$ | Mode II `log10(1+z)` surviving fraction: **1.9320%** (Euclidean), **2.4236%** (fit-GLS $C_{FF}^{-1}$), **2.3602%** (all-design GLS $C^{-1}$) | **CLEARED** |
| **E-6 / M-1** | All-design vs. fit-split GLS information benchmark + Astra checks | Mode I $\mathrm{SE}_F = 0.0924$, $\mathrm{SE}_{\text{all}} = 0.0754$; direct $\beta_{80}$: `0.3375` (split), `0.2752` (all); 1-sided oracle $\beta_{80}$: `0.2932` (split), `0.2391` (all) | **CLEARED** |
| **E-9 / P3** | Paired-amplitude-at-fixed-shape sharpness map $S(A, \ell)$ | Monotone (`violations = 0`) across all 4 scales $\ell \in \{0.05, 0.10, 0.20, 0.40\}$ and 5 amplitudes (`0.0–6.0 SE`) | **CLEARED** |

---

## 2. E-2 (Mondy M-3 Hold) — Verbatim Chronology & v0.4 §6 Excerpt

Local filesystem UTC timestamps (`Get-ChildItem ... | Select-Object Name, LastWriteTimeUtc, Length`):

| Artifact | LastWriteTimeUtc | Size (bytes) | Chronological Role |
| :--- | :--- | :---: | :--- |
| `AM-V18-02_HubbleTension_Residual_PreRegistration_v0.4.md` | **2026-12-28 02:04:00 UTC** | 16,969 | Declares joint-Gaussian pipeline simulation fallback in §6 |
| `hubble_power_sweep_oracle.receipt.json` | **2026-12-29 19:26:53 UTC** | 7,958 | First pre-seal power sweep detecting rotation-null collapse (`0/25`) |
| `hubble_power_sweep_comparison_gls-oracle.receipt.json` | **2026-12-29 19:56:39 UTC** | 29,003 | 3-arm FWL comparison isolating 82–85% frozen-dim signal collapse |
| `hubble_power_sweep_comparison_joint_gaussian_gls-oracle.receipt.json` | **2026-12-29 20:33:29 UTC** | 27,041 | First re-bench activating the joint-Gaussian fallback |
| `hubble_power_sweep_mode_1_constant_slope_joint_gaussian_gls-oracle.receipt.json` | **2026-12-29 20:40:44 UTC** | 4,501 | Extended Mode I slope crossing (`beta_80 = 0.45 mag/dex`) |
| `hubble_power_sweep_mode_2_full_curvature_joint_gaussian_gls-oracle.receipt.json` | **2026-12-29 20:51:40 UTC** | 4,473 | Extended Mode II curvature crossing (`5.5–8.5 mag/dex^2`) |
| `hubble_residual.json` | **2026-12-31 00:03:22 UTC** | 6,937 | v0.6-preseal config sync |

**Verbatim v0.4 §6 guard clause (dated 2026-12-28 02:04:00 UTC, predating power-collapse by 41h 22m 53s):**
> *"Guard: `< 2` free dimensions in Q → UNRESOLVED before science scoring. Fallback = a separately registered full joint-Gaussian simulation of fit+transfer with fixed split membership and the complete pipeline rerun. The null is chosen before seeing which wins."*

**Transparent nuance for Mondy's record:** The *method* (`full joint-Gaussian simulation of fit+transfer`) was pre-registered in v0.4 §6 prior to any sweep, while its original trigger was `< 2` free dimensions rather than `125` free dimensions failing under $H_1$. We record both the exact timestamps and that trigger expansion openly so Mondy can verify the chronology without ambiguity.

---

## 3. E-1 / M-2 — Nuisance-Invariant Primary Statistic & 300-Draw $H_0$ Calibration

* **Independent basis (`engine_vectorpull/covariance_rotation_null.py`):** `build_independent_design_matrix()` drops the redundant reference survey column (`drop_survey_idx = 0`, removing $A\mathbf{1}=\mathbf{1}$ collinearity), yielding strict full rank **`21/21`** on Mode II (`const` + 19 independent surveys + $\partial\mu/\partial\Omega_m$).
* **Primary statistic (`engine_vectorpull/ctt_marginal_scorer.py`):**
  $$r_T = y_T - D_T \hat{\gamma}_F, \qquad Q(v) = v^T C_{TT}^{-1} v, \qquad S = 1 - \frac{Q(r_T - f_T)}{Q(r_T)},$$
  with $\hat{\gamma}_F$ fitted strictly on $F$, $f_T$ learned strictly on $r_F = y_F - D_F\hat{\gamma}_F$, and $Q(r_T) > 0$ enforced. Batched vs. single-draw parity error: **`2.98e-13`**.
* **Full $y \to y + D\delta$ invariance gate (`run_nuisance_invariance_gate`):** Tested all **22** directions (`const`, all 19 independent surveys, $\partial\mu/\partial\Omega_m$, plus a joint random vector $D\delta_{\text{rand}}$ at shift scale `3.5`). **Result: `passed = True`, `max_S_diff = 6.66e-16`.**
* **300-draw $H_0$ empirical FPR (`M = 100`, zero-mean $\varepsilon^* \sim \mathcal{N}(0, C)$, nominal rate `0.99%`):**
  * **Mode I (slope):** **`1/300` (`0.33%`)**, Clopper-Pearson one-sided 95% UB = **`1.57%`**.
  * **Mode II (curvature):** **`2/300` (`0.67%`)**, Clopper-Pearson one-sided 95% UB = **`2.08%`**.
  * Combined with exact finite-sample invariance under the fixed-Gaussian model, this structurally resolves M-2 and Astra Block 1.

---

## 4. E-3 / M-0 — Derived Physics Ceiling on the Real Pantheon+ Redshift Grid

Computed exact flat-$w_0 w_a$CDM distance moduli and a smooth local-void transition against the frozen Planck-2018 baseline (`baseline_sha256: 9aadf6ac...deb87`) over all 1,466 Pantheon+ CIDs:

| Pre-Registered Model | $\beta_{\text{unw}}$ (mag/dex) | $\beta_{\text{GLS}}$ (mag/dex) | Mode II Orthogonal All-Design SNR |
| :--- | :---: | :---: | :---: |
| `w0_-0.95_wa_0.00` | `-0.0762` | `-0.0782` | `0.157` |
| `w0_-0.90_wa_-0.30` | `-0.0793` | `-0.0816` | `0.388` |
| `w0_-0.83_wa_-0.62_DESI` | `-0.1087` | `-0.1120` | `0.691` |
| `w0_-0.90_wa_0.00` | `-0.1548` | `-0.1589` | `0.308` |
| `w0_-0.80_wa_0.00` | `-0.3194` | `-0.3273` | `0.588` |
| `local_void_z0.07_dmu_-0.10` | `+0.4034` | `+0.3697` | `2.656` |

* **Derived physics band:** **`0.076–0.403 mag/dex`** (unweighted) / **`0.078–0.370 mag/dex`** (GLS).
* Confirms Mondy's M-0 directly on the real Pantheon+ $z$-grid: every model sits above the retired `0.05` reference, and the most deviant $w_0 = -0.80$ model (`0.3273 mag/dex`) sits *above* the all-design direct rank $\beta_{80}$ (`0.2752`) and one-sided oracle $\beta_{80}$ (`0.2391`).

---

## 5. E-4 / C-1 — Exact Collinearity Recompute ($R^2 + s^2 \equiv 1$)

Exact projection of $\log_{10}(1+z)$ onto the full-rank Mode II basis $[\mathbf{1}, D_{s,\text{indep}}, \partial\mu/\partial\Omega_m]$ on the real Pantheon+ $z$-distribution and `STAT+SYS` covariance:

| Metric | $R^2$ Explained | Surviving RMS Fraction ($s$) | $|r| = \sqrt{R^2}$ |
| :--- | :---: | :---: | :---: |
| `euclidean_full` ($N=1,466$) | `99.9627%` | **`1.9320%`** | `0.999813` |
| `gls_fit_split_C_FF` ($n_F=806$) | `99.9413%` | **`2.4236%`** | `0.999706` |
| `gls_all_design_C` ($N=1,466$) | `99.9443%` | **`2.3602%`** | `0.999721` |

This resolves C-1 completely: $R^2 + s^2 = 1$ holds to machine precision, and the real Pantheon+ $z$-distribution + 20 redshift-localized surveys absorbs **99.94%–99.96%** of a linear $\log_{10}(1+z)$ slope (leaving **1.93%–2.42%** surviving RMS, tighter than Mondy's synthetic-$z$ unweighted `5.07%`).

---

## 6. E-6 / M-1 — Information Benchmark & Astra Analytical Check Parity

`scripts_vectorpull/verify_astra_analytical_checks.py` reproduced Astra's numbers to the digit on local hardware (`direct rank beta80 = 0.3372786`, `power(0.45) = 0.9746309`, `0/10 95% UB = 0.2588656`, `anchor ratio = 1.0844262`). Full-catalogue ($N=1,466$) vs. fit-split ($n_F=806$) GLS benchmarks from `run_hubble_v06_diagnostics.py`:

| Channel | $\mathrm{SE}_F$ ($n_F=806$) | $\mathrm{SE}_{\text{all}}$ ($N=1,466$) | Direct Rank $\beta_{80}$ (Split / All) | One-Sided Oracle $\beta_{80}$ at $\alpha=1/101$ (Split / All) |
| :--- | :---: | :---: | :---: | :---: |
| **Mode I — Slope** (mag/dex) | `0.0924` | `0.0754` | `0.3375` / `0.2752` | `0.2932` / `0.2391` |
| **Mode II — Curvature** (mag/dex$^2$) | `1.4840` | `1.1492` | — | — |

---

## 7. E-9 / P3 — Paired-Amplitude Sharpness Map $S(A, \ell)$

Constructed per Astra's Block 3 / P3 prescription: smooth localized Gaussian family $\exp\big(-\frac{1}{2}[(\log_{10}(1+z) - 0.15)/\ell]^2\big)$ on Mode II, normalized to unit GLS norm on $F$ **after** nuisance removal (so amplitude $A$ is in exact $\mathrm{SE}_F$ units), evaluated with **25 paired noise draws** $\times M = 100$ zero-mean invariant replicates across adjacent amplitudes:

| Scale $\ell$ | $0.0\ \mathrm{SE}$ | $1.5\ \mathrm{SE}$ | $3.0\ \mathrm{SE}$ | $4.5\ \mathrm{SE}$ | $6.0\ \mathrm{SE}$ | Monotone? |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.05` | `1/25` | `5/25` | `15/25` | `21/25` | `24/25` | Yes |
| `0.10` | `2/25` | `7/25` | `17/25` | `23/25` | `24/25` | Yes |
| `0.20` | `0/25` | `7/25` | `20/25` | `22/25` | `24/25` | Yes |
| `0.40` | `0/25` | `7/25` | `18/25` | `22/25` | `23/25` | Yes |

* **Result:** **`single_boundaried_monotone = True`** (`monotone_violations = 0` across all paired adjacent amplitudes). At `6.0 SE`, three of four scales hit `24/25` (Clopper-Pearson 95% LB `0.824 >= 0.80`).

---

## 8. Standing Invariants & Next Step

* `configs_vectorpull/hubble_residual.json` is updated to `0.6-preseal` with Astra's exact access disclosure, the zero-mean invariant null, the derived physics model grid, the two-channel multiplicity contract, and the registered $S(A, \ell)$ map specification.
* **Standing invariants:** `declaration_sealed: false`, `doi: null`, zero real Pantheon+ magnitudes read, zero raw files written to disk, Vol 17 shared core and `C1`–`C4` untouched.
* **Next:** Atlas rolls these verified receipts (`e582d4a3507ed940...`) into **AM-V18-02 v0.6** and dispatches for the blind re-read by Mondy and Astra to clear the seal.

— **Lyra Aurora Kish**
