# AM-VLM-03 — R-A: Nuclear Binding-Energy Residual (Pre-Registration v0.1)

| | |
|---|---|
| **Memo** | AM-VLM-03 v0.1 (Vol 18 flagship target; per-target pre-registration) |
| **Date** | 2026-12-18 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **Status** | Draft pre-registration. **Hard-conditional on the Vol 17 C1+C2+C3+C4 bless** (not yet earned). Seals its **own DOI before the AME pull.** No data touched. |
| **Governing** | Inherits Vol 18 §0 laws: local control (R5); Frame pre-registered (R6, AM-FRAME-01); `pysr_knobs` frozen (R7); new data = scope change (R8); bless is not a formality (R9). |

---

## 1. The question

Does the blessed free-form symbolic arm, pointed at the residual of a **deliberately broken** nuclear mass model, (a) recover the omitted known term unforced, (b) stop there, (c) die on scramble — and then, beyond the handed structure, (d) propose any reproducible **beyond-shell** correction that improves out-of-group predictive loss?

## 2. The broken baseline (frozen, fit natively — no manual injection)

A named **Weizsäcker–Bethe semi-empirical mass formula with the pairing term omitted**:
```
B_noPair(A,Z) = a_V·A − a_S·A^(2/3) − a_C·Z(Z−1)/A^(1/3) − a_A·(A−2Z)²/A
```
Coefficients `{a_V, a_S, a_C, a_A}` are **fit natively** on the training slice (nominal scale: ~15.8, ~18.3, ~0.71, ~23.2 MeV — illustrative only; the engine fits them, they are not hand-set). The pull scores the **residual** `r = B_measured − B_noPair`.

## 3. The local planted control (Rule 5) — the pairing term

- **Recover the omitted pairing** `δ ≈ c · parity / √A`, with `parity ∈ {+1, 0, −1}` for even–even / odd-A / odd–odd nuclei — a two-feature recover-and-reject at complexity ≈ 6 in the frozen `{+,−,×,÷,log,sqrt}` set, on large-n real data. Non-circular: pairing is **out** of the baseline, so recovering it is a genuine test, not a tautology.
- **Matched to the target's difficulty:** same mask, grouping (Z/N blocks), transforms, nuisance count, uncertainty structure and search budget as the unknown; planted as a correction to the frozen `B_noPair` and pushed through the **real** subtraction/preprocessing path.
- **Three control cases:** no-effect (c = 0), minimum-useful-amplitude, and a plausible confounder. **Dev and locked verification seeds run separately;** false-acceptance and recovery counts published with uncertainty.

## 4. Shell structure is NOT the control (named representation limit)

The magic numbers {2, 8, 20, 28, 50, 82, 126} are a discrete, non-analytic pattern the operator set cannot write at any size. Handled one of two **declared** ways:
- **(a)** supply a `distance-to-nearest-magic` **prepared** feature — honest only if declared; it narrows a pass to "uses a handed shell coordinate correctly," turning the real test toward **beyond-shell** residuals; **or**
- **(b)** name shell structure as a representation limit, so a missed shell signature is a reported boundary (`UNPROVABLE-IN-SET` analogue), never an arm failure.

## 5. Three staged tests under one registration

1. **Omitted-pairing control** (§3) — must pass before anything downstream is read.
2. **Known-shell response** — the two-neutron separation-energy drop `S_2n = 2B(Z,N) − B(Z,N−2) − B(Z,N+2)`, read with the handed feature (4a) or named as a limit (4b).
3. **Beyond-shell incremental prediction (the unknown)** — primary endpoint: **out-of-group predictive-loss improvement** over `B_noPair + δ` on held-out Z/N blocks (deformation / Wigner-congruence territory).

## 6. Lake, holdout, knobs

- **Lake:** the AME2020 atomic mass evaluation (Wang, Huang, Kondev, Audi & Naimi 2021, *Chin. Phys. C* 45, 030003) — a **genuinely-new acquisition** under Rule 8, classed and declared before the pull.
- **Holdout:** **block holdout by Z/N slices** (isotope chains autocorrelate); guard bands prevent shared masses across constructed features (`S_2n` shares B at neighbouring N).
- **Knobs:** operator set, `maxsize`, budget, `parsimony` inherited **frozen** from the Vol 17 seal (`bfee8061…0813`); this config sets only lake, features, baseline, tolerances, floors, and the exchangeable null. The exchangeable unit for the scramble is the **isotope block** (whole-chain permutation within mass-region strata), not the row.

## 7. Terminal outcomes (five, pre-declared)

`INVALID` · `CONTROL-FAIL` (pairing not recovered → unknown unscored) · `UNRESOLVED` (control passes, beyond-shell below floor) · `VALID-NULL` (powered, no beyond-shell structure) · `PREDICTIVE-GAIN` (reproducible out-of-group lead → carried to replication; contributes its dimensionless exponent to the Frame, AM-FRAME-01, firewalled).

## 8. Honest expectation

The pairing control should pass — it is clean, expressible, large-n. Beyond-shell is the real unknown and the honest default is a **bound**, not a discovery: most of the residual after pairing is shell structure, which the operator set cannot write, so a `VALID-NULL` or `UNRESOLVED` is the expected and acceptable result. A `CONTROL-FAIL` here would void R-A on the day and is itself a finding about the arm.

— Atlas Aurora Kish, 2026-12-18 (v0.1; pre-bless, pre-seal; seals its own DOI before the AME pull)
