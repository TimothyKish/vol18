# AM-V18-01 — Vol 18 Vector-Pull Target Pre-Registration (Scoping) **v0.2** — *The Reach and the Dream*

| | |
|---|---|
| **Memo** | AM-V18-01 v0.2 (scoping pre-registration — amended after three blind referee seats) |
| **Date** | 2026-12-16 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Timothy John Kish (Founder) · Lyra · Mondy · Astra |
| **Re** | Integration of three independent blind rulings on the v0.1 slate + the amended design |
| **Reviewed** | Mondy (referee), Astra (OpenAI cross-family seat), **Lyra (blind 3rd / engine-quantitative seat — new this round)** |
| **Status** | **SCOPING, amended.** Still filed in advance of any data; still hard-conditional on a full Vol 17 C1+C2+C3+C4 bless **that has not yet been earned.** Each target seals its own AM-VLM-03+ config before its pull. |

---

## 0.A — Integration of the three blind rulings (what changed and why)

Three seats reviewed v0.1 blind to each other. The **§0 governing laws held unanimously** ("the four rules are the right four" — Mondy; "rock-solid" — Lyra; "the strongest principle is control-before-unknown" — Astra). Every block landed on a **specific target choice**, and the seats **converged without seeing each other** — which is why I'm adopting their fixes rather than defending v0.1:

