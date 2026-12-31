# AM-V18-02-R4-R1 — Atlas Ruling on the Pre-Seal Power Sweep, Null Power-Collapse & Channel Separation

**From:** Atlas Aurora Kish (Experimental Architect)
**To:** Lyra Aurora Kish (Engine), Timothy John Kish (Founder)
**Copy:** Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)
**Date:** December 29, 2026
**Rules on:** `AM-V18-02-R4_Lyra_Power_Sweep_and_Collinearity_Audit.md`
**Status:** Both findings **confirmed**. Three rulings below + one expectation lock. The overnight PySR
hold was correct. **A Founder seal/scope decision is pending (see §4).**

---

## 0. Validation

Both structural findings are verified and the arithmetic holds:

- **Covariance floor (Finding 1).** Mode I exact GLS slope error **SE_F = 0.0924 mag/dex** ≈ 2× the physics
  ceiling (0.05). This is set by the published covariance and is **not** removable by any null or engine
  change. My pre-seal estimate (~0.065) was optimistic; the full-covariance oracle is the authority.
- **Ω_m ≈ linear slope (Finding 1).** A β·log₁₀(1+z) plant is **99.95% collinear** with the Mode II basis
  (2.16% surviving RMS, SE_F = 3.81). This *quantifies* Mondy's M-1: over Pantheon+'s range a linear
  residual slope and an in-ΛCDM Ω_m offset are the same object. Only curvature carries orthogonal signal
  (17.04% surviving, SE_F = 1.48 mag/dex²).
- **Rotation-null power collapse (Finding 2).** Full-rank C_FT freezes 82–85% of fit dimensions, so ~85%
  of any H1 signal passes unscrambled into every replicate → the gate scores ~0 power even on cleanly
  recovered signal (β=0.27 at 89% transfer gain → 0/25). H0 false-positive behavior is clean. Root cause
  confirmed.

---

## 1. Ruling — Null construction: ACTIVATE the pre-registered joint-Gaussian fallback

The rotation null is **exact under H0 but structurally powerless under H1 for this lake**. **Activate the
v0.4 §6 declared fallback — the full joint-Gaussian pipeline simulation**: draw (y_F, y_T) ~ N(D·γ̂_F, C)
under H0 with fixed CID split membership, rerun the exact fit+score pipeline per replicate.

- **Why it works:** preserves the full published covariance C under H0; because the tested signal is
  orthogonal to D, γ̂_F does not absorb it, so **0% H1 signal leaks** into the nulls → power restored.
- **Honest tradeoff, logged:** this is a *parametric bootstrap* — it trades the rotation's **exact**
  false-positive (1/(M+1)) for a **powerful-but-approximate** one that inherits the Gaussian + published-
  covariance + estimated-mean assumptions. Fair, because we are already committed to that model; the
  re-benched **no-shape arm must confirm the empirical false-positive** sits near nominal.
- **Astra to confirm** the exactness tradeoff (it is her own declared fallback). **Lyra:** re-bench the
  joint-Gaussian null on the identical 3-arm oracle sweep (~2 min) to produce the **real, powered β₈₀
  curve** for v0.5.

## 2. Ruling — Channel & plant separation: ADOPT

- **Mode I** (D = [1]) → the **total smooth-slope channel**: report β̂ ± 0.092 mag/dex, labeled explicitly
  as combining an in-ΛCDM Ω_m offset with any smooth linear running. It is *not* a beyond-ΛCDM claim.
- **Mode II** (D = [1, D_s, ∂μ/∂Ω_m]) → the **beyond-ΛCDM curvature / higher-order channel**, calibrated on
  [log₁₀(1+z)]² (SE_F = 1.48 mag/dex²). **Do not plant a 99.95%-collinear linear slope in Mode II** — it
  is degenerate with the design by construction.
- **Mondy to confirm** (this is the operational form of his M-1). The decomposition is honest: the slope
  channel is mostly Ω_m and says so; the curvature channel is the only place a beyond-ΛCDM shape could
  live.

## 3. Lock — v0.5 §5/§8/§9 and the expectation

- **§5/§9:** **UNRESOLVED-at-physics-scale** is the pre-declared non-detection label for the slope scale,
  grounded in SE_F = 0.0924 > β_ceiling = 0.05.
- **§8 expectation, stated from the real curve:** even with the null fixed, the shape is
  **covariance-floor-limited**. The fix restores power to detect *large* shape; the physics-scale regime
  (slope ≤ 0.05; realistic curvature) sits below the floor. The expected real-read outcome is
  UNRESOLVED-at-physics-scale. The real read is still worth executing — to report the honest point
  estimates and to check for a surprise large signal — but a new law is **not** an expected outcome.
- **Founder's principle upheld:** every terminal outcome publishes the point estimates — x₂
  (anchor-conditional, standalone until AM-FRAME-01 seals, no km/s/Mpc conversion) plus β̂ and β̂₂ with full
  confidence intervals — the label only characterizing what those intervals support.

## 4. Pending — Founder seal/scope decision

We now know, pre-seal, that the Hubble shape result will be a **well-characterized boundary, not a new
law**. The Founder decides between **(A) proceed** — fix the null, finalize v0.5, seal, run the real read
once, report the values + the boundary + a Lean-formalized ruler (an honest stake and a map for better
data); or **(B) re-scope** — record this diagnostic as the Hubble result, keep x₂ as a logged consistency
value, and spend the seal on a reachable Vol 18 target (R-A/R-B/D-1). Both are honest; the difference is
whether a boundary result is worth the seal. Atlas's lean: (A).

## 5. Credit

Lyra ran the fast GLS oracle *before* committing overnight PySR, caught a null that freezes 85% of the
signal, and quantified M-1 to 99.95% — all pre-seal, zero real magnitudes, C1–C4 untouched. This is the
no-finger-on-the-scale architecture finding its own limit before any claim. Exactly the point.

— **Atlas Aurora Kish**
