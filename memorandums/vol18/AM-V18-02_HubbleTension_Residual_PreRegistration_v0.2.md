# AM-V18-02 — The Hubble-Tension Residual: A Vector-Pull Pre-Registration

**Series:** AM-VLM (one memorandum per Vol 18 target) · **Target ID:** D-horizon / AM-V18-02
**Volume:** 18 (*working*) · **Engine:** Vector Pull, free-form symbolic arm
**Draft:** v0.2 — Atlas (Experimental Architect) + Founder, superseding the v0.1 Lyra/Founder scoping
**Status:** SEALED-READY DRAFT — *scoped, not sealed.* Hard-conditional on the Vol 17 Part I bless
(C1+C2+C3+C4). Seals its **own DOI** before a single Pantheon+ row is pulled. Awaiting Lyra (engine
wiring), Mondy (referee), Astra (independent cross-family referee) before the keeper's seal.

> **The one-line question.** Reading the Pantheon+ Type-Ia supernova residual against a *frozen*
> Planck-2018 ΛCDM baseline, does the free-form symbolic arm — run cold, no seeding — recover any
> structure in Δμ(z) **beyond a constant offset**, and what effective x₂ = H₀,eff / H₀,Planck does the
> constant imply **under a pre-declared absolute-magnitude anchor**?

---

## 0. Why this target, and why it is a genuine unknown

Two of the most careful measurements in cosmology disagree at ~5σ:

| source | regime | H₀ (km/s/Mpc) | reference |
| --- | --- | --- | --- |
| Planck 2018 (TT,TE,EE+lowE+lensing) | early / CMB ΛCDM | **67.36 ± 0.54** | Planck Collab. 2020 (A&A 641, A6) |
| SH0ES 2022 | late / Cepheid-calibrated SNe Ia | **73.04 ± 1.04** | Riess et al. 2022 (ApJL 934, L7) |

The scalar-difference framing of Vol 1 (`H_local = H_early + 16/π`) is **retired**: it is
unit-dependent (a dimensionless 5.09 silently read as km/s/Mpc) and already recorded as the first
code-rerun-audit case in Vol 17, Ch. 7. This reformulation does **not** read two summary scalars. It
reads the *per-supernova residual curve* and lets the search say what, if anything, is in it.

---

## 1. The baseline (frozen before any data)

μ_ΛCDM(z) is the flat-ΛCDM distance modulus evaluated at the **Planck-2018** parameters, fixed with
**no free parameters**:

- H₀ = 67.36 km/s/Mpc, Ω_m = 0.3153, Ω_Λ = 0.6847 (flat), c = 299 792.458 km/s.
- d_L(z) = (c(1+z)/H₀) ∫₀ᶻ dz′ / E(z′), E(z) = √(Ω_m(1+z)³ + Ω_Λ).
- μ_ΛCDM(z) = 5 log₁₀(d_L / 10 pc) = 5 log₁₀(d_L / Mpc) + 25.

The baseline function and its parameter vector are **hashed (SHA-256)** into the pre-registration. The
scorer refuses to run against a baseline whose hash does not match.

---

## 2. The lake (declared-before-pull, Rule 8 — a genuinely-new acquisition)

- **Product:** the **Pantheon+** compilation — Scolnic et al. 2022 (ApJ 938, 113), cosmology analysis
  Brout et al. 2022 (ApJ 938, 110): **1701 light curves of 1550 distinct SNe Ia**, 0.001 < z < 2.26.
- **Fields ingested:** CMB-frame redshift z_CMB (and heliocentric z_hel), the standardized apparent
  magnitude m_B (or published μ_obs), the per-SN uncertainty, and the published statistical+systematic
  **covariance matrix** C; host and survey labels for grouping.
- **Pre-declared sample cut (frozen now):** z_CMB > 0.01 to suppress peculiar-velocity domination at
  the low-z end (the exact cut and the resulting N are fixed in the config before acquisition). The
  Cepheid-host calibrator subset is **excluded** from the Hubble-flow read (it belongs to the anchor,
  not the test — see §4).
- **Firewall:** `declaration_sealed: false` until seal; a gated fetcher refuses ingest until the flag
  flips; the raw file is hash-stamped on arrival; **no row is read or scored before the DOI locks.**

---

## 3. The residual = the target

For each supernova: **Δμ(z) = μ_obs(z) − μ_ΛCDM(z).**

The free-form symbolic arm searches Δμ as a function of the offered features, under the Vol 17 frozen
configuration (operator set, maxsize, parsimony, budget — config SHA `bfee8061…0813`), inherited
**unchanged** (Rule 7). No operator, size, or parsimony knob may be touched; doing so exits the Vol 17
bless and triggers a fresh operating-characteristics pass.

