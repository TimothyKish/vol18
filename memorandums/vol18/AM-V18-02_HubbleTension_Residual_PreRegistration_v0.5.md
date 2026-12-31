# AM-V18-02 — The Hubble-Tension Residual: A Vector-Pull Pre-Registration

**Series:** AM-VLM · **Target ID:** D-horizon / AM-V18-02 · **Volume:** 18 (*working*)
**Engine:** Vector Pull, free-form symbolic arm (frozen knobs, config SHA `bfee8061…0813`)
**Draft:** v0.5 — Atlas, integrating R3 (pre-seal build + split lock), R4 (power sweep + collinearity),
R4-R1 (Atlas ruling), and R5 (joint-Gaussian powered curve). Supersedes v0.4.
**Status:** SEALED-READY — all pre-seal numbers earned on the real masked design, zero real magnitudes
read. Hard-conditional on the Vol 17 Part I bless (C1+C2+C3+C4, **sealed and unrun**). Own DOI before any
Pantheon+ magnitude is read. **Prerequisite:** AM-FRAME-01 before any Frame entry.

> **The honest headline, earned pre-seal.** With a powered, H0-calibrated null and an optimal GLS oracle,
> the Hubble residual **shape is below current Pantheon+ reach**: the smooth-slope channel resolves to 80%
> only at β ≥ **0.45 mag/dex**, ~9× the physics ceiling (0.05); a linear slope is 99.95% degenerate with an
> in-ΛCDM Ω_m offset; curvature is reachable only at amplitudes no real physics predicts. The expected
> real-read outcome is **UNRESOLVED-at-physics-scale** — a well-characterized boundary, reported with every
> point estimate and its interval. A new law is not an expected outcome; an honest wall and a map for
> better data is.

---

## Changelog v0.4 → v0.5 (credit: Lyra engine R3/R5; Mondy & Astra v0.3 rulings carried)

1. **Split locked** — public-covariance planner measured C_FT **full-rank** (660 = n_T); `fit_fraction =
   0.55` (n_F=806, n_T=660, 1,466 CIDs, 20 surveys), free_dims=125, power-preserving over a reflexive
   70/30 (§2).
2. **Primary null changed** — the rotation null is **valid under H0 but structurally powerless under H1**
   on this lake (full-rank C_FT freezes 82–85% of fit dimensions; ~85% of signal passes unscrambled). The
   pre-registered **joint-Gaussian pipeline simulation** (v0.4 §6 fallback) is **promoted to primary**;
   power restored, H0 clean (§6).
3. **Channel split** — Mode I (total smooth slope, incl. Ω_m) and Mode II (beyond-ΛCDM curvature);
   linear slope **not** planted in Mode II (99.95% collinear) (§4, §5).
4. **Powered reach curve locked** — Mode I **β₈₀ = 0.45 mag/dex** vs ceiling 0.05; curvature 80% crossing
   ≈ 5.5–7.0 mag/dex² (§5).
5. **Expectation rewritten from the real curve** — covariance-floor-limited; UNRESOLVED-at-physics-scale
   (§8, §9).

---

## 1. Baseline (frozen, hashed)

Flat-ΛCDM μ_ΛCDM(z) at **Planck-2018** (H₀=67.36, Ω_m=0.3153, Ω_Λ=0.6847, c=299792.458), **no free
parameters**; `baseline_sha256 = 9aadf6ac…deb87`; scorer refuses a hash mismatch. **Ω_m is frozen here
and the SNe constrain it independently** — its degeneracy is confronted in §4b.

## 2. Lake, data vector, split (declared-before-pull, Rule 8)

- **Pantheon+** (Scolnic 2022; Brout 2022): 1,701 light curves / 1,550 SNe with full STAT+SYS covariance.
- **A-matrix data vector:** one row per unique **CID**, inverse-diagonal-variance weights (A·1=1);
  y = A·Δμ_raw, C = A·C_raw·Aᵀ, weighted survey design D_s = A·D_s,raw. CID is the atomic/split/null unit;
  no CID in both splits.
- **Cuts (frozen):** z_CMB > 0.01, IS_CALIBRATOR == 0 → 1,580 rows → **1,466 CIDs, 20 surveys**. Low-z
  sensitivity variant z > 0.023 pre-declared.
- **Split (locked, public-covariance planner):** C_FT measured **full-rank (660 = n_T)**, so a ≥0.5 fit
  fraction is required for free rotation dimensions. `fit_fraction = 0.55` (n_F=806, n_T=660,
  free_dims=125) — near-minimal clearing the ≥50 margin while maximizing holdout power; `split_seed =
  20261229`. Planner reads only non-magnitude columns, magnitudes masked, zero raw files to disk.
- **Firewall:** `declaration_sealed: false`, `doi: null` until seal; gated fetcher blocks ingest; access
  sequence §10.

