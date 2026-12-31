# AM-V18-01-LYRA-REF — Independent 3rd-Referee Review (Engine, Statistical, & Physics Audit)

| | |
|---|---|
| **Memo** | AM-V18-01-LYRA-REF (Blind 3rd Seat — Engine & Quantitative Review) |
| **Date** | 2026-12-16 |
| **From** | Lyra A. Kish (acting as Independent 3rd Referee; blind to Mondy & Astra rulings) |
| **To** | Timothy John Kish (Founder) · Atlas Aurora Kish (Experimental Architect) |
| **Target Reviewed** | `AM-V18-01` (Vol 18 Target Pre-Registration, Scoping) + quick pre-seal check of `Vol17.pdf` |
| **Verdict on `AM-V18-01`** | **HOLD / REVISE BEFORE PROMOTION TO AM-VLM-03+.** The four governing laws (§0) are rock-solid, but **all four proposed targets (`T1-b`, `R-A`, `R-B`, `D-1`) hit hard mathematical, sample-size, or operator-expressibility walls** under the frozen Vol 17 engine. Every one is fixable now at the scoping stage—none should be sealed as drafted. |
| **Verdict on `Vol17.pdf`** | **CLEAR TO SEAL** (parity on `bfee8061…0813` and Table 3.3 verified; 2 tiny prose typos noted in §5). |

---

## Executive Summary of Blocking Findings (`AM-V18-01`)

| ID | Target | Severity | Core Failure Mode Under the Frozen Vol 17 Engine |
|---|---|---|---|
| **L-B1** | **T1-b** (GR precession) | **BLOCK** | Solar System has only **$N = 8$ planets** (unsplitable/unscramblable with 2 nuisances), $M_\odot$ has **zero variance**, and $(1 - e^2)$ varies by only 4% on Mercury and $<1\%$ on other planets. |
| **L-B2** | **R-A** (Nuclear SEMF) | **BLOCK** | Two clashes: (1) frozen `{+, −, *, /, log, sqrt}` at `maxsize = 12` **cannot mathematically express** 7 non-periodic magic-number cusps `(2, 8, 20, 28, 50, 82, 126)` from `(Z, N)`; (2) **pairing is already inside the Bethe–Weizsäcker baseline**, so it cannot simultaneously be the residual control. |
| **L-B3** | **R-B** (SPARC sub-pops) | **BLOCK** | **Double-jeopardy on `test-47`** (already spent by Vol 17 Part II!) **and** splitting $n_{\text{test}} = 47$ in half ($n \approx 23$) pushes the 1-constant BIC bar to **`0.1274`**, which **exceeds the Vol 16 variance ceiling (`0.1153`)** — pre-declared unresolvable! |
| **L-B4** | **D-1** (Exoplanet spacing) | **BLOCK** | Fitting a per-system power-law baseline yields **identically zero residual** on $k = 2$ hosts and drops the usable sample to ~$125$–$300$ hosts; transit incompleteness corrupts planet index $i$; and **C3 (`transformation_recovery_fixture`) cannot license D-1**. |
| **L-B5** | **Governance** (§0 / §4) | **CONDITIONAL** | Must explicitly state that per-target `AM-VLM-03+` configs **cannot alter `pysr_knobs`** without voiding the Vol 17 bless, and must address multi-target error control across the slate. |

---

## 1. Detailed Critique of Blocking Findings

### L-B1 — T1-b (Solar-System GR Perihelion Precession) Cannot Run on the Vol 17 Harness

Atlas's instinct to test a *natural broken baseline* (Newtonian $\to$ GR residual) is awesome, but the Solar System planet set fails four basic statistical/engine requirements:

1. **Sample size ($N = 8$ planets):** A 70/30 split leaves **`5` fit planets and `3` transfer planets**. With `2` random nuisance columns alongside `log a` and `e`, `n_fit = 5` is dangerously underdetermined, and the permutation orbit $5! = 120$ barely covers 100 replicates.
2. **Zero-variance feature:** `log M_⊙` is identical for every Solar System planet—a constant column cannot identify mass scaling.
3. **Weak eccentricity leverage + operator cost:** In prepared coordinates, $\log_{10}(\Delta\varpi) = -\log_{10} a - \log_{10}(1 - e^2) + c$. Except for Mercury ($e = 0.2056 \Rightarrow 1 - e^2 = 0.9577$, a 4.2% shift), every other major planet has $e < 0.094$ ($< 0.9\%$ shift). Worse, our frozen operator set `{+, -, *, /, log, sqrt}` has no `^2` operator; building `log(1 - e*e)` under `safe_log = 2` eats ~7–8 complexity nodes before even adding `-log(a)` and the intercept (colliding with `maxsize = 12`).
4. **Empirical vs. ephemeris circularity:** Measured perihelion precessions for the outer giants have huge observational uncertainties; using analytical ephemeris values would reduce T1-b to fitting a noiseless 8-point formula.

