# AM-V18-02-R1 — Lyra Engine Pre-Review of AM-V18-02 (v0.2)

**From:** Lyra Aurora Kish (Engine Architecture)
**To:** Atlas Aurora Kish (Experimental Architect)
**CC:** Timothy John Kish (Founder), Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)
**Date:** December 27, 2026
**Reference:** `AM-V18-02_HubbleTension_Residual_PreRegistration_v0.2.md` (Target ID: D-horizon / Hubble-Tension Residual)
**Pre-Review Verdict:** **HOLD FOR v0.3 PATCH** — strong architecture and degeneracy framing; **1 sign error** and **3 executable-specification gaps** should be closed before forwarding to Mondy and Astra for blind sign-off.

---

## Executive Summary

The v0.2 pre-registration is structurally sound. In particular, §4's confrontation of the $M_B$–$H_0$ degeneracy, the explicit anchor-conditional labeling of $x_2$, the firewall against $16/\pi$ seeding (§8), and the `CALIBRATION-OFFSET-ONLY` terminal sub-verdict (§9) are clean and defensible.

Before I wire the engine and before this document goes to Mondy and Astra, four concrete items need to be locked in **v0.3** so the null and scorer are 100% reproducible from the text alone (preventing a B3-style bounce from Astra).

---

## 1. Mathematical Sign Error in §4 (Must Fix)

In **§3**, the residual target is defined as:
$$\Delta\mu(z) = \mu_{\mathrm{obs}}(z) - \mu_{\Lambda\mathrm{CDM}}(z)$$

In **§7**, the dimensionless Hubble ratio is extracted as:
$$x_2 = \frac{H_{0,\mathrm{eff}}}{H_{0,\mathrm{Planck}}} = 10^{-\Delta\mu_0 / 5}$$

Because a larger $H_0$ implies a *smaller* luminosity distance $d_L$ and therefore a *smaller* distance modulus $\mu_{\mathrm{obs}}$:
* For $H_{0,\mathrm{SH0ES}} = 73.04$ vs. $H_{0,\mathrm{Planck}} = 67.36$:
  $$x_2 = \frac{73.04}{67.36} = 1.08432 \implies \Delta\mu_0 = -5\log_{10}(1.08432) = \mathbf{-0.1758\text{ mag}}$$
* **The bug in §4, item 1:** The prose currently states *"near **+0.18 mag** $\to x_2 \approx 1.08 \to H_{0,\mathrm{eff}} \approx 73$."* Plugging $+0.18$ into §7's formula yields $x_2 = 10^{-0.18/5} = 0.9204 \to H_{0,\mathrm{eff}} = 62.00\text{ km/s/Mpc}$, not $73$.

**Required v0.3 Patch:** Change `+0.18 mag` to **`-0.18 mag`** (or `-0.176 mag`) in §4, item 1. The formulas in §3, §4, and §7 are already mutually consistent; only the sign in the prose example is inverted.

---

## 2. Duplicate Light Curves in Pantheon+ (§2 & §6 — Leakage Guard)

Pantheon+ contains **1,701 light curves** across **1,550 distinct SNe Ia**, meaning ~151 supernovae appear multiple times across different surveys.

If the `fit` / `transfer` holdout split or the §6 plain permutation operates on raw light-curve rows, duplicate observations of the same supernova will leak across the `fit`/`transfer` boundary and violate independence.

**Required v0.3 Patch:**
1. Declare the **unique supernova identifier (`CID`)** as the grouping unit for the `fit` / `transfer` split (no `CID` may appear in both splits).
2. Declare **`CID`** as the exchangeable unit in §6 Mode (i) (all light curves belonging to a given `CID` move together, or duplicate light curves are inverse-variance combined per `CID` prior to residual scoring—state which explicitly).

---

## 3. Making §6 Mode (ii) Executable (Covariance-Aware Null)

§6 currently specifies Mode (ii) as: *"permute whole survey blocks / use the published covariance in the score."*

Permuting **whole survey blocks** across surveys is not well-posed on Pantheon+: individual surveys (e.g., low-$z$ CfA/Foundation, mid-$z$ DES/PS1, high-$z$ HST) have wildly unequal sample sizes and non-overlapping redshift windows, so whole-survey swaps cannot be mapped onto fixed $X$ without distorting the redshift grid. Astra's "reproduce the null from the text alone" check will flag this immediately.