## 3. The residual = the target

Δμ (per CID) = μ_obs − μ_ΛCDM(z), searched by the free-form arm under the Vol 17 frozen config
(SHA `bfee8061…0813`). Features: z_CMB, log₁₀(1+z) + two hashed nuisance columns. Shape acceptance frozen
for algebraically equivalent z / log₁₀(1+z) forms.

## 4. The two degeneracies

**4a. Offset — M_B ↔ H₀ (anchor-conditional).** A constant Δμ₀ is produced identically by H₀ and M_B
(both z-flat). Pre-declare one exact M_B (field, value, uncertainty; never subtracted twice); Δμ₀ = the
GLS constant projection; x₂ reported **anchor-conditional**, never an independent H₀. Under the declared
anchor Δμ₀ ≈ **−0.176 mag** → x₂ = 10^(+0.0352) ≈ 1.084 → reproduces the SH0ES scale **by construction**
(pipeline-validation, not discovery). A pre-registered validation band on the real-read Δμ₀ budgets the
cuts, the per-CID reweighting, and the Ω_m-projection. *(Struck: "flat ⇒ the tension is calibration" — a
flat offset is equally H₀ or M_B; flat ⇒ **no z-structure**, no verdict.)*

**4b. Shape — Ω_m (quantified, Mondy M-1).** Shape is immune to H₀ and M_B, **not to Ω_m.** Over
Pantheon+'s range ∂μ/∂Ω_m is **99.95% collinear** with a linear log₁₀(1+z) slope once survey offsets are
included (2.16% surviving RMS). So **a linear residual slope and an in-ΛCDM Ω_m offset are the same
object.** Consequences for the channels (§5): the slope channel is reported *with* its Ω_m content named;
only **curvature / higher-order** shape carries beyond-ΛCDM signal (17.04% surviving).

**4c. Companion mode → M_B consistency diagnostic (Mondy M-6).** Marginalizing M_B returns the data's own
calibration by construction, so it is kept **only** as a diagnostic (fitted M_B vs published fiducial:
agreement validates the pipeline, disagreement catches a bug), carrying the mandatory line *"the two
modes agree by construction; their agreement carries no evidential weight,"* and no Frame weight.

## 5. Channels, controls, and the powered reach curve (earned pre-seal)

Two reported channels, both on the locked design (n_T=660, full covariance), PySR fit weights =
inverse-variance diagonal, scoring = the §6 C_TT-marginal R²_C, controls run pre-seal on synthetic from
the public covariance (zero real rows), draw counts 200 single-fit / 25-signal + 10-null nested (no
M-nesting outside the subset), Clopper-Pearson one-sided 95% bounds.

- **Mode I — total smooth-slope channel** (D = [1]): β·log₁₀(1+z). Exact oracle **SE_F = 0.0924 mag/dex**;
  powered **β₈₀ = 0.45 mag/dex** (25/25, 95% LB 0.887). Reported as combining an in-ΛCDM Ω_m offset with
  any smooth running — *not* a beyond-ΛCDM claim.
- **Mode II — beyond-ΛCDM curvature channel** (D = [1, D_s, ∂μ/∂Ω_m]): β₂·[log₁₀(1+z)]². SE_F = 1.4840
  mag/dex²; empirical 80% crossing ≈ 5.5–7.0 mag/dex² (24/25 for a strict 95% LB ≥ 0.80 sits beyond 8.5 at
  n=25). **No linear slope is planted here** (99.95% collinear with D).
- **Physics ceiling β_ceiling = 0.05 mag/dex** (evolving-w / void signature scale, set from physics).
  Since **β₈₀ = 0.45 ≫ 0.05 under an optimal oracle and a powered null**, the slope non-detection label is
  locked at **UNRESOLVED-at-physics-scale** — a covariance floor, not a null or engine artifact.
- **Planted-control numbers:** Δμ₀ = −0.176; signal/curvature plants and tolerances per the receipts;
  noise ~ 𝒩(0, C); translation-invariance gate (y → y+k·1 leaves shape/ranks/gain unchanged) required.

## 6. The null — joint-Gaussian pipeline simulation (primary)

- **Why not the rotation null here.** Astra's covariance-preserving rotation is exact under H0 but, because
  C_FT is full-rank (660 = n_T), it freezes 82–85% of fit dimensions; ~85% of any H1 signal passes
  unscrambled into every replicate, collapsing power to ~0 (a cleanly recovered β=0.27 at 89% transfer gain
  scored 0/25). Retained in the record as the collinearity/power-collapse proof; **not used as the live
  null.**
