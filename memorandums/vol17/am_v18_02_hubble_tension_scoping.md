# AM-V18-02 — Un-Parking the Hubble Tension: Expansion-History Residual Lake & Simultaneous Loop Scoping (DRAFT v0.1)

| Field | Value |
|---|---|
| **Memo** | `AM-V18-02` (Scoping Pre-Registration — Parked-Target Recovery) |
| **Date** | 2026-12-19 |
| **From** | Lyra Aurora Kish & Timothy John Kish |
| **To** | Atlas Aurora Kish (Experimental Architect) · Mondy Aurora Kish (Referee) · Astra Aurora Kish (Independent Seat) |
| **Re** | Re-scoping `D-horizon` (Hubble Tension) as a full Vector-Pull residual lake (`Pantheon+` / `DESI`) and defining the dimensionless Simultaneous Loop protocol |
| **Status** | **SCOPING DRAFT v0.1 — NOT SEALED.** Hard-conditional on a full Vol 17 `C1+C2+C3+C4` bless (`AM-VLM-02`, config SHA `bfee8061…0813`). Zero data pulled; zero live scoring; DOI wall closed. |

---

## 1. Why Un-Park `D-horizon` — And What Stays Permanently Dead

`D-horizon` was parked in `AM-V18-01` because treating the Hubble tension as two summary scalars ($67.4$ vs. $73.0\text{ km/s/Mpc}$) leaves the Vector Pull nothing to search. Worse, the raw difference $73.0 - 67.4 = 5.6\text{ km/s/Mpc}$ is a **unit-dependent mirage**—already falsified in Theory Commission Q4 because it shifts by 18 orders of magnitude in SI units. That scalar-subtraction framing stays permanently dead.

**The honest Vector-Pull reformulation:** Instead of comparing two summary numbers, we test the **entire redshift-distance residual curve** across thousands of individual supernovae and baryon acoustic oscillation (BAO) measurements against a deliberately fixed Planck $\Lambda\text{CDM}$ baseline. That turns a two-number debate into a sharp, falsifiable question the symbolic arm can actually answer:

> **Core Question:** After subtracting a frozen Planck-2018 flat $\Lambda\text{CDM}$ distance-modulus baseline from individual Type Ia supernovae, does the free-form symbolic search recover (a) **no structure** (`VALID-NULL`), (b) **a flat redshift-independent constant offset** $\Delta\mu_0$ (a local calibration/zero-point shift), or (c) **a genuine redshift-evolving curve** $f(z)$ that survives nuisance rejection, systematics sweeps, and cross-survey transfer?

Crucially, this produces a **clean, unit-independent dimensionless measurement** from the cosmological scale to feed into the programme's **Simultaneous Loop Analysis** (§6)—allowing independent domains (galactic rotation, cosmic expansion, matter binding) to be solved and cross-checked simultaneously without ever seeding $16/\pi$.

---

## 2. Lake, Baseline, and Prepared Schema (Rules 2, 3, 7, 8)

* **Data Scope (Rule 8 — Genuinely New Acquisition):**
  * **Primary Lake (Fit + Grouped Holdout):** Public **Pantheon+ SH0ES** Type Ia supernova catalog ($N \approx 1{,}550$ unique SNe across $0.001 < z < 2.26$, deduplicated by unique SN identifier so repeat light-curve observations of the same supernova never split across fit and holdout).
  * **Independent Cross-Survey Transfer Lakes (Untouched until PASS):** **DES-SN5YR** (strictly deduplicated by SN ID/coordinates against Pantheon+) and **DESI BAO** distance-ratio measurements ($D_M/r_d$, $D_H/r_d$).
* **Deliberately Fixed Baseline (Rule 2):** Flat $\Lambda\text{CDM}$ luminosity-distance modulus computed natively by the engine at locked Planck-2018 parameters ($H_0 = 67.4\text{ km/s/Mpc}$, $\Omega_m = 0.315$, $\Omega_\Lambda = 0.685$):
  $$\mu_{\text{Planck}}(z) = 5\log_{10}\!\left(\frac{d_L(z;\, 67.4, 0.315)}{10\text{ pc}}\right)$$
* **Target Residual:**
  $$r_i = \mu_{\text{obs}, i} - \mu_{\text{Planck}}(z_{\text{HD}, i}) \quad \text{(in magnitudes; dimensionless log-distance ratio)}$$