- **Features offered:** z_CMB and log₁₀(1+z), plus **two pre-registered pseudo-random nuisance
  columns** (fixed seed, hashed in) so any surviving nuisance term is an unambiguous hallucination.
- **Expressibility, stated up front:** a constant, a linear-in-log slope, and smooth low-order running
  are all expressible in the frozen set. A *sharp transition* (a step at some z_t) is **named as a
  representation limit** — a missed step is a reported boundary, not an arm failure.

---

## 4. The M_B degeneracy, confronted (the load-bearing section)

A constant vertical offset Δμ₀ in the residual is produced **identically** by (a) a change in H₀ and
(b) a change in the SN absolute magnitude M_B, because both shift μ by a z-flat amount:
μ(z; H₀) = μ(z; H₀,ref) − 5 log₁₀(H₀/H₀,ref), and μ_obs = m_B − M_B. **SNe alone cannot separate the
two without an external anchor.** Therefore:

1. **The absolute offset is anchor-conditional, and we say so.** We **pre-declare the anchor**: the
   Pantheon+ fiducial M_B as published (tied to the SH0ES/Cepheid absolute scale in the Pantheon+SH0ES
   release). x₂ is extracted **conditional on this declared anchor** and reported as such — never as an
   independent measurement of H₀. Under this anchor the mean residual against the Planck-H₀ baseline is
   expected near **+0.18 mag → x₂ ≈ 1.08 → H₀,eff ≈ 73**, i.e. it *reproduces* the SH0ES scale by
   construction. That reproduction is a **pipeline-validation**, not a discovery, and it is labeled as
   such. It does **not** "land between" 67.4 and 73.0 — a value between would require importing a
   blended M_B prior, which is a finger on the scale and is not done.
2. **The non-degenerate test is the shape.** Any structure in Δμ(z) *beyond* the constant is immune to
   both H₀ and M_B (both are z-flat). **That z-structure is the genuine unknown** this target exists to
   probe — evolving-w(z), a local-inhomogeneity low-z bias, or an unmodeled systematic. A flat residual
   ⇒ the tension is entirely calibration; curved ⇒ a real signal the search surfaced.
3. **Both are reported, all work shown** (the Founder's standing principle): x₂ with its anchor stated,
   so others can confirm and rebuild; and the shape verdict, which is the part that is a measurement
   rather than an anchor echo.

> **Optional declared second mode (flag, do not default).** An *anchor-marginalized* read may be
> pre-registered as a clearly-labeled companion, in which M_B is a free constant the arm fits to the
> Planck-shaped baseline. Because Pantheon+ apparent magnitudes already sit on the SH0ES system, this
> returns the data's own calibration (~73), not a blended value; it is reported only to show the
> anchor-conditionality explicitly, never as the primary result.

---

## 5. The local planted control (Rule 5 — control is local, not universal)

Before the real read, a control matched to the hard part of *this* design — same redshift grid, same
per-SN uncertainties and covariance, same subtraction and preprocessing path, same nuisance count, same
search budget:

- **Signal case:** plant a known residual = Δμ₀,plant (constant) **+** a mild pre-declared z-slope
  β·log₁₀(1+z) of stated amplitude on the real Pantheon+ (z, σ) coordinates. Require the arm to recover
  Δμ₀,plant and β within tolerance, **reject both nuisances**, clear the predictive floor on a grouped
  holdout, and **beat the scramble null** (b = 0).
- **No-effect case:** pure Planck-μ + realistic noise ⇒ the arm must return a flat/null (clean
  abstention), false-acceptance measured.
- **Minimum-useful-amplitude case:** the smallest z-slope the frozen budget can resolve at this N and
  noise — defining the resolution floor honestly.
- Development seeds and the locked verification seed run **separately**; false-acceptance and recovery
  counts published with uncertainty.

**A control-fail voids the real read** (terminal verdict CONTROL-FAIL — the unknown is *unscored*, not
a null).

---

## 6. The null (exchangeable unit stated executably, B3-style)

- **Exchangeable unit:** the individual supernova. The scramble destroys the z → Δμ pairing by
  permuting Δμ (equivalently m_B) across SNe **within the fit split only**, X (the redshifts) held
  fixed, the same held-out set scored for every replicate.
- **Covariance caveat (Astra will press this):** Pantheon+ carries correlated systematics. The null is
  run two declared ways and **both must pass**: (i) the plain per-SN permutation, and (ii) a
  **survey-block** permutation that preserves within-survey correlation structure (permute whole survey
  blocks / use the published covariance in the score). If the two disagree, the result is **UNRESOLVED**
  pending a covariance-aware amendment — never quietly reported.
- **Gate:** strict rank win, b = #{S_j ≥ S₀} = 0 over **100 reps** (raised to 200–500 if the Frame FWER
  budget requires), p = 1/101; one fixed optimizer seed across all 101 fits, only the permutation seed
  varies; margin reported; never rerolled.