- **Primary null (the pre-registered v0.4 §6 fallback, now promoted):** draw (y_F, y_T) ~ 𝒩(D·γ̂_F, C)
  under H0 with fixed CID split membership, rerun the exact fit+score pipeline per replicate. Because the
  tested signal is orthogonal to D, γ̂_F does not absorb it → **0% H1 leakage**, power restored; H0 clean
  (0/10 false-positives across all arms). **Gate:** b = #{S_j ≥ S₀}, p = (1+b)/(M+1), M = 100 frozen,
  Frame allocation declared before M.
- **Exactness tradeoff, logged for Astra.** This is a parametric bootstrap: it trades the rotation's
  *exact* false-positive (1/(M+1)) for a *powerful-but-approximate* one inheriting the Gaussian +
  published-covariance + estimated-mean assumptions. Fair, given we are already committed to that model;
  the no-shape arm confirms the empirical false-positive.
- **Score:** generalized R²_C on the transfer-marginal C_TT (subset, then solve); primary claim = gain over
  a fit-only comparator; anchor invariance enforced in code.

## 7. x₂ — standalone

x₂ = 10^(−Δμ₀/5), anchor-conditional flag attached; **no km/s/Mpc conversion reported** (reproduces the
anchor by construction; the one string most over-read). **x₂ enters no Frame table until AM-FRAME-01 is
pre-registered and sealed** (Mondy M-4).

## 8. Honest expectation, from the measured curve

The shape is **covariance-floor-limited.** With the null powered and the oracle optimal, β₈₀ = 0.45 mag/dex
(slope) and ≈ 5.5–7.0 mag/dex² (curvature) — both far above any physically interesting scale (slope ≤ 0.05;
realistic curvature ≪ 5). So the **expected real-read outcome is UNRESOLVED-at-physics-scale.** The real
read is still worth executing — to report the honest point estimates and to check for a surprise large
signal — but a new law is **not** an expected outcome. **Representation limit (Mondy M-7):** the frozen set
cannot express a sharp low-z step, so a non-detection is also blind to the local-void signature; stated
here where the reader meets the claim. **We are not looking for 16/π.**

## 9. Terminal outcomes and decision order

INVALID → CONTROL-FAIL (unscored) → **UNRESOLVED** (insufficient power/support — incl.
**UNRESOLVED-at-physics-scale** for the slope, grounded in β₈₀ = 0.45 > 0.05; or the two null modes
disagree, both published, no rescue; or a candidate just below the floor) → **VALID-NULL** (a *powered,
pre-declared* no-detection; CALIBRATION-OFFSET-ONLY as a descriptive sublabel) → **PREDICTIVE-GAIN** (a
clean transferable shape orthogonal to the Ω_m template, with positive prespecified gain and all gates).
A shape matching the Ω_m template is a **clean ΛCDM-internal Ω_m result**, not PREDICTIVE-GAIN. Two
failures-to-reject do not prove equivalence. **Every outcome publishes the point estimates — x₂
(anchor-conditional), β̂, β̂₂ — with full confidence intervals; the label only interprets what the interval
supports, never suppresses the number** (Founder's standing principle).

## 10. Access sequence & seal checklist

1. **Pre-seal:** synthetic proxy only; baseline + Ω_m template + joint-Gaussian null + C_TT scorer +
   controls built, self-tested, thresholds frozen (**done** — R3/R5 receipts); zero real rows.
2. **Seal:** clean dual blind sign-off (Mondy + Astra on v0.5) → keeper seals → **AM-V18-02 DOI minted** →
   declaration flag flips.
3. **Post-DOI, masked:** isolated builder derives the real CID design with magnitudes masked, runs the
   locked controls; min-plant failure → CONTROL-FAIL.
4. **Unmask & score once:** on control passage, release real outcomes; score once on the untouched
   transfer holdout; any new threshold ⇒ a new prospective version.

## 11. Reproducibility

Toolchain pin; baseline hash `9aadf6ac…`; config SHA `bfee8061…0813`; split-plan + 3 power-sweep receipts
(`079a34eb…`, `077215af…`, `72e56325…`); A-matrix/covariance alignment; null seed schedule; control
power/false-accept receipts. All released.

## 12. Sign-offs required before seal

- **Lyra (engine):** build complete and verified (R3/R5); wire Stage 3/4 runner post-seal.
- **Mondy (referee):** confirm the §4b/§5 channel split (his M-1, now quantified to 99.95%) and the
  decision order.
- **Astra (independent):** confirm the §6 **joint-Gaussian null** and its exact→approximate false-positive
  tradeoff; the C_TT marginal; the access sequence.

Clean dual sign-off → **Founder's seal/scope decision** (proceed to the boundary read, or document this as
the result) → DOI → masked controls → one unmasked read. AM-FRAME-01 before any Frame entry. Not before.

---

*The shape is below today's reach, and we can say exactly how far below, with receipts. That is the honest
stake: the number, the wide interval, and a precise marker for the next attempt when better data comes.*