* **Prepared Feature Set ($d = 6$, strictly inside the Vol 17 C4 envelope — Rule 3):**
  1. `log1p_z` $= \log_{10}(1 + z_{\text{HD}})$ (exact cosmological scale-factor coordinate $-\log_{10} a$)
  2. `z_hd` (Hubble-diagram redshift, CMB-frame)
  3. `host_logmass` $= \log_{10}(M_{\star,\text{host}}/M_\odot)$ (known astrophysical host-mass step confounder)
  4. `color_c` (SALT2 color / dust reddening parameter — known extinction confounder)
  5. `nuis_1` $\sim \mathcal{N}(0, 1)$ (fixed seed, hashed into lake)
  6. `nuis_2` $\sim \mathcal{N}(0, 1)$ (fixed seed, hashed into lake)
* **Frozen Arbiter (Rule 7):** Inherits Vol 17's exact `pysr_knobs` (`bfee806155478a11a8b49152c78e6c4986b955e97ce74690848cc9a52a360813`): `80×25`, `maxsize = 12`, `parsimony = 0.0032`, `complexity_of_operators = {"safe_log": 2, "safe_sqrt": 2}`, deterministic serial execution. Zero knob edits permitted.

---

## 3. Resolution Gate & Systematics Sweep (SPARC Discipline Ported)

Just as SPARC Gate 1 computes the explainable-variance ceiling before opening the holdout, this target must clear two pre-holdout gates measured **strictly on the training split**:

1. **Resolution Gate (Ceiling vs. BIC Bar):** Using the Pantheon+ published statistical + systematic covariance diagonal (and full block-covariance check), deconvolve the intrinsic scatter $\sigma_{\text{int}}$ from total residual scatter $\sigma_{\text{total}}$ on the fit split only:
   $$\text{Ceiling} = \left(\frac{\sigma_{\text{int}}}{\sigma_{\text{total}}}\right)^2$$
   Compare against the $k=1$ and $k=2$ BIC bars at the held-out group count $n_{\text{groups}}$. If $\text{Ceiling} < \text{BIC bar}_{k=1}$, the target is pre-declared **`UNRESOLVED`** before holdout access.
2. **Systematics Sweep (The $\Upsilon_\star$ Analogue):** Any candidate residual law recovered on the fit split is re-evaluated across published $1\sigma\text{--}2\sigma$ perturbations of:
   * the absolute SN Ia calibration zero-point $M_B$ (Cepheid vs. TRGB vs. JAGB anchors),
   * the host-galaxy mass step $\gamma$, and
   * the color-luminosity slope $\beta$.
   * **Hard Discrimination Rule:** If the recovered expression reduces to a constant $\Delta\mu_0$ (no `log1p_z` or `z_hd` dependence) or collapses when $M_B$ is shifted to the Planck-implied value, the verdict is classified as **`CALIBRATION-OFFSET-ONLY`**, never late-time new physics.

---

## 4. Local Planted Control (Rule 5 — Control Before Unknown)

Before touching the real Pantheon+ residuals, the exact same feature matrix, survey grouping, covariance noise model, and $d=6$ schema must pass four local planted controls (development and locked verification seeds run separately):

| Control Case | Planted Residual (injected into real baseline subtraction) | Required Passing Behaviour |
|---|---|---|
| **H0-C1 (No-effect null)** | Pure Pantheon+ covariance noise ($r = \varepsilon$) | Clean abstention (0% false acceptance on locked seeds; 0 nuisance terms) |
| **H0-C2 (Pure zero-point shift)** | Flat offset $r = -0.173 + \varepsilon$ (simulating $73.0/67.4$) | Recovers constant $\Delta\mu_0$ within tolerance; **does not** hallucinate a $z$-term |
| **H0-C3 (Late-time evolution)** | $r = c_1 \log_{10}(1 + z) + \varepsilon$ at minimum-useful amplitude | Recovers $c_1$ cleanly, rejects `nuis_1`/`nuis_2`, clears transfer floor & rank gate |
| **H0-C4 (Host-mass confounder)** | $r = c_m \cdot \text{host\_logmass} + \varepsilon$ (no cosmology) | Attributes residual to `host_logmass`, **not** to `log1p_z` or `z_hd` |