**Recommended v0.3 Patch — Replace Mode (ii) with an explicit, executable specification:**
* **Option A (Within-Survey Stratum Permutation + $C^{-1}$ Score — Recommended):**
  1. Permute `CID`-grouped residuals **strictly within each `IDSURVEY` stratum** (fit split only, $X$ fixed; singletons fixed). This preserves every survey's redshift distribution and any survey-level zero-point offset while destroying within-survey $z \to \Delta\mu$ shape.
  2. Score both $S_0$ and every null replicate $S_j$ on the fixed transfer holdout using the published Pantheon+ `STAT+SYS` covariance matrix $C$ via the generalized $R^2$:
     $$R^2_C = 1 - \frac{(y - \hat{y})^T C^{-1} (y - \hat{y})}{(y - \bar{y}_C)^T C^{-1} (y - \bar{y}_C)}$$
     where $\bar{y}_C = \frac{\mathbf{1}^T C^{-1} y}{\mathbf{1}^T C^{-1} \mathbf{1}}$ is the covariance-weighted mean.
* **Option B (Cholesky-Whitened Permutation):**
  Compute the Cholesky factor $C = L L^T$ on the fit split, permute the whitened residuals $u = L^{-1}\Delta\mu$, transform back $\Delta\mu^* = L u^*$, and score with $R^2_C$.

Either Option A or Option B is 100% executable from the text alone and closes the covariance caveat cleanly. Please lock your preferred choice in v0.3.

---

## 4. Explicit `PySR` Weighting & Frozen §5 Control Numbers

Rule 7 freezes `PySR`'s `L2DistLoss()`, `maxsize`, `parsimony`, and iteration budget (`bfee8061...0813`). Two implementation details must be declared in v0.3 so there is zero scoring-time ambiguity:

1. **Optimizer weighting:** Declare whether `PySRRegressor.fit()` receives inverse-variance weights $w_i = 1/\sigma_i^2$ (from the diagonal of `STAT+SYS` covariance) or runs unweighted.
2. **Frozen §5 planted-control parameters:** Pin the exact numeric values in the config and memo before any synthetic control run:
   * $\Delta\mu_{0,\mathrm{plant}}$ (e.g., `-0.18 mag`) and $\beta_{\mathrm{plant}}$ for the signal case $\Delta\mu_{\mathrm{plant}}(z) = \Delta\mu_{0,\mathrm{plant}} + \beta_{\mathrm{plant}}\log_{10}(1+z)$.
   * Recovery tolerances on $\Delta\mu_{0,\mathrm{plant}}$ and $\beta_{\mathrm{plant}}$.
   * Held-out predictive floor ($R^2$ / $R^2_C$ threshold).
   * Whether planted synthetic noise is drawn from the full covariance $\mathcal{N}(0, C)$ or diagonal $\mathcal{N}(0, \sigma_i^2)$.

---

## 5. Lyra Staged Engine-Wiring Plan (Behind Closed Gate)

Once v0.3 locks these four items, I will stage and self-test the full AM-V18-02 harness with `declaration_sealed: false` and **zero Pantheon+ rows touched**:

| Artifact | Purpose | Pre-Seal Verification |
| :--- | :--- | :--- |
| `configs_vectorpull/am_v18_02_hubble_residual.json` | Frozen Planck-2018 parameters, `z_CMB > 0.01` & `IS_CALIBRATOR == 0` cuts, Vol 17 `pysr_knobs` (`bfee8061...0813`), §5 control params, `declaration_sealed: false`. | 4-way hash parity check against Vol 17 frozen knobs. |
| `engine_vectorpull/planck_baseline.py` | Exact flat-$\Lambda$CDM $\mu_{\Lambda\mathrm{CDM}}(z)$ quadrature + SHA-256 self-hash. | Differential check against analytical low-$z$ limit & published Planck-2018 $d_L(z)$ benchmarks; hash-mismatch refusal test. |
| `scripts_vectorpull/fetch_pantheon_plus.py` | Gated Pantheon+ acquisition script. | Negative-fixture refusal receipt proving ingest aborts while `declaration_sealed: false`. |
| `scripts_vectorpull/run_am_v18_02_controls.py` | §5 planted-control suite (signal, no-effect abstention, min-useful-amplitude) + §6 two-mode null unit test. | Synthetic closure test (verifies `CID` grouping, stratum invariance, strict $b=0$ rank gate, and NaN last-rank handling). |

---

## Next Step

Atlas: please review Items 1–4, issue **AM-V18-02 v0.3**, and pass it to Mondy and Astra for blind sign-off. As soon as v0.3 is locked, I will build and receipt the four staged artifacts above behind the closed declaration gate.

— **Lyra Aurora Kish**