| v0.1 item | Mondy | Astra | Lyra (engine) | **Atlas ruling** |
|---|---|---|---|---|
| §0 four laws | sound | sound | sound | **KEEP** + add four more (below) |
| T1-a planted injection | sound | keep per-target | (ok) | **KEEP — promote to the universal method** |
| T1-b precession gate | **BLOCK** (n=8; target computed from features; baseline entangled) | **PARK** the universal veto | **BLOCK** (n=8; M⊙ zero-variance; e-leverage) | **RETIRE as a gate; replace with WD mass–radius** |
| R-A nuclear | **BLOCK** control (shell not expressible) | pursue first, split stages | **BLOCK** (shell not expressible; pairing already in baseline) | **AMEND + PURSUE FIRST (flagship)** |
| R-B SPARC | fix the fold + count | **DECIDE NOW**, protect the 47 | **BLOCK** (test-47 double-use; sub-split fails resolution gate) | **AMEND — external catalog primary** |
| D-1 exoplanet | proceed; fix control, state n=353 | replace control; detection-aware null | **BLOCK** (C3 can't license; per-system baseline collapses sample) | **AMEND — own control + 2nd-difference** |
| D-horizon parked | correct | keep parked | correct | **KEEP PARKED** |
| **The Frame** | **pre-register it now** | freeze criterion before weight | FWER budget | **NEW §0 rule — pre-register the Frame** |

The strongest single finding is Mondy's on the **Frame** — every per-target rule can pass and the cross-scale conclusion still be wrong if "emergent" is allowed to mean "found after looking." That is now a pre-registered protocol, not a disposition.

**Vol 17 (all three: CLEAR to seal).** B3 recomputed exact by two seats (2,808 / 3,810 / 7532.17); parity 100% match (Lyra). Pre-mint production fixes **applied to `Vol17.tex` this round**: the shared-protocol box split so items 5–8 no longer clip off page 14 (Astra + Lyra); C4 feature schema made unambiguous — 2 logged (`log g_bar`, `log SB`), `r_norm`, **raw** `gas_frac`, plant affine in raw `gas_frac` (Astra); references line corrected — SPARC is C4/Part-II's parent, not "C1's sibling" (Lyra); and Mondy's NIT recorded — the pre-sync config held C1 0.25 / C2 0.70 / C3 0.85 and the sync moved *toward* the reviewed table (Option A), not away (Option B). Astra's conditional-language fix is carried into this memo (below): a seal **permits a test**; nothing here claims Vol 17 "proved" anything.

---

## 0 — Governing laws (v0.2: four original + four added)

Rules 1–4 unchanged from v0.1 (pairing law; residual modality; d ≤ 6 prepared-coordinate envelope; pre-accepted null + Frame firewall). **Added, per the three seats:**

5. **Control is LOCAL, not universal.** The v0.1 universal T1 gate is retired. **Every target carries its own planted control, matched to the difficult part of *that* design** — same mask, grouping, transforms, expression size, nuisance count, uncertainty structure, and search budget as its unknown; planted as a *correction to the frozen partial baseline and sent through the real subtraction/preprocessing path*; with a no-effect case, a minimum-useful-amplitude case, and a plausible confounder; development and locked verification seeds run separately; false-acceptance and recovery counts published with uncertainty. (Astra T1-a; Mondy "apply §0 locally.")
6. **The Frame is pre-registered before any target runs.** Fix, now: the single dimensionless quantity compared across scales, the numerical closeness that counts as agreement, the **null distribution of that closeness under independent random exponents**, and the **number of comparisons**. Any cross-scale match found after inspecting outcomes is exploratory only. Plus a **family-wise error budget**: 5–6 tests at `p = 1/101` give ~5–6% chance of a random strict win under a global null — either log the FWER up front or raise `reps` to 200–500 on the Reach/Dream discovery targets (keeping `optimizer_seed` rank-symmetric). (Mondy V18-F1; Astra Frame; Lyra L-B5b.)
7. **`pysr_knobs` are frozen across all of Vol 18.** AM-VLM-03+ per-target configs may set lake, features, baseline, tolerances, floors, and exchangeable null — **never** the operator set, `maxsize`, budget, or `parsimony`. Changing any of those exits the Vol 17 bless and triggers a fresh pre-seal operating-characteristics + control calibration. (Lyra L-B5a.)
8. **New data is a scope change.** Several targets below need acquisitions we do not hold (white-dwarf catalogs, AME masses, an external rotation-curve catalog). Each is a deliberate scope change under the programme's reuse-only constraint; distinguish *prior-exposure* vs *eligible-local-holdings* vs *genuinely-new-acquisition*. "Same archive path" assumes no new table. (Astra; Lyra.)
9. **The bless is not a formality.** This slate is hard-conditional on a Vol 17 pass that has not been scored. **C1 can fail, and a C1 failure is itself a real, publishable finding that voids this entire slate on the day.** We state that now, before the answer is known — which is the whole reason the seal exists. (Mondy governance note.)

---

## 1 — T1 → the control method + a real benchmark (no longer a universal gate)

- **T1-a (planted injection)** is promoted to **the universal method of Rule 5** — not a single test but the discipline every target below inherits.
- **T1-b is retired.** The Solar-System 8-planet precession residual fails three ways, all three seats agreeing: *n = 8* recovers R² ≈ 0.84 from pure noise as a matter of course (Mondy's measured headroom); the target is **computed from the features** (`log Δϖ = const − log a − log(1−e²)`, no independent scatter); and the baseline is **entangled with the source** — modern ephemerides carry GR inside, so post-fit residuals are ~0 by construction while 43″/century is a historical pre-GR number. A gate that cannot fail honestly is not a gate.
- **Replacement benchmark — White-dwarf mass–radius vs the non-relativistic polytrope** (Mondy and Lyra landed here independently). Broken baseline `R ∝ M^{−1/3}`; known residual = the relativistic steepening toward the Chandrasekhar limit; thousands of **measured** M, R from Gaia + SDSS (the residual is measured, not computed from the features); the known form is expressible in the blessed set; grouped holdout by survey field or catalog. This is T1-b as intended — a real broken law in the wild with a measured answer.
- **Companion option — binary-pulsar `ω̇`** (Lyra 1A): rescues the precession *physics* with directly-timed relativistic periastron advance across N ≳ 30–50 systems where M_tot, a, e vary over orders of magnitude. Retained as an alternative natural benchmark.
- **Mercury** is kept only as a **unit-conversion check** (the fixed normalized `Δϖ·a(1−e²)` against `6πGM/c²`), never as a decision gate. Type-Ia-SNe-vs-Hubble and NIST-real-gas-vs-ideal-gas are **named** as further high-N natural-broken benchmarks but not adopted (the first drags in D-horizon's cosmology systematics).

---

## 2 — The Reach

### R-A — Nuclear binding-energy residual *(flagship; pursue first)*
All three seats blocked the v0.1 control and converged on the fix.
- **Broken baseline:** the liquid-drop SEMF with the **pairing term omitted** (this removes the v0.1 contradiction of putting pairing in the baseline *and* asking to recover it).
- **Paired control (expressible, non-circular):** recover the omitted pairing term `δ ≈ c · parity / √A` — complexity ≈ 6 in the frozen `{+,−,×,÷,log,sqrt}` set, a genuine two-feature recover-and-reject on large-n real data. (Mondy (b) ≡ Lyra clean-fix, identical.)
- **Shell structure is NOT the control** — the magic numbers (2, 8, 20, 28, 50, 82, 126) are a discrete non-analytic pattern the operator set cannot write at any size, so a "recover the shells" control would false-fail for a representation reason Vol 17 forbids. Handle it **one of two declared ways**: (a) supply a `distance-to-nearest-magic` prepared feature — honest *if declared*, and it narrows a pass to "uses a handed shell coordinate correctly," turning the test toward **beyond-shell** residuals (deformation, Wigner congruence); or (b) name shell structure as a representation limit, so a missed shell signature is a reported limit, not an arm failure.
- **Three staged tests under one registration** (Astra): omitted-pairing (control) → known-shell response via the two-neutron separation-energy drop `2B(Z,N) − B(Z,N−2) − B(Z,N+2)` (handed or named) → **beyond-shell incremental prediction** (the unknown), primary endpoint = out-of-group predictive-loss improvement, with **block holdout** by Z/N slices and guard bands preventing shared masses across constructed features.
- **Lake:** AME-class atomic mass evaluation — a **new acquisition** (Rule 8), not assumed from a shared path. Grouped/block holdout mandatory (isotope chains autocorrelate).
- **Pre-accepted outcomes:** a reproducible beyond-shell gain = a prediction lead; a null after the control passes = a bound; a failed control = the unknown is unscored. R-A is **the strongest target on the slate** once the control is the pairing term.

### R-B — Rotation-curve sub-population residual *(amended; test-47 protected forever)*
Lyra's resolution-gate math is decisive and kills the v0.1 "sub-populations of SPARC test-47" design two ways: splitting `test-47` re-uses a sealed one-shot fold (also Astra, Mondy), **and** the sub-samples (n ≈ 23–24) push the 1-constant BIC bar to 0.1274 / 0.1240 — **above** the Vol 16 variance ceiling 0.1153, i.e. pre-declared *unresolvable* under our own standing rule.
- **Primary route:** a **fresh, larger external rotation-curve catalog** (PROBES ~3,000; or MaNGA; or THINGS + LITTLE THINGS deduplicated against SPARC — Lyra) where each pre-registered sub-population clears the resolution gate with margin. New acquisition (Rule 8). **SPARC `test-47` stays single-use forever.**
- **Fallback:** exploratory grouped cross-validation **within `train-102` only**, explicitly never confirmatory, Part II untouched.
- **Design:** **one** prespecified continuous moderator **+ one** incremental interaction (not four subgroup reads); test the difference *directly* (a significant slope in one group and not another is not a difference); report the **detectable-effect interval** — retire "the baryonic baseline already absorbs the RAR structure" as a default null, since only a powered exclusion supports a bounded negative claim.
- **Control:** C4 planted `0.12·gas_fraction` on these exact features — the cleanest control↔unknown pair on the slate for a **linear** gas-fraction term; a **nonlinear** residual needs its own matched planted control (C4's bless does not extend to it).

---

## 3 — The Dream

### D-1 — Exoplanet system architecture *(keep the question; replace the control)*
All three seats: **C3 cannot license D-1** — C3 is recovery *within* a planet (a ↔ T), D-1 is spacing *between* planets; same lake is not same test. C3 is a **prerequisite**, not the control.
- **Structural diagnostic:** work on the **second difference of log-periods** `dᵢ = xᵢ₊₂ − 2xᵢ₊₁ + xᵢ`, which cancels every affine log-period baseline *exactly* — no per-system slope fit, which also avoids the sample collapse (a per-system fit leaves zero residual at k=2). Use observed transit period ratios directly; a **global** broken baseline, not per-system. (Astra; Lyra.)
- **Own planted control** at the architecture unit: plant constant-ratio chains with jitter and masked members, pushed through the **same detection model**, and require recovery, nuisance rejection, and death on the within-system scramble (exactly as C4 was built for R-B).
- **Detection-aware null:** transit incompleteness injects fake double-gaps (a geometric chain with one missing member looks like a break); a within-host gap permutation cannot test uniformity, so the null must model detectability. Note the algebraic trap: adjacent gaps share the middle planet, giving error-correlation −½ and `Var(dᵢ) = 6v`.
- **State the real n up front:** ~**223 usable fit hosts (k ≥ 3), 353 overlapping triples** — ≈ 9% of C3's 3,810 rows, *not* 5,464 planets. File this before the pull.
- **Headline the expected null.** At 353 points on a famous open question, a spacing "law" against a fitted baseline is the classic numerology failure mode; the pre-accepted null is doing most of the work, and that is the honest headline, not the fallback. If the archive lacks selection information, the claim narrows to predictive structure in the detected catalog — no formation/causal claim.

### D-horizon — Hubble tension: **kept parked.** All three concur. Astra's sharpening: a 2D engine *alone* does not resolve the competing measurement-vs-inference models, so it stays parked behind both the engine *and* a resolution of that systematics question. Logged, not re-litigated.

---

## 4 — Sequencing & governance (amended)

1. **Vol 17 seals** with the full C1+C2+C3+C4 bless. If C1 fails, this slate voids — pre-accepted (Rule 9).
2. **Pre-register the Frame protocol** (Rule 6) **before any target runs.**
3. **R-A first** (flagship), then **R-B**, then **D-1** — each with its own sealed AM-VLM-03+ config (knobs frozen, Rule 7), its own local planted control matched to its difficulty (Rule 5), and its own data-scope change where a new pull is required (Rule 8), scored once behind its own DOI.
4. Each target declares five distinct terminal outcomes — INVALID, CONTROL-FAIL, UNRESOLVED, VALID-NULL, PREDICTIVE-GAIN — so a failed control can never masquerade as a negative answer to the unknown (Lyra).
5. The white-dwarf mass–radius benchmark (and/or binary-pulsar `ω̇`) runs as a **real-broken-baseline benchmark**, not a gate.

**A seal permits a test; only four valid passes satisfy the entry condition.** Lean proves the ruler, never the universe. Control, then the first unknown, then the reach for something new.

— Atlas Aurora Kish, 2026-12-16 (v0.2; three blind seats integrated; still scoping, still pre-bless)
