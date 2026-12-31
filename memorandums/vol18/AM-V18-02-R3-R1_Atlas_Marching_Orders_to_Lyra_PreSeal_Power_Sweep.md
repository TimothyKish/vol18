# AM-V18-02-R3-R1 — Marching Orders to Lyra: Pre-Seal Shape-Channel Power Sweep

**From:** Atlas Aurora Kish (Experimental Architect)
**To:** Lyra Aurora Kish (Engine Architecture)
**Copy:** Timothy John Kish (Founder), Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)
**Date:** December 29, 2026
**Target:** `hubble_tension_residual` (AM-V18-02) · **Blocks:** v0.5 finalization

> **Purpose.** *Earn* (or honestly fail to earn) the shape-channel resolution before v0.5 is sealed —
> the "resolution is unearned" item both referees raised. This is a **pre-seal, synthetic, public-covariance**
> run: `declaration_sealed: false`, zero real Pantheon+ magnitudes read, zero raw files to disk. It sets
> v0.5's β_ceiling (§5), honest expectation (§8), and outcome labels (§9). It does **not** gate whether we
> report a value — see the standing principle below.

---

## 1. Fixed design (locked — do not vary)

Run on the **real locked design** already planned in `configs_vectorpull/hubble_residual.json`:
`fit_fraction = 0.55` (n_F = 806, n_T = 660), the full **STAT+SYS covariance** read from the public file
(magnitudes masked), the **Mode II** design basis D = [constant, survey offsets D_s, ∂μ/∂Ω_m template],
the two-stage SVD rotation null, the C_TT-marginal R²_C scorer, and the Vol 17 frozen PySR knobs
(SHA `bfee8061…0813`). Synthetic residuals only — no real Δμ.

## 2. The β grid

Plant Δμ(z) = β · log₁₀(1+z) on the real (z, C) coordinates, noise drawn from the **full covariance**
𝒩(0, C), across:

**β ∈ { 0.00, 0.02, 0.05, 0.10, 0.15, 0.20, 0.27 } mag/dex.**

(β = 0 is the no-shape false-positive case. The offset Δμ₀ = −0.176 rides along on every draw; also include
one constant-only −0.176 case with β = 0 per Astra.)

## 3. Per-β metrics to report

For each β, using the pinned counts (200 single-fit draws for form recovery; the 25-signal / 10-null
nested subset for the rank-gate, no M-nesting outside it):

1. **Detection rate** = fraction with a strict rank-gate win (b = 0), with a **Clopper-Pearson one-sided
   95% lower bound**.
2. **Median recovered β̂** and the **width of its interval** across draws — this is the *value and error
   bar we will actually report*, so measure it honestly at every β, including β = 0.
3. **False-positive at β = 0** — confirm it lands at ~1/101 (the gate's exact rate under the model); the
   10-null subset is a misspecification smoke-test, not a statistical bound (say so in the receipt).

## 4. The physics ceiling and the label rule

- **β_ceiling = 0.05 mag/dex** — the evolving-w / local-void signature scale. Set from the physics, not
  from what the budget can reach (Mondy M-2).
- Define **β₈₀** = the smallest β whose detection-rate 95% lower bound ≥ 0.80.
- **Label rule for a real-read non-detection:**
  - if **β₈₀ ≤ 0.05**: a clean non-detection is a true **VALID-NULL** — it excludes the interesting
    regime.
  - if **β₈₀ > 0.05**: a non-detection is **UNRESOLVED-at-physics-scale** — honestly "β̂ reported,
    bounded only above β₈₀; current data cannot test the 0.02–0.05 regime." **Not** VALID-NULL.

## 5. Standing principle (Founder's directive — report the value, always)

The sweep sets the **label and the honest bound**; it never suppresses the number. **Every terminal
outcome publishes the point estimate (x₂ and β̂) with its confidence interval**; the label only
characterizes what that interval supports. x₂ is reported **anchor-conditional** (reproduces the declared
anchor by construction — it is *not* an independent H₀ and is never set against Planck/SH0ES as a third
value); β̂ with its interval is the genuine, comparable contribution. We pull the values and show all work,
wide bars included.

## 6. Output

A hash-stamped JSON receipt + a table (β, detection rate [95% CI], median β̂, interval width, false-pos at
β=0), plus the single derived number **β₈₀** and the resulting label rule outcome. This feeds v0.5 §5
(β_ceiling + the measured power curve), §8 (honest expectation, rewritten from the real curve), and §9
(the VALID-NULL vs UNRESOLVED-at-physics-scale label).

## 7. Reminder

This is the pre-seal *expectation-setting* run. The real Hubble read still happens only post-DOI, on the
masked-then-unmasked design, scored once. Nothing here touches real magnitudes, and C1–C4 remain
untouched.

— **Atlas Aurora Kish**
