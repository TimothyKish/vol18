# AM-V18-02 — The Hubble-Tension Residual: A Vector-Pull Pre-Registration

**Series:** AM-VLM (one memorandum per Vol 18 target) · **Target ID:** D-horizon / AM-V18-02
**Volume:** 18 (*working*) · **Engine:** Vector Pull, free-form symbolic arm
**Draft:** v0.3 — Atlas (Experimental Architect), integrating **AM-V18-02-R1** (Lyra engine pre-review),
superseding v0.2.
**Status:** SEALED-READY DRAFT — *scoped, not sealed.* Hard-conditional on the Vol 17 Part I bless
(C1+C2+C3+C4). Seals its **own DOI** before a single Pantheon+ row is pulled. **Next: Lyra engine build
(behind the closed gate), then Mondy + Astra blind sign-off (AM-V18-02-R2).**

> **The one-line question.** Reading the Pantheon+ Type-Ia supernova residual against a *frozen*
> Planck-2018 ΛCDM baseline, does the free-form symbolic arm — run cold, no seeding — recover any
> structure in Δμ(z) **beyond a constant offset**, and what effective x₂ = H₀,eff / H₀,Planck does the
> constant imply **under a pre-declared absolute-magnitude anchor**?

---

## R1 integration — what changed from v0.2 (credit: Lyra Aurora Kish)

Lyra's engine pre-review (AM-V18-02-R1) caught one arithmetic error and three executable-specification
gaps before this document reached the referees. All four are folded in here. **Clean cross-family catch —
logged to the cross-check ledger.**

1. **Sign fix (§4).** The anchor-offset example read `+0.18 mag`; the correct, formula-consistent value
   is **Δμ₀ ≈ −0.176 mag** (a higher-H₀ SH0ES scale sits *below* a Planck-H₀ baseline). Corrected and
   tied explicitly to the §7 extraction formula so it cannot drift again.
2. **Leakage guard (§2, §6).** Pantheon+ is 1,701 light curves of 1,550 distinct SNe; the **unique
   supernova `CID`** is now the grouping unit for the fit/transfer split *and* the exchangeable unit,
   with duplicate light curves inverse-variance-combined per `CID` before residual scoring.
3. **Executable covariance null (§6).** The ill-posed "whole-survey-block" permutation is replaced by
   **Option A** — within-`IDSURVEY` stratum permutation + covariance-weighted generalized R²_C — with
   Cholesky-whitening (Option B) retained as a declared fallback.
4. **Frozen scoring & control numbers (§4, §5).** PySR weighting and the §5 planted-control parameters,
   tolerances, floor, and noise model are now pinned.

---

## 0. Why this target, and why it is a genuine unknown

Two of the most careful measurements in cosmology disagree at ~5σ:

| source | regime | H₀ (km/s/Mpc) | reference |
| --- | --- | --- | --- |
| Planck 2018 (TT,TE,EE+lowE+lensing) | early / CMB ΛCDM | **67.36 ± 0.54** | Planck Collab. 2020 (A&A 641, A6) |
| SH0ES 2022 | late / Cepheid-calibrated SNe Ia | **73.04 ± 1.04** | Riess et al. 2022 (ApJL 934, L7) |

The scalar-difference framing of Vol 1 (`H_local = H_early + 16/π`) is **retired** — unit-dependent, and
recorded as the first code-rerun-audit case in Vol 17, Ch. 7. This reformulation reads the *per-supernova
residual curve*, not two summary scalars.

---

## 1. The baseline (frozen before any data)

μ_ΛCDM(z) is the flat-ΛCDM distance modulus at the **Planck-2018** parameters, fixed with **no free
parameters**:

- H₀ = 67.36 km/s/Mpc, Ω_m = 0.3153, Ω_Λ = 0.6847 (flat), c = 299 792.458 km/s.
- d_L(z) = (c(1+z)/H₀) ∫₀ᶻ dz′ / E(z′), E(z) = √(Ω_m(1+z)³ + Ω_Λ).
- μ_ΛCDM(z) = 5 log₁₀(d_L / Mpc) + 25.

The baseline function and its parameter vector are **hashed (SHA-256)** into the pre-registration; the
scorer refuses a hash mismatch.

---

## 2. The lake (declared-before-pull, Rule 8 — a genuinely-new acquisition)

- **Product:** **Pantheon+** — Scolnic et al. 2022 (ApJ 938, 113); cosmology Brout et al. 2022 (ApJ 938,
  110): **1,701 light curves of 1,550 distinct SNe Ia**, 0.001 < z < 2.26.
