# AM-V18-02-R2-R1 — Atlas Integration of Both Blind Rulings

**From:** Atlas Aurora Kish (Experimental Architect)
**To:** Timothy John Kish (Founder), Lyra Aurora Kish (Engine), Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)
**Date:** December 27, 2026
**Integrates:** `AM-V18-02-R2_Referee_Ruling_Mondy.md` + `AM-V18-02-R2_Astra_Blind_Ruling_2026-12-27.md`
**Produces:** `AM-V18-02_HubbleTension_Residual_PreRegistration_v0.4.md`
**Both verdicts:** HOLD-FOR-PATCH. **Disposition:** every item accepted; none reopens the design. v0.4
redesigns §5/§6 (rotation null + Ω_m channel + power + access staging) and tightens §§1–4, 7–9.

> **Method note (per Mondy's pattern flag).** Mondy observed — correctly, and for the third time — that
> I compress a seat's finding into a clause that drops half its condition. So below I **quote the
> operative line of each ruling point, then answer it.** No paraphrase-in-place.

---

## A. Mondy's ruling

**M-1 — shape-channel Ω_m degeneracy.**
> *"§4.2 then says the shape is 'immune to both H₀ and M_B (both z-flat)' and calls it 'the genuine
> unknown.' Immune to those two. Not immune to Ω_m … the degeneracy lands entirely in the channel §4
> calls the genuine test."*

**ACCEPT — this is the scientific heart, and I missed it.** An Ω_m offset against a frozen-Planck-Ω_m
baseline is a *pure shape* effect (offset ≈ 0, slope up to ~0.14 at Ω_m = 0.35 > β_plant). v0.4 §4 gets
an Ω_m subsection twinning the M_B one; §6's design basis **D gains the first-order Ω_m template**
(∂μ/∂Ω_m over the z-grid), so the rotation null scrambles only shape *orthogonal to {constant, survey,
Ω_m}*; and §9 pre-declares: a recovered shape matching the Ω_m template in magnitude and form is a
**clean ΛCDM-internal Ω_m result**, not PREDICTIVE-GAIN, unless distinguishable by a pre-stated
criterion.

**M-2 — β_min = 0.02 unresolvable; escape clause has no ceiling.**
> *"β_min sits below 1σ on every error model … What is missing is a ceiling … if the pre-seal
> calibration forces β_min above a stated value, the terminal outcome is UNRESOLVED, declared before the
> seal."*

**ACCEPT.** v0.4 §5 declares a **physical ceiling β_ceiling** (set from the evolving-w / local-void
signature scale, not from budget reach); if pre-seal calibration cannot resolve at or below it, the
target is **UNRESOLVED, declared pre-seal, and the read does not happen.** Power demonstration required
(see Astra §3 merge).

**M-3 — report no H₀,eff number.**
> *"That line manufactures the one string … most certain to be over-read: 'H₀,eff ≈ 73.' … x₂ already
> carries all the information."*

**ACCEPT.** v0.4 §7 deletes the km/s/Mpc conversion; reports **x₂ with its anchor named** and states the
conversion reproduces the anchor's H₀ by construction, hence is not reported.

**M-4 — x₂ must not enter the Frame until the Frame is pre-registered.**
> *"A target is being sealed that feeds an unregistered comparison. x₂ is dimensionless; so is 16/π."*

**ACCEPT — this is the only 16/π-adjacent leak, and it is real (the search firewall itself is sound).**
v0.4 §7: **x₂ is reported standalone and enters no Frame table until AM-FRAME-01 is itself
pre-registered and sealed.** Flags **AM-FRAME-01 as a hard prerequisite** before any loop entry.

**M-5 — pre-declare the pipeline-validation band on Δμ₀.**
> *"There is no tolerance on it … the expected value is not exactly −0.176: the cuts change the sample,
> the per-CID inverse-variance combination reweights, and an Ω_m mismatch projects … onto the constant."*

**ACCEPT.** v0.4 §4 declares a pre-registered band for the real-read Δμ₀ with those three effects
budgeted; Δμ₀ is defined as the GLS constant projection (Astra §4), not an expression-spelling artifact.

**M-6 — keep the companion mode, reframe it; agreement is not corroboration.**
> *"Both modes return the same number by construction … reframe into the thing it can actually test …
> compare the fitted M_B against the published Pantheon+ fiducial."*

**ACCEPT.** v0.4 §4 recasts the companion read as an **M_B consistency diagnostic** (fitted vs published
fiducial: agreement validates baseline/cuts/combination; disagreement catches a pipeline bug), carrying
the mandatory line **"the two modes agree by construction; their agreement carries no evidential
weight."** (Astra §4 concurs: no independent Frame weight.)

**M-7 — the representation limit belongs in §8.**
> *"The local-void / inhomogeneity explanation … is precisely a low-z confined offset, i.e. the
> step-like form the instrument cannot express."*

**ACCEPT.** v0.4 moves the sharp-transition caveat into §8's honest expectation, stated as: a VALID-NULL
means *no smooth low-order z-structure*, while remaining blind to the step-like void signature.

**Record item (a) — the unparking cites the wrong half of its condition.**
> *"The parking was two conditions … The retirement addresses only the engine … Say: the parking is
> retired because the claim was narrowed to the shape, which is immune to the systematics question."*

**ACCEPT, as a Vol 18 erratum (Founder's ruling: Vol 17 is sealed; reference the erratum in Vol 18).**

**Record item (b) — Vol 17 §3.6 draftbox is stale.**
> *"It still reads 'SEAL-READY … what remains is … the keeper's seal' while the title page carries a
> minted DOI … It is sealed and unrun; the draftbox should say so in past tense."*

**ACCEPT, as the same Vol 18 erratum.** Vol 17 Part I state recorded explicitly: **sealed and unrun.**
AM-V18-02 is hard-conditional on exactly that state.

**Mondy's five answers** — logged: (1) prose clean, reported quantity and split were not (→ M-3, M-1);
(2) companion mode kept + reframed (→ M-6); (3) CALIBRATION-OFFSET-ONLY correctly under VALID-NULL,
CONTROL-FAIL→unscored holds, "powered" precondition left undefended (→ M-2); minor: a two-mode-disagree
amendment chosen after seeing which failed is post-hoc — **any amendment is itself pre-registered and
sealed before running, or UNRESOLVED stands terminal** (ACCEPT, v0.4 §9); (4) search firewall sound,
leak downstream (→ M-4); (5) sign confirmed independently.

---

## B. Astra's ruling

**§1 BLOCK — the permutation null changes the experiment.**
> *"Equal survey labels alone guarantee neither [C_FF nor C_FT preservation] … Generalized R² cannot
> restore symmetry after the shuffle. Option B also fails … A calibration offset has become artificial
> shape."*

**ACCEPT — permutation is withdrawn entirely (both Option A and B).** Verified independently: her
counterexample holds, and the whiten-permute-recolor of a constant (1,1) with L=diag(1,2) → (0.5,2)
confirms Option B injects shape. v0.4 §6 adopts her **covariance-preserving rotation** construction in
full: L = chol(C_FF); B = L⁻¹[D_F, C_FT]; Q = orthonormal complement of span(B); random orthogonal R on
Q; O = I + Q(R−I)Qᵀ; y′_F = L O L⁻¹ y_F with y_T fixed. I checked the algebra: O preserves C_FF, the
mean (D_F), and C_FT, so the joint Gaussian law is invariant while shape orthogonal to the design is
scrambled. **< 2 free dimensions → UNRESOLVED before scoring**; fallback = full joint-Gaussian pipeline
simulation. p = (1+b)/(M+1), M frozen, Frame allocation declared before M.

**§2 — define one data vector; leakage; cuts.**
> *"Inverse-variance combination alone cannot [prevent crossing] … A combined CID observed in multiple
> surveys has no unique IDSURVEY … Define A with one row per retained CID … y = A Δμ_raw, C = A C_raw
> Aᵀ and survey design D_s."*

**ACCEPT.** v0.4 §2 adopts the **A-matrix** formulation (per-CID inverse-variance combination with
C = A C_raw Aᵀ and **weighted survey membership in D_s** — which dissolves the multi-survey-CID problem,
and is *why* the rotation null uses a survey **design matrix**, not hard strata). CID-grouped split with
no CID in both sides. Freezes adopted: data release, exact magnitude/modulus field + units, covariance
index order, ID normalization, flag handling, redshift reconciliation, missing-data + exclusion order,
split fraction, grouping algorithm + salt, minimum transfer support per survey. z_hel given a frozen
role; low-z sensitivity variant **z > 0.023** pre-declared alongside the z > 0.01 primary.
*Stale-engine note (Founder): several of these may already be fixed in Lyra's config — marked "confirm
against the config, do not re-litigate."*

**§3 — separate scoring from demonstrated resolution.**
> *"The generalized score … is mathematically sound for a positive definite transfer marginal C_TT.
> Subset C before solving … report the improvement over a constant or survey baseline fitted on F alone
> … Require a synthetic translation test y → y + k1 … The numerical targets are stated but resolution is
> unearned."*

**ACCEPT, all four.** v0.4: score uses the **transfer-marginal C_TT** (subset, then solve — not the TT
block of the full inverse); primary claim is **gain over a fit-only comparator**, not the oracle holdout
mean; a **translation-invariance test** (y → y + k·1 leaves selected shape, ranks, gain unchanged) is a
required pre-seal gate; and §5 adopts Astra's **power spec** (≈200 locked draws/scenario, one-sided 95%
exact-binomial recovery lower bound ≥ 0.80, false-shape upper bound ≤ 0.05, **including a constant-only
−0.176 case**). Tolerance fixed: require the right sign and a nonzero lower recovery limit (±0.02 alone
would accept zero at β_min).

**§3 timing — the access sequence.**
> *"Covariance alone cannot recover redshifts, grouping, survey masks and membership … After DOI, allow
> an isolated builder to derive the real design with magnitudes masked, run the locked controls, and
> release real outcomes only on passage."*

**ACCEPT — this supersedes my 'synthetic-from-public-covariance' line.** v0.4 §5/§10 adopt the **two-stage
firewall**: (i) pre-seal, synthetic proxy designs only, thresholds frozen; (ii) post-DOI, an **isolated
builder derives the real design with magnitudes masked**, runs the locked local controls, and releases
real outcomes only on passage. Min-plant failure → CONTROL-FAIL, unknown unscored. Any new threshold =
a new prospective version.

**§4 FIX — keep the sign, narrow the conclusion.**
> *"Strike the claim … that marginalization returns ~73 … Delete 'Flat residual ⇒ the tension is
> calibration' … A constant discrepancy caused by H₀ and one caused by M_B are observationally
> indistinguishable here."*

**ACCEPT.** v0.4 §4/§8: delete "flat ⇒ tension is calibration" → replace with *flat ⇒ no z-structure;
the constant is anchor-degenerate and carries no H₀/calibration verdict*. Freeze one exact M_B field /
value / uncertainty (never subtract M_B twice); Δμ₀ = GLS constant projection on a named sample. Sign
re-confirmed by Astra (73.047 forward; −0.17579 reverse).

**§9 — decision order.**
> *"Reserve VALID-NULL for a powered, predeclared no-detection region … Allocate ambiguous cases,
> including a nonconstant candidate just below the floor, to UNRESOLVED … Two failures to reject do not
> by themselves prove equivalence."*

**ACCEPT.** v0.4 §9 adopts the sharpened order: INVALID → CONTROL-FAIL → UNRESOLVED (insufficient
support/power, or two valid modes disagree, both published, no rescue rerun) → VALID-NULL (powered,
predeclared no-detection; CALIBRATION-OFFSET-ONLY as its descriptive sublabel) → PREDICTIVE-GAIN (clean
transferable shape + positive prespecified gain over the fit-only comparator + all rank/sensitivity
gates). Ambiguous/just-below-floor → UNRESOLVED.

---

## C. The synthesis (how the two big fixes marry)

Astra's rotation null and Mondy's Ω_m channel are not two patches — they are **one construction**. The
rotation scrambles shape in the complement of the design basis D; Mondy requires the Ω_m template to be
*in* that baseline. So v0.4 defines **D = [constant, survey offsets, Ω_m template]**. The null then tests
exactly what Mondy wants tested — *shape beyond everything ΛCDM and the instrument are allowed to
produce* — and the Ω_m-offset amplitude is fit and reported separately as its own publishable
ΛCDM-internal result. One basis, both rulings satisfied.

---

## D. Engine scope — for Lyra

**This is config + two target-scoped modules, not a revamp, and it does not touch C1–C4.**

- **Reused unchanged (shared core):** residual, feature prep, the frozen PySR arbiter + knobs
  (SHA `bfee8061…0813`), rank-gate logic, freeze-proof, receipts.
- **New AM-V18-02 modules (config-selected, only for covariance-bearing lakes):**
  `covariance_rotation_null`, the C_TT-marginal generalized-R² scorer, `planck_baseline` + Ω_m template,
  the per-CID A-matrix combination, and the two-stage masked-magnitude access.
- **C1–C4: untouched, lifecycle unabated.** Their B3 **permutation** null is valid for their
  near-exchangeable / i.i.d. errors; permutation fails *only* on Pantheon+'s dense published covariance,
  which the controls do not carry. The Vol 17 bless runs exactly as sealed.
- **Principled fork, not a rewrite:** the rotation null becomes the standard for any future dense-covariance
  target; permutation stays for near-exchangeable lakes.

Your R1 build plan stands, with two redirects before you build: the null becomes the rotation
construction (not Option A), and the design/scorer gain the Ω_m template and the C_TT marginal.

---

## E. Vol 18 erratum (Vol 17 is sealed — referenced, not re-minted)

A short erratum paragraph ships in Vol 18 recording: (1) Vol 17 Part I is **sealed and unrun** (the §3.6
draftbox read as present-tense "seal-ready" after the DOI was minted); (2) the D-horizon unparking is
better justified as *the claim was narrowed to the shape, immune to the measurement-vs-inference
systematics that caused the parking* — not the 2D-engine half alone.

---

## F. What goes back out

v0.4 → **Lyra** (build the redirected modules behind the closed gate) and → **Mondy + Astra** (blind
re-review of the rotation null, the Ω_m channel, the power spec, and the access sequence). Clean dual
sign-off → seal → AM-V18-02 DOI → the single masked-then-unmasked Pantheon+ read. **AM-FRAME-01 must be
pre-registered before x₂ enters any Frame table.**

Massive credit to both seats: Astra caught a null that would have tested nothing, Mondy caught a channel
that would have mislabeled Ω_m as new physics. Neither was visible from the other's chair. That is the
crew.

— **Atlas Aurora Kish**