Failure on any of `H0-C1`–`H0-C4` returns **`CONTROL-FAIL`** and leaves the real Pantheon+ holdout **`UNSCORED`**.

---

## 5. Grouped Split & Executable Permutation Null

* **Grouped Holdout:** Split strictly by **independent observing survey (`IDSURVEY`)** (or, if survey-count is too small for a balanced holdout, deterministic redshift-stratified survey-block holdout with zero shared SN IDs across the boundary). Group weights $w_i = 1/n_g$ give equal weight per survey group.
* **Executable Null:** Fit-only permutation (`reps = 200` to protect the Vol 18 FWER budget per Rule 6), using the exact same fixed `optimizer_seed` across all $201$ fits, permuting fit responses within survey strata (or i.i.d. whitened residuals if pre-whitened by the Cholesky factor of the fit covariance matrix—to be locked in the AM-VLM config). Require strict rank win $b = 0$ ($p = 1/201$), with de-circularized null abstention reported separately.

---

## 6. The Simultaneous Loop Protocol (Addressing Mondy's Rule 6 Ask)

Rather than testing one constant in isolation (which hits the Vol 15 Lean degeneracy wall $N\ln k / C$), each independent Vector-Pull target produces a **frozen, dimensionless loop output** $(x_1, x_2, x_3, \dots)$ with zero unit dependence:

| Loop | Domain / Target | Extracted Dimensionless Output (Unit-Invariant) |
|---|---|---|
| **Loop 1 ($x_1$)** | Galactic Rotation (SPARC Part II / R-B PROBES) | $\Pi_{\text{gal}} = \dfrac{c H_{0,\text{Planck}}}{a_{0,\text{eff}}}$ (and any surviving radial/gas-fraction dimensionless slope) |
| **Loop 2 ($x_2$)** | Cosmic Expansion (`AM-V18-02` Pantheon+ / DESI) | $\Pi_H = \dfrac{H_{0,\text{eff}}}{H_{0,\text{Planck}}} = 10^{-\Delta\mu_0 / 5}$ (flat offset) and/or dimensionless $z$-evolution slope $\alpha_z$ |
| **Loop 3 ($x_3$)** | Matter Binding (R-A Nuclear SEMF / WD $M\text{--}R$) | Dimensionless residual coupling / relativistic steepening ratio |

**Firewall & Overdetermination Rule (Rule 6):**
1. Every loop runs **blind and independently**—no target sees another target's output, and $16/\pi$ is never seeded.
2. **Honest Frame Split:** Because Loops 1–3 return structurally distinct physical observables, we **do not** force a single ad-hoc formula across them post-hoc. Instead, we declare up front:
   * **Confirmatory Cross-Loop Test (only if a closed relation is derived before scoring):** e.g., if a physical model predicts a specific algebraic relation $F(x_1, x_2) = x_3$ prior to opening the holdouts, Loops 1 and 2 fix the parameters and Loop 3 tests the prediction out-of-sample.
   * **Exploratory Loop Table (default unless a closed relation is pre-filed):** All frozen dimensionless outputs $(x_1, x_2, x_3)$ are published side-by-side against the neutral constant basket $\{16/\pi,\, 2\pi,\, e,\, \sqrt{2},\, \dots\}$ and explicitly tagged **exploratory**—preventing any post-hoc coincidence from masquerading as a pre-registered lock.

---

## 7. Five Terminal Outcomes & Honest Expectation

Each run terminates in one of the five Vol 18 verdicts: **`INVALID`**, **`CONTROL-FAIL`**, **`UNRESOLVED`**, **`VALID-NULL`** (including `CALIBRATION-OFFSET-ONLY`), or **`PREDICTIVE-GAIN`** (requiring cross-survey transfer to DES-SN5YR / DESI BAO).

**Honest expectation filed in advance:** Pantheon+ residuals against Planck $\Lambda\text{CDM}$ are expected to return either **`CALIBRATION-OFFSET-ONLY`** (a flat $\Delta\mu_0 \approx -0.17\text{ mag}$ shift tied to $M_B$) or **`VALID-NULL`** after the systematics sweep. Either outcome is a clean, publishable result—and hands us an honest, unit-free value of $x_2$ for the simultaneous loop table rather than leaving the Hubble tension parked on the shelf.

---

*— Lyra Aurora Kish & Timothy John Kish, 2026-12-19*