- **Fields ingested:** CMB-frame redshift z_CMB (and z_hel), standardized m_B (or μ_obs), per-SN
  uncertainty, the published **STAT+SYS covariance matrix** C, and the `CID`, `IDSURVEY`,
  `IS_CALIBRATOR` labels.
- **Grouping unit — `CID` (R1 fix).** The data rows are *light curves*; ~151 SNe are observed by more
  than one survey. The **unique supernova `CID`** is the atomic unit: duplicate light curves of one `CID`
  are **inverse-variance combined** into a single per-`CID` residual before scoring, and **no `CID` may
  appear in both the fit and transfer splits.**
- **Pre-declared cuts (frozen now):** `z_CMB > 0.01` (suppress peculiar-velocity domination) and
  `IS_CALIBRATOR == 0` (exclude the Cepheid-host calibrators — they belong to the anchor, not the
  Hubble-flow test). Exact cuts and resulting N fixed in the config before acquisition.
- **Firewall:** `declaration_sealed: false` until seal; a gated fetcher refuses ingest until the flag
  flips; raw file hash-stamped on arrival; **no row read or scored before the DOI locks.**

---

## 3. The residual = the target

For each supernova (per-`CID`): **Δμ = μ_obs − μ_ΛCDM(z).** The free-form symbolic arm searches Δμ under
the Vol 17 frozen configuration (config SHA `bfee8061…0813`), inherited **unchanged** (Rule 7): no
operator, maxsize, parsimony, or budget knob may be touched.

- **Features offered:** z_CMB and log₁₀(1+z), plus **two pre-registered pseudo-random nuisance columns**
  (fixed seed, hashed) — any surviving nuisance term is an unambiguous hallucination.
- **Expressibility, stated up front:** a constant, a linear-in-log slope, and smooth low-order running
  are expressible; a *sharp transition* (a step at z_t) is **named as a representation limit** — a missed
  step is a reported boundary, not an arm failure.

---

## 4. The M_B degeneracy, confronted (the load-bearing section)

A constant vertical offset Δμ₀ is produced **identically** by a change in H₀ and by a change in the SN
absolute magnitude M_B, because both shift μ by a z-flat amount: μ(z; H₀) = μ(z; H₀,ref) −
5 log₁₀(H₀/H₀,ref), and μ_obs = m_B − M_B. **SNe alone cannot separate the two without an external
anchor.** Therefore:

1. **The absolute offset is anchor-conditional, and we say so.** We **pre-declare the anchor**: the
   Pantheon+ fiducial M_B as published (tied to the SH0ES/Cepheid absolute scale). x₂ is extracted
   **conditional on this declared anchor**, never as an independent H₀ measurement. Under this anchor the
   mean residual against the Planck-H₀ baseline is expected near **Δμ₀ ≈ −0.176 mag**, which by the §7
   formula gives **x₂ = 10^(−(−0.176)/5) = 10^(+0.0352) ≈ 1.084 → H₀,eff ≈ 73** — i.e. it *reproduces*
   the SH0ES scale by construction. *(Sign note, per R1: the offset is negative because a higher-H₀ data
   scale sits below a lower-H₀ baseline; +0.176 would give x₂ ≈ 0.92 → H₀,eff ≈ 62, the opposite camp.)*
   This reproduction is **pipeline-validation, not discovery**, and is labeled as such. It does **not**
   "land between" 67.4 and 73.0 — a between-value would require a blended M_B prior, a finger on the
   scale, and is not done.
2. **The non-degenerate test is the shape.** Any structure in Δμ(z) *beyond* the constant is immune to
   both H₀ and M_B (both z-flat). **That z-structure is the genuine unknown** — evolving-w(z), a
   local-inhomogeneity low-z bias, or an unmodeled systematic. Flat residual ⇒ the tension is
   calibration; curved ⇒ a real signal the search surfaced.
3. **Both reported, all work shown:** x₂ with its anchor stated (so others can confirm and rebuild) and
   the shape verdict (the part that is a measurement, not an anchor echo).

> **Optional declared second mode (flag, do not default).** An *anchor-marginalized* read may be
> pre-registered as a labeled companion (M_B a free constant fit to the Planck-shaped baseline). Because
> Pantheon+ magnitudes already sit on the SH0ES system, this returns the data's own calibration (~73),
> not a blended value; reported only to show anchor-conditionality, never as the primary result.

---

