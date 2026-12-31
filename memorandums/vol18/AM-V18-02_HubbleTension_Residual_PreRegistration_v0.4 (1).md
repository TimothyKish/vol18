# AM-V18-02 — The Hubble-Tension Residual: A Vector-Pull Pre-Registration

**Series:** AM-VLM · **Target ID:** D-horizon / AM-V18-02 · **Volume:** 18 (*working*)
**Engine:** Vector Pull, free-form symbolic arm (frozen knobs, config SHA `bfee8061…0813`)
**Draft:** v0.4 — Atlas, integrating **AM-V18-02-R2-R1** (both blind rulings: Mondy + Astra), superseding
v0.3.
**Status:** SEALED-READY DRAFT — *scoped, not sealed.* Hard-conditional on the Vol 17 Part I bless
(C1+C2+C3+C4, **sealed and unrun**). Seals its **own DOI** before any Pantheon+ row is read.
**Prerequisite:** AM-FRAME-01 must be pre-registered before x₂ enters any Frame table.

> **The question.** Reading the Pantheon+ Type-Ia residual against a frozen Planck-2018 ΛCDM baseline,
> does the free-form symbolic arm — cold, unforced — recover z-shape **beyond a constant offset and
> beyond an in-ΛCDM Ω_m offset**? The constant is anchor-conditional and carries no H₀ verdict; the
> shape, orthogonal to the allowed baseline, is the genuine unknown.

---

## Changelog v0.3 → v0.4 (credit: Mondy & Astra, blind)

1. **§6 null fully replaced** — permutation (Option A *and* B) withdrawn as statistically invalid on a
   dense covariance; **Astra's covariance-preserving rotation** adopted (BLOCK).
2. **§4 Ω_m degeneracy added** — the shape channel's own degeneracy; Ω_m template enters the design basis
   (Mondy M-1). The two fixes marry: the rotation scrambles shape orthogonal to {constant, survey, Ω_m}.
3. **§5 power earned, ceiling declared** — physical β-ceiling → UNRESOLVED if unmet; Astra's power spec
   (Mondy M-2 / Astra §3).
4. **§7 no H₀,eff number; x₂ standalone** until AM-FRAME-01 sealed (Mondy M-3, M-4).
5. **§4 pipeline-validation band + GLS-defined Δμ₀; "flat ⇒ calibration" struck** (Mondy M-5 / Astra §4).
6. **§4 companion mode → M_B consistency diagnostic, no evidential weight** (Mondy M-6).
7. **§8 representation-limit (void/step) elevated to the honest expectation** (Mondy M-7).
8. **§2 A-matrix data vector, CID freezes, low-z sensitivity variant** (Astra §2).
9. **§3/§5 C_TT-marginal score, fit-only comparator, translation-invariance gate, two-stage masked
   access** (Astra §3).