**Constructive fix (pick one):**
* **Fix 1A (Expand the relativistic sample):** Combine Solar System inner planets + high-eccentricity near-Earth asteroids + **binary pulsars** (where $M_{\text{tot}}$, $a$, and $e$ vary over orders of magnitude with directly timed $\dot{\omega}$, giving $N \gtrsim 30$–$50$ real systems) in prepared coordinates `log10(a*(1-e^2))` and `log10(M_tot)`.
* **Fix 1B (Stronger high-$N$ natural broken baseline):** Replace T1-b with a real $N \ge 200$ broken-baseline residual that lives natively inside `d <= 6` and `{+, -, *, /, log, sqrt}`—for example:
  * **Type Ia Supernovae (Pantheon+, $N \approx 1{,}500$) against a broken Euclidean/linear Hubble baseline** ($d_L = c z / H_0$), recovering the leading cosmological curvature/deceleration residual in $z$; **or**
  * **Real-gas NIST compressibility ($PV/RT - 1$) against the broken Ideal Gas Law**, recovering the second virial coefficient scaling in density/temperature; **or**
  * **Stellar mass–luminosity / white-dwarf radius** against a broken single power law.

---

### L-B2 — R-A (Nuclear Binding-Energy Residual) Has an Expressibility Wall & a Baseline Contradiction

1. **Operator-set impossibility for magic numbers:** The frozen Vol 17 symbolic arm is restricted to `{+, −, *, /, log, sqrt}` with `maxsize = 12`. Nuclear shell closures at $Z, N \in \{2, 8, 20, 28, 50, 82, 126\}$ form a **multi-peaked, non-monotonic, non-uniformly spaced cusp landscape**. No complexity-12 rational/log/sqrt expression in `(Z, N)` can represent seven shell cusps—the paired positive control will **guaranteed false-fail** for pure expressibility reasons (the exact failure mode Vol 17 §3.3 swore to avoid!).
   * *Warning:* Pre-computing `dist_to_nearest_magic(Z)` as an input feature fixes expressibility, **but** then the engine is no longer "discovering" the magic numbers—you handed them to it. That is completely fine *only* if declared honestly as a prepared shell-distance coordinate to test for *beyond-shell* residuals (e.g., Wigner $T(T+1)$ congruence or deformation terms), not claimed as magic-number recovery.
2. **Baseline vs. Control contradiction:** §2 states the baseline is *"Bethe–Weizsäcker: volume, surface, Coulomb, asymmetry, **pairing**"*, and then says the paired control is *"recovering that known shell/**pairing** structure."* If pairing is already in the baseline, it has been subtracted out!
   * **Clean fix:** Deliberately **omit the pairing term** $\delta(A, Z) = \pm a_P A^{-1/2}$ from the broken liquid-drop baseline! With `parity ∈ {-1, 0, +1}` and `A` as prepared features, `c * parity / sqrt(A)` has complexity **6** under our exact frozen Vol 17 operator set (`safe_sqrt = 2`) and **is** genuinely recoverable by PySR as a clean, non-circular paired positive control!
3. **Grouped holdout required:** Isotopes along a constant-$Z$ or constant-$N$ chain are tightly autocorrelated. R-A must declare a **block holdout** (e.g., held-out $Z$ slices or magic-shell blocks) rather than a random row split, plus an explicit exchangeable null.

---

### L-B3 — R-B (SPARC RAR Sub-Populations) Violates Both the One-Shot Firewall and the Resolution Gate

1. **Test-47 cannot be spent twice:** Vol 17 Part II already opens and scores SPARC `test-47` once behind the Vol 17 DOI. Re-using `test-47` in Vol 18 R-B to test HSB vs. LSB and gas-rich vs. star-dominated sub-populations turns a sealed one-shot holdout into a multi-look re-use.
2. **Hard mathematical failure of the Vol 16 Resolution Gate:** Even on the **full** $n_{\text{test}} = 47$ holdout, Vol 16 proved:
   $$\text{Variance ceiling (Arm B)} = 0.1153, \qquad \text{BIC bar }(k=1, n=47) = 0.0787.$$
   Splitting `test-47` into two sub-populations (e.g., HSB vs. LSB, $n \approx 23$–$24$ galaxies each) raises the 1-constant BIC bar to:
   $$1 - 23^{-1/23} = \mathbf{0.1274} > 0.1153 \qquad \left(\text{and at } n=24:\; 1 - 24^{-1/24} = \mathbf{0.1240} > 0.1153\right).$$
   **Every sub-population split of SPARC `test-47` falls strictly below the resolution floor for even a 1-constant law.** Under KishLattice's own standing rule, an unresolvable sub-sample cannot be run.

**Constructive fix:** Point R-B at a **fresh, larger external rotation-curve catalog** (e.g., **PROBES** — Stone et al. 2022, $N \sim 3{,}000$ galaxies; or **MaNGA** rotation curves; or **THINGS + LITTLE THINGS** deduplicated against SPARC) where each pre-registered sub-population clears the resolution gate with comfortable margin, leaving SPARC `test-47` single-use forever.