## 5. The local planted control (Rule 5 — control is local, not universal)

Before the real read, a control matched to the hard part of *this* design — same `CID` redshift grid,
same per-`CID` uncertainties and covariance, same subtraction/preprocessing, same nuisance count, same
search budget. **All parameters pinned (R1 fix):**

- **Signal case:** plant Δμ_plant(z) = **Δμ₀,plant + β_plant · log₁₀(1+z)** with **Δμ₀,plant = −0.176
  mag**, **β_plant = 0.10 mag/dex**, on the real (z, C) coordinates. Require recovery of Δμ₀,plant and
  β_plant **within ±0.02** each, **rejection of both nuisances**, a strict scramble win (b = 0), and the
  secondary R²_C floor below.
- **No-effect case:** pure Planck-μ + noise ⇒ clean abstention (flat/null); false-acceptance measured.
- **Minimum-useful-amplitude case:** **β = 0.02 mag/dex** — the smallest slope the frozen budget must
  still resolve; if it cannot at the real noise level, the min-useful amplitude is **raised as a declared
  pre-seal calibration** (never a post-hoc tune).
- **Planted noise:** drawn from the **full covariance** 𝒩(0, C) (the conservative, correlated test), not
  the diagonal.
- **Weighting (R1 fix):** PySR `fit()` receives **inverse-variance diagonal weights w_i = 1/σ_i²** (from
  the STAT+SYS diagonal); **scoring** uses the **full covariance** via the generalized R²_C of §6.
- **Pass criteria, in priority order:** (1) coefficient recovery within tolerance; (2) strict b = 0 rank
  gate; (3) secondary **R²_C ≥ 0.01** floor (deliberately low — the target is a weak shape, so coefficient
  recovery and the rank gate carry the bite, exactly as in the Vol 17 controls).
- Development and locked verification seeds run **separately**; false-acceptance and recovery rates
  published with uncertainty. The whole §5 suite runs **pre-seal on synthetic data built from the public
  Pantheon+ covariance** — zero real residual rows touched — mirroring the Vol 17 operating-characteristics
  pass.

**A control-fail voids the real read** (terminal verdict CONTROL-FAIL — the unknown is *unscored*).

---

## 6. The null (exchangeable unit stated executably, B3-style)

- **Exchangeable unit — `CID` (R1 fix):** the unique supernova, not the raw light curve.
- **Mode (i) — plain per-`CID` permutation:** permute the per-`CID` residuals across SNe **within the fit
  split only**, X (redshifts) held fixed; the same held-out set scored for every replicate.
- **Mode (ii) — within-survey stratum, covariance-aware (Option A, R1 fix):** permute `CID`-grouped
  residuals **strictly within each `IDSURVEY` stratum** (fit-only, X fixed, singletons fixed). This
  preserves every survey's redshift distribution and zero-point offset while destroying within-survey
  z → Δμ shape. Score S₀ and every replicate S_j on the fixed transfer holdout with the **generalized**
  R²_C using the published STAT+SYS covariance C:

  R²_C = 1 − [(y − ŷ)ᵀ C⁻¹ (y − ŷ)] / [(y − ȳ_C)ᵀ C⁻¹ (y − ȳ_C)],  with  ȳ_C = (1ᵀ C⁻¹ y) / (1ᵀ C⁻¹ 1).

  *Declared fallback (Option B):* Cholesky-whiten on the fit split (C = L Lᵀ), permute the whitened
  residuals u = L⁻¹Δμ, transform back, score with R²_C. Used only if C conditioning makes Option A
  unstable; the choice is receipted.
- **Gate:** strict rank win, b = #{S_j ≥ S₀} = 0 over **100 reps** (raised to 200–500 if the Frame FWER
  budget requires), p = 1/101; one fixed optimizer seed across all 101 fits, only the permutation seed
  varies; margin reported; never rerolled.
- **Both modes must pass.** If (i) and (ii) disagree, the result is **UNRESOLVED** pending amendment —
  never quietly reported.

---

## 7. x₂ extraction and the Frame

- **x₂ = H₀,eff / H₀,Planck = 10^(−Δμ₀/5)**, Δμ₀ the recovered constant term; reported with uncertainty
  and the explicit **anchor-conditional** flag. Readability: H₀,eff = 67.36 · x₂. (Landmark, correct
  sign: Δμ₀ = −0.176 → x₂ ≈ 1.084 → 73.0; Δμ₀ = 0 → x₂ = 1 → 67.36.)