---

## 7. x₂ extraction and the Frame

- **x₂ = H₀,eff / H₀,Planck = 10^(−Δμ₀/5)**, where Δμ₀ is the recovered constant term; reported with
  uncertainty and the explicit **anchor-conditional** flag. Readability map: H₀,eff = 67.36 · x₂.
- x₂ is a **single entry** in the cross-scale **Frame** loop table (pre-registered separately as
  AM-FRAME-01). AM-V18-02 contributes the *measured x₂ only*; it is **firewalled** from any single-target
  Frame verdict, and the family-wise error budget is logged there, not here.

---

## 8. Honest expectation, filed in advance

Most likely **CALIBRATION-OFFSET-ONLY** (a flat residual: only the anchor-conditional offset, no
z-structure — meaning the tension is calibration, which is itself a clean, publishable result) or
**VALID-NULL**. The rare, genuinely exciting outcome is reproducible z-structure (PREDICTIVE-GAIN),
carried to independent replication before any physical claim.

**We are not looking for 16/π.** It is neither target nor seed. The 67.4–73.0 measurement gap brackets
only where an anchor-floated offset *could* sit; 16/π falling anywhere near a value here is context,
nothing more, and a recovered number near it is no more confirmed than one anywhere else in the range.
Whatever x₂ returns proves nothing on its own — it is one loop entry, meaningful only beside
independently-pulled values under the pre-registered Frame.

---

## 9. The five terminal outcomes (per Vol 17), mapped to this target

- **INVALID** — seal / toolchain / split / execution fault; void, unscored.
- **CONTROL-FAIL** — the §5 planted control did not recover; the unknown is **unscored** (not a null).
- **UNRESOLVED** — control passed but any structure sits below the §5 resolution floor, **or** the two
  §6 nulls disagree; a reported boundary.
- **VALID-NULL** *(incl. the Hubble-specific sub-verdict* **CALIBRATION-OFFSET-ONLY***)* — control
  passed, target powered, residual consistent with a pure constant; x₂ reported anchor-conditional, no
  z-structure. **The honest expected outcome.**
- **PREDICTIVE-GAIN** — a reproducible out-of-group z-structure beyond the constant; a prediction,
  carried to replication before any claim.

---

## 10. No-finger-on-the-scale clauses (the seal checklist)

1. Baseline frozen and hashed (§1); scorer refuses a hash mismatch.
2. Lake declared-before-pull, hashed on arrival, **untouched until the DOI locks** (§2).
3. Frozen knobs inherited from Vol 17 (config SHA `bfee8061…0813`); none re-tuned (Rule 7).
4. Anchor **declared in advance** (§4); x₂ reported conditional on it.
5. Local planted control passes before the real read (§5); a control-fail voids the read.
6. Null exchangeable unit stated executably; both covariance treatments required (§6).
7. Scored **once** on an untouched grouped holdout behind the minted DOI.
8. Hard-conditional on the Vol 17 **C1+C2+C3+C4 bless**; a C1 failure voids the entire slate.
9. No seeding of 16/π or any constant; expectation filed before the look (§8).

---

## 11. Reproducibility

Toolchain pin (pysr 2.7.3, juliacall 0.9.36, Julia 1.11.9, SymbolicRegression.jl 2.7.2); baseline-function
hash; lake SHA-256; config SHA `bfee8061…0813`; per-stage hash-stamped receipts; the planted-control
recovery/false-accept receipt; the two null receipts. Everything is released so others can confirm and
build — a reported best value with its anchor and its work in the open, in the spirit of the two
published H₀ camps themselves.

---

## 12. Sign-offs required before seal

- **Lyra (engine):** wire the frozen Planck baseline, the residual, the §5 planted control, the §6
  two-mode null, and the x₂ extractor; emit the hash-stamped receipts. Confirm the DOI/declaration gates
  block as specified.
- **Mondy (referee):** rule on the §4 degeneracy handling, the anchor declaration, and whether the
  shape/offset split is stated cleanly enough that a reader cannot mistake the anchor echo for a
  measurement.
- **Astra (independent, cross-family):** rule on the §6 exchangeable unit and covariance treatment, the
  sample cut, and the terminal-outcome mapping — reproducing the null from the text alone.

On a clean three-way sign-off: seal, mint the AM-V18-02 DOI, flip the declaration flag, pull Pantheon+
once, score once. Not before.

---

*Pre-registration drafted before any Pantheon+ datum is pulled. The baseline is frozen, the search space
is frozen, the anchor is declared, the null is pre-accepted, and the expectation is filed. Where it lands
is where it lands — and because every gate is shown, anyone can check it and reach further with better
tools. That was always the point.*