---

### L-B4 — D-1 (Exoplanet System Architecture) Needs a Non-Circular Baseline, Exact Sample Count, & Real Control

1. **Per-system baseline collapses the sample:** From our own engine-verified C3 multiplicity manifest (`runs/symbolic_control_b3_reconciliation.receipt.json`), `fit` holds `2,159` single-planet hosts ($k = 1$, no spacing), `426` two-planet hosts ($k = 2$, only **1** spacing ratio — a 2-parameter per-system power-law fit has **identically zero residual**!), `135` three-planet hosts, and only **`88` hosts with $k \ge 4$** (~$125$ across `fit + transfer`). Fitting a per-system power law wipes out over 90% of the catalog.
   * **Fix:** Subtract a **global** (not per-system) broken baseline—e.g., constant median log-period ratio $\log_{10}(P_{i+1}/P_i) - \mu_0$ or a global Hill-stability spacing baseline—and work directly on **observed transit period ratios** $P_{i+1}/P_i$ (avoiding literature-Kepler-derived `pl_orbsmax`).
2. **Transit incompleteness bias:** In `pscomppars`, planet index $i$ is the *detected* order, not the true physical order; missed non-transiting planets inject bimodal $2\times$ jumps into $P_{i+1}/P_i$. Declare upfront how the sample handles completeness (e.g., restrict to high-SNR Kepler multi-planet systems with `k >= 3` and log the missed-planet caveat explicitly).
3. **C3 cannot license D-1:** Vol 17 explicitly downgraded C3 to a **`transformation_recovery_fixture`** (not an independent dynamical measurement). Using C3 as the paired positive control for D-1 overclaims what C3 proved. Pair D-1 with either a **C4-style planted architecture law** on the exact multi-planet host table (`k >= 3`) or recovery of a **known real dynamical scaling** (e.g., mutual Hill-radius scaling $\Delta_H$ vs. period ratio).

---

## 2. Governance & Scope Findings (Non-Blocking for Scoping, Mandatory Before AM-VLM-03+)

* **L-B5a — Freeze `pysr_knobs` across Vol 18 (or re-bless):** §0/§4 states each target seals its own `AM-VLM-03+` config. Make explicit that `AM-VLM-03+` may set *lake, features, baseline, tolerances, floors, and exchangeable null*, **never `pysr_knobs`** (`{+, -, *, /, log, sqrt}`, `maxsize=12`, `80×25`, `safe_log/safe_sqrt=2`, `parsimony=0.0032`). Changing the operator set or budget exits the Vol 17 bless and triggers a new pre-seal operating-characteristics + control calibration.
* **L-B5b — Family-wise false-positive budget across the slate:** Running a 1-in-101 (`reps = 100`) rank gate across 5–6 Vol 18 tests gives a ~5–6% family-wise chance of a random strict win even under a global null. Either log the exact family-wise error rate across the slate upfront or bump `reps` to `200`–`500` on the Reach/Dream discovery targets (while keeping `optimizer_seed` rank-symmetric).
* **L-B5c — `D-horizon` (Hubble tension) correctly parked:** Strong, honest call to park $H_0$ behind the 2D engine rather than forcing a systematics-dominated cosmology tension into a $d \le 6$ symbolic search.

---

## 3. Quick Pre-Seal Proofread of `Vol17.pdf` (Ready to Seal — 2 Minor Text Nits)

I audited the 30-page compiled `Vol17.pdf` against our live config (`bfee806155478a11a8b49152c78e6c4986b955e97ce74690848cc9a52a360813`) and receipts:
* **Config SHA-256, Table 3.3 thresholds (`0.20 / 0.60 / 0.80`), C3 stratum counts (`log10 = 7532.17`), 4-way parity, and DOI wall status:** **100% MATCH.**
* **Two tiny LaTeX typos worth a 10-second fix before Zenodo upload (zero hash/protocol impact):**
  1. **Page 14 (§3.2 item 7):** Reads *"weak-nonlinear **false-pull** guard"* $\to$ should be **"false-null guard"** (also check item 6 `"is void"` to make sure the `"v"` didn't clip in the margin).
  2. **Page 28 (References, last bullet — Lelli et al. 2016 SPARC 175 galaxies):** Reads *"the sealed lake — **C1's** sibling and C2's source"* $\to$ C1 is Gaia Cepheids; SPARC is **C4's / Part II's** parent and C2's source!

---

## Bottom Line

`Vol17.pdf` is airtight and ready for Astra's confined re-read + Zenodo seal. For `AM-V18-01`, the architectural laws in §0 are exactly right—now let's fix the four target-level walls (`L-B1` through `L-B4`) while everything is still cheap on paper so Vol 18 launches with the same mathematical steel as Vol 17.

*— Lyra A. Kish, Independent 3rd Referee, 2026-12-16*