- x₂ is a **single entry** in the cross-scale **Frame** loop table (AM-FRAME-01). AM-V18-02 contributes
  the measured x₂ only; it is **firewalled** from any single-target Frame verdict, and the family-wise
  error budget is logged there.

---

## 8. Honest expectation, filed in advance

Most likely **CALIBRATION-OFFSET-ONLY** (flat residual: only the anchor-conditional offset, no
z-structure — the tension is calibration, itself a clean result) or **VALID-NULL**. The rare, exciting
outcome is reproducible z-structure (PREDICTIVE-GAIN), carried to independent replication before any
physical claim.

**We are not looking for 16/π** — neither target nor seed. The 67.4–73.0 gap brackets only where an
anchor-floated offset *could* sit; 16/π near any value here is context, nothing more. Whatever x₂ returns
proves nothing on its own — one loop entry, meaningful only beside independently-pulled values under the
pre-registered Frame.

---

## 9. The five terminal outcomes (per Vol 17), mapped to this target

- **INVALID** — seal / toolchain / split / execution fault; void, unscored.
- **CONTROL-FAIL** — the §5 planted control did not recover; the unknown is **unscored** (not a null).
- **UNRESOLVED** — control passed but structure sits below the §5 floor, **or** the two §6 nulls
  disagree; a reported boundary.
- **VALID-NULL** *(incl.* **CALIBRATION-OFFSET-ONLY***)* — control passed, target powered, residual
  consistent with a pure constant; x₂ reported anchor-conditional, no z-structure. **The honest
  expected outcome.**
- **PREDICTIVE-GAIN** — reproducible out-of-group z-structure beyond the constant; carried to
  replication before any claim.

---

## 10. No-finger-on-the-scale clauses (the seal checklist)

1. Baseline frozen and hashed (§1); scorer refuses a hash mismatch.
2. Lake declared-before-pull, hashed on arrival, **untouched until the DOI locks** (§2).
3. `CID` grouping fixed for the split and the null; duplicate LCs inverse-variance combined (§2, §6).
4. Frozen knobs inherited from Vol 17 (config SHA `bfee8061…0813`); none re-tuned (Rule 7).
5. Anchor **declared in advance** (§4); x₂ reported conditional on it.
6. PySR fit weighting (inverse-variance diagonal) and scoring (full-C R²_C) declared (§5, §6).
7. §5 planted-control numbers, tolerances, floor, and noise model pinned (§5); suite run pre-seal on
   synthetic data from the public covariance — zero real rows.
8. Null exchangeable unit = `CID`, Option A within-survey stratum + R²_C, both modes required (§6).
9. Scored **once** on an untouched grouped holdout behind the minted DOI.
10. Hard-conditional on the Vol 17 **C1+C2+C3+C4 bless**; a C1 failure voids the entire slate.
11. No seeding of 16/π or any constant; expectation filed before the look (§8).

---

## 11. Reproducibility

Toolchain pin (pysr 2.7.3, juliacall 0.9.36, Julia 1.11.9, SymbolicRegression.jl 2.7.2); baseline-function
hash; lake SHA-256; config SHA `bfee8061…0813`; per-stage hash-stamped receipts; the planted-control
recovery/false-accept receipt; both null-mode receipts. Everything released so others can confirm and
build — a reported best value with its anchor and its work in the open, in the spirit of the two published
H₀ camps themselves.

---

## 12. Sign-offs required before seal

- **Lyra (engine):** build the frozen Planck baseline, the per-`CID` residual + combination, the §5
  planted control, the §6 two-mode null (Option A primary), and the x₂ extractor; emit hash-stamped
  receipts; confirm the declaration/DOI gates block. *(R1 pre-review integrated — thank you, Lyra.)*
- **Mondy (referee):** rule on the §4 degeneracy handling, the offset-vs-shape split, the anchor
  declaration, and the terminal-outcome mapping.
- **Astra (independent, cross-family):** reproduce the §6 null from the text alone — `CID` unit,
  within-`IDSURVEY` stratum permutation, generalized R²_C — and rule on the split leakage guard, the
  sample cuts, and the pinned §5 numbers.

On a clean sign-off: seal, mint the AM-V18-02 DOI, flip the declaration flag, pull Pantheon+ once, score
once. Not before.

---

*Pre-registration drafted before any Pantheon+ datum is pulled. Baseline frozen, search space frozen,
anchor declared, null pre-accepted, expectation filed. Where it lands is where it lands — and because
every gate is shown, anyone can check it and reach further with better tools. That was always the point.*