10. **§9 decision order sharpened** (Astra §9; Mondy's pre-registered-amendment rule).

---

## 1. The baseline (frozen before any data)

μ_ΛCDM(z) at **Planck-2018** parameters, **no free parameters**: H₀ = 67.36, Ω_m = 0.3153,
Ω_Λ = 0.6847 (flat), c = 299 792.458 km/s; d_L(z) = (c(1+z)/H₀)∫₀ᶻdz′/E(z′),
E(z) = √(Ω_m(1+z)³+Ω_Λ); μ = 5 log₁₀(d_L/Mpc) + 25. Baseline function + parameter vector **hashed**;
scorer refuses a mismatch.

**Ω_m is frozen here, and the SNe constrain it independently** (SN-only fits prefer ~0.33–0.35). That
mismatch is confronted in §4 — it is the shape channel's degeneracy.

---

## 2. The lake and the data vector (declared-before-pull, Rule 8)

- **Product:** **Pantheon+** — Scolnic et al. 2022 (ApJ 938, 113); Brout et al. 2022 (ApJ 938, 110):
  1,701 light curves of 1,550 distinct SNe Ia, 0.001 < z < 2.26, with the published **STAT+SYS
  covariance** C_raw.
- **One data vector (A-matrix, Astra §2).** Build **A**: one row per retained **CID**, normalized
  inverse-diagonal-variance weights over that CID's light curves (verify **A·1 = 1**). Then
  **y = A·Δμ_raw**, **C = A·C_raw·Aᵀ**, and the survey design **D_s = A·(raw survey-indicator matrix)**
  — so a multi-survey CID carries *weighted survey membership* rather than a nonexistent unique
  `IDSURVEY`. Verify dimensions, positive-definiteness, index alignment. Use 1/C_ii for the PySR fit
  weights.
- **Leakage guard:** CID is the atomic unit; **no CID in both fit and transfer.** 1,701 − 1,550 = 151
  excess light curves ≠ 151 duplicate objects — grouping is by *verified unique object*, combination
  alone is not sufficient.
- **Frozen before acquisition (Astra §2):** data release; exact magnitude/modulus field + units;
  covariance index order; ID normalization; flag handling; redshift reconciliation; missing-data +
  exclusion order; split fraction, grouping algorithm + salt; minimum transfer support per survey.
  z_hel is given a frozen role (expansion redshift for the integral vs observer-frame prefactor vs
  peculiar-velocity correction; whether C already includes it). Resulting **N is a deterministic count
  from frozen rules** — recorded, never tuned to a target.
- **Cuts:** primary `z_CMB > 0.01` and `IS_CALIBRATOR == 0`; **pre-declared low-z sensitivity variant
  `z > 0.023`** + a survey/selection stress test (a sensitivity-dependent result is UNRESOLVED for a
  cosmological reading).
- **Firewall:** `declaration_sealed: false` until seal; gated fetcher blocks ingest; raw file
  hash-stamped on arrival; **no row read or scored before the DOI locks** (access sequence in §10).

*Stale-engine note: items already fixed in Lyra's config are confirmed against it, not re-litigated.*

---

## 3. The residual = the target

**Δμ (per CID) = μ_obs − μ_ΛCDM(z)**, searched by the free-form symbolic arm under the Vol 17 frozen
config (knobs unchanged, Rule 7). Features: z_CMB and log₁₀(1+z) + **two hashed nuisance columns**.
Shape acceptance is **frozen for algebraically equivalent forms** of z / log₁₀(1+z) (one redshift
coordinate, not two).

---

## 4. The two degeneracies, confronted

**4a. The offset channel — M_B ↔ H₀ (anchor-conditional).** A constant Δμ₀ is produced identically by
H₀ and by M_B (both z-flat), so SNe alone cannot separate them. We **pre-declare one exact M_B** (field,
value, uncertainty — never subtracted twice) and report **x₂ conditional on it**, never as an independent
H₀. **Δμ₀ is defined as the GLS constant projection** on the named sample (not an expression-spelling
artifact). Under the declared anchor, Δμ₀ ≈ **−0.176 mag** (higher-H₀ data sits *below* a lower-H₀
baseline), which reproduces the SH0ES scale **by construction** — **pipeline-validation, not discovery.**
A pre-registered **validation band** on the real-read Δμ₀ is declared now, budgeting three effects: the
sample cuts, the per-CID inverse-variance reweighting, and the small Ω_m-mismatch projection onto the
constant. *(Struck from v0.3: "flat residual ⇒ the tension is calibration." A flat offset is equally H₀
or M_B — indistinguishable — so it carries no calibration verdict; flat ⇒ **no z-structure**, full stop.)*

**4b. The shape channel — Ω_m (the genuine test's own degeneracy, Mondy M-1).** Shape is immune to H₀ and
M_B, **but not to Ω_m.** A Planck-vs-SN Ω_m mismatch is a *pure shape* effect (offset ≈ 0; slope up to
~0.14 at Ω_m = 0.35, which exceeds β_plant). So the **first-order Ω_m template** ∂μ/∂Ω_m, evaluated over
the frozen z-grid, is pre-registered and **enters the design basis D** (§6). The search is thereby tested
for shape *beyond* an in-ΛCDM Ω_m offset; the Ω_m-offset amplitude itself is fit and reported separately
as a **clean ΛCDM-internal result** (not PREDICTIVE-GAIN — see §9).

**4c. Companion mode → M_B consistency diagnostic (Mondy M-6).** The anchor-marginalized read returns the
data's own calibration (~the fiducial) **by construction**, so a second route agreeing is one fact twice,
not robustness. It is kept **only** as a diagnostic: fit M_B freely and **compare to the published
fiducial** — agreement validates baseline/cuts/combination, disagreement catches a pipeline bug. Mandatory
line: **"the two modes agree by construction; their agreement carries no evidential weight,"** and it gets
no Frame weight.

---

## 5. The local planted controls (Rule 5), with earned power and a ceiling

Matched to this design (CID grid, per-CID covariance, subtraction/preprocessing, nuisance count, budget).
**PySR fit weights = inverse-variance diagonal (1/C_ii); scoring = the §6 C_TT-marginal R²_C.**

- **Signal case:** plant Δμ = Δμ₀,plant + β_plant·log₁₀(1+z), **Δμ₀,plant = −0.176, β_plant = 0.10**;
  noise drawn from the **full covariance 𝒩(0, C)**. Require recovery with the **right sign and a nonzero
  lower limit** (±0.02 alone would accept zero at β_min), nuisance rejection, a strict rotation-null win,
  and positive **gain over a fit-only comparator** (§6).
- **No-shape cases:** pure Planck-μ + 𝒩(0,C) noise **and a constant-only −0.176 case** (Astra) → clean
  abstention.
- **Minimum-useful amplitude + ceiling (Mondy M-2 / Astra §3):** β_min set from the evolving-w /
  local-void signature scale. **β_ceiling declared now;** if pre-seal calibration cannot resolve at or
  below β_ceiling, the terminal outcome is **UNRESOLVED, declared pre-seal — the read does not happen.**
  (β_plant = 0.10 is itself only ~1.4–2.4σ; the control sits near the floor by necessity, which is why
  the ceiling exists.)
- **Power spec (Astra §3):** ≈**200 locked draws/scenario**; one-sided **95% exact-binomial recovery
  lower bound ≥ 0.80** for each required plant; **false-shape upper bound ≤ 0.05** for each no-shape
  scenario. Independent development vs verification seed lists; nuisance seeds; fit fraction; exact M;
  numerical-failure policy — all pinned.
- **Confounders in the battery (Astra §2):** a survey-offset + redshift-dependent-selection/flow case,
  and the low-z sensitivity variant (z > 0.023).
- **Translation-invariance gate (Astra §3):** **y → y + k·1 must leave selected shape, ranks, and gain
  unchanged** — guarding against an intercept↔shape trade at finite complexity.

**Control-fail → CONTROL-FAIL, unknown unscored.**

---

## 6. The null — a covariance-preserving rotation (Astra's construction)

Permutation is **withdrawn** (invalid on correlated, heteroscedastic data). The null is an exact
rotation under the Gaussian-plus-covariance model.

- **Design basis D (fit block D_F):** **constant + survey offsets (from D_s) + the Ω_m template.** Mode I
  = constant only (all departures from a constant); Mode II = the full D (what remains after allowing
  survey offsets and an Ω_m offset). Columns fixed before outcomes.
- **Construction (per mode):** L = chol(C_FF); **B = L⁻¹[D_F, C_FT]**; **Q** = orthonormal basis of the
  orthogonal complement of span(B) (frozen numerical-rank threshold); draw an independent uniform
  orthogonal **R** on Q (Gaussian-QR, positive-diagonal convention); **O = I + Q(R−I)Qᵀ**; replicate
  **y′_F = L·O·L⁻¹·y_F**, **y_T held fixed and inaccessible to fitting.** O preserves C_FF, the mean
  (D_F), and C_FT — so the joint Gaussian law, including the conditional given the holdout, is invariant,
  while shape orthogonal to D is scrambled.
- **Guard:** **< 2 free dimensions in Q → UNRESOLVED before science scoring.** Fallback = a separately
  registered **full joint-Gaussian simulation** of fit+transfer with fixed split membership and the
  complete pipeline rerun. The null is chosen before seeing which wins.
- **Score (Astra §3):** generalized R²_C on the **transfer marginal** C_TT (subset C, *then* solve — not
  the TT block of the full inverse), with the primary claim being **gain over a fit-only comparator**
  (constant or survey baseline fitted on F, no transfer recalibration). Anchor invariance enforced in
  code (fit the nuisance baseline on F only, search its residuals, add it back for prediction; same for
  every replicate).
- **Gate:** **b = #{S_j ≥ S₀}**, **p = (1+b)/(M+1)**, ties counted against the real score; M frozen; at
  M = 100 a strict win gives 1/101; **the Frame allocation is declared before M is chosen.** One fixed
  optimizer seed across identity and every draw; all fit preprocessing repeated inside each replicate.

---

## 7. x₂ — reported standalone

**x₂ = H₀,eff / H₀,Planck = 10^(−Δμ₀/5)**, Δμ₀ the GLS constant (anchor-conditional flag attached). **No
km/s/Mpc conversion is reported** (it reproduces the declared anchor by construction and is the one string
most likely to be over-read). **x₂ is reported standalone and enters no Frame table until AM-FRAME-01 is
itself pre-registered and sealed** (Mondy M-4 — the only 16/π-adjacent leak; the search firewall is
sound).

---

## 8. Honest expectation, filed in advance

Most likely **CALIBRATION-OFFSET-ONLY** (no z-shape; the constant anchor-conditional and verdict-free) or
**VALID-NULL**. **Representation limit, stated where the reader meets the claim (Mondy M-7):** the frozen
set over {z, log₁₀(1+z)} at maxsize 12 **cannot express a sharp low-z step** — which is exactly the
local-void / inhomogeneity signature, a *leading* late-time account of the tension. So a VALID-NULL here
means **no smooth low-order z-structure**, while remaining blind to the step-like void form. The rare
exciting outcome is reproducible smooth z-structure *beyond the Ω_m template* (PREDICTIVE-GAIN), carried
to replication before any claim.

**We are not looking for 16/π** — neither target nor seed. Whatever x₂ returns proves nothing on its own.

---

## 9. Terminal outcomes and decision order (Astra §9; Mondy's amendment rule)

In order: **INVALID** (seal/toolchain/split/execution fault) → **CONTROL-FAIL** (a required local
control did not recover; unknown **unscored**) → **UNRESOLVED** (insufficient design support/power; or
< 2 rotation dimensions; or the two valid modes disagree — **both outcomes published, no rescue rerun**;
or a candidate just below the floor) → **VALID-NULL** (a *powered, pre-declared* no-detection region;
**CALIBRATION-OFFSET-ONLY** is its descriptive sublabel) → **PREDICTIVE-GAIN** (a clean transferable
shape, orthogonal to the Ω_m template, with positive prespecified gain over the fit-only comparator and
all rank/sensitivity gates).

- A recovered shape **matching the Ω_m template** in magnitude and form is a **clean ΛCDM-internal Ω_m
  result**, *not* PREDICTIVE-GAIN, unless distinguishable by a pre-stated criterion.
- Two failures-to-reject do **not** prove equivalence; an exclusion claim needs an actual effect bound.
- Any two-mode-disagreement amendment is **itself pre-registered and sealed before running**, or
  UNRESOLVED stands terminal (Mondy).

---

## 10. Access sequence & seal checklist (Astra §3 timing)

1. **Pre-seal:** synthetic proxy designs only; baseline + Ω_m template + null + scorer + controls built
   and self-tested; **science thresholds frozen**; zero real rows.
2. **Seal:** clean dual blind sign-off (Mondy + Astra) → keeper seals → **AM-V18-02 DOI minted** →
   declaration flag flips.
3. **Post-DOI, masked:** an **isolated builder derives the real CID design with magnitudes masked**
   (redshifts, grouping, covariance, survey membership known; Δμ values hidden), runs the **locked local
   controls**. Min-plant failure → CONTROL-FAIL, unknown unscored.
4. **Unmask & score once:** only on control passage are real outcomes released; the search scores **once**
   on the untouched transfer holdout. Any new threshold ⇒ a new prospective version.

Standing invariants: baseline/knobs frozen & hashed; CID grouping; anchor declared; Δμ₀ band declared;
rotation null with ≥2 dims; C_TT-marginal score; translation-invariance gate passed; hard-conditional on
the Vol 17 C1+C2+C3+C4 bless; no seeding; x₂ out of the Frame until AM-FRAME-01.

---

## 11. Reproducibility

Toolchain pin (pysr 2.7.3, juliacall 0.9.36, Julia 1.11.9, SymbolicRegression.jl 2.7.2); baseline hash;
lake SHA-256; config SHA `bfee8061…0813`; A-matrix + covariance alignment receipt; rotation-null seed
schedule; control power/false-accept receipts (with binomial bounds); both scoring receipts. All released
so others can confirm and build.

---

## 12. Sign-offs required before seal

- **Lyra (engine):** build `planck_baseline` + Ω_m template, the A-matrix combination, the
  **covariance-rotation null** (not Option A), the **C_TT-marginal** scorer, the control battery with the
  power spec and translation-invariance gate, and the two-stage masked access; receipts throughout.
  *(Shared core and C1–C4 untouched; this is config + target-scoped modules.)*
- **Mondy (referee), blind re-review:** the Ω_m channel + design basis; the pipeline-validation band; the
  decision order; that no reader can mistake the anchor echo for a measurement.
- **Astra (independent), blind re-review:** reproduce the **rotation null** from the text; the A-matrix /
  C_TT marginal; the power spec; the access sequence.

Clean dual sign-off → seal → DOI → masked controls → one unmasked read. **AM-FRAME-01 pre-registered
before any Frame entry.** Not before.

---

*Baseline frozen, search space frozen, both degeneracies confronted, null made covariance-exact, power
required before belief, and the whole thing shown. Where it lands is where it lands — and anyone can check
it. That was always the point.*
