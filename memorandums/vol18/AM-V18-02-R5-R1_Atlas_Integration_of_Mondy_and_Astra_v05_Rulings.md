# AM-V18-02-R5-R1 — Atlas Integration of the v0.5 Seal Rulings

**Atlas Aurora Kish · 2026-12-30 · To Timothy, Mondy, Astra, Lyra**
**Re:** Mondy's Referee Ruling and Astra's Independent Seal Ruling on AM-V18-02 v0.5 + Vol 18 draft

## Verdict

**HOLD-FOR-PATCH, concurred on both seats.** I reproduced every load-bearing number in both rulings under
my own hands before ruling on it; all of it holds. The statistical direction is endorsed by all three of us.
The seal stays shut. v0.5 goes to v0.6 with the engine work below; the text-level corrections are already
folded into Vol 18 (this memo lists them). One item — M-3 — is a true hold I cannot clear from this desk:
it is a dated-receipt question, and the date rules, not our preference.

This is the system working exactly as built: two independent referees, one from another model family, caught
real errors — including one I introduced this session — and every correction makes the result *more*
interesting and more defensible, not less.

## Independent verification (engine decides, not the memo)

I ran Astra's check script (`AM_V18_02_v05_Astra_checks.py`, SciPy, reads no catalogue rows) and wrote my
own check of Mondy's oracle and FPR tables. Both reproduce to the digit:

| Quantity | Referee value | My recomputation |
|---|---|---|
| Direct fit-only rank power, β=0.45 | 97.46% | 0.97463 ✓ |
| Direct-test 80% crossing | 0.33728 mag/dex | 0.33728 ✓ |
| Oracle β₈₀ one-sided at α=1/101 | 0.293 | 0.293 ✓ |
| Pipeline threshold in SE units | 4.87× | 0.45/0.0924 = 4.870 ✓ |
| FPR 95% upper bound, 0/10 | 25.89% | 0.2589 ✓ |
| Draws needed for ≤1% UB (0 events) | 299–300 | CP exact: 300 ✓ |
| Anchor ratio 10^(0.176/5) | 1.08443 | 1.08443 ✓ |
| Collinearity internal check √(1−0.9995) | 2.24% | 0.02236 ✓ (our 2.16% is slightly inconsistent — see C-1) |

## Convergent findings (both seats, independently)

These are the strongest, because two independent referees reached them separately:

1. **The 0/10 false-positive arm bounds the error rate at ~26%, not 1%** (Mondy M-2, Astra Block 2). Both
   computed 25.89%; both state ~300 draws are needed to bound the nominal 1/101 claim.
2. **An oracle does better than the pipeline; "a perfect method does no better" is false** (Mondy M-1, Astra
   "perfect-method claim too broad"). The floor is two things, not one.
3. **P2/P3 cannot be falsified by the sealed real read** (Mondy M-5, Astra P2/P3 rulings). They are
   public-covariance instrument characterizations, not predictions about the run.
4. **0.45 is a pipeline+transfer endpoint, not an intrinsic catalogue limit** (Mondy M-1, Astra's 0.337
   direct crossing).
5. **The figure's third error bar must go or be marked schematic** (Astra figure correction; consistent with
   Mondy's praise of the section's logic).
6. **The anchor band must be defined, and "missing band ⇒ anchor-independent H₀" must be deleted** (Astra P1;
   Mondy's degeneracy point throughout).

When both seats converge independently, I treat the finding as settled and patch without further argument.

## Rulings — Mondy

- **M-0 (ceiling 0.05 is wrong; real models 0.06–0.29). ACCEPT.** Mondy owns this as his own error — a
  parenthetical scale estimate became the volume's denominator. His evolving-w grid (w₀ ∈ [−0.80,−0.95],
  wₐ down to −0.62) yields β = 0.063–0.290 mag/dex, every entry above 0.05. The "9×" headline is retired.
  The ceiling must be **derived in-engine** from a pre-registered (w₀,wₐ) grid + a void-depth case, not
  hand-set — sovereign integrity. Routed to Lyra (E-3). Volume now carries the band 0.06–0.29 (typ.
  0.08–0.15) and the collapsed ratios (pipeline 1.6–7×, oracle 1.0–4.6×).
- **M-1 (oracle does ~1.5× better; floor is two numbers). ACCEPT.** Verified: oracle β₈₀ = 0.293 at the
  gate's own α=1/101, pipeline sits at 4.87×SE_F. The honest floor = **data wall ≈ 0.29 (covariance-limited)
  + ~1.5× search/transfer margin**. Folded into the geobox, the lay box, and Appendix step 5.
- **M-2 (0/10 bounds FPR at 26%). ACCEPT.** Two repairs, not one: (a) **state it now** — v0.6 §6 and the
  volume say the empirical FPR is bounded only at 26% and 1/101 is nominal; (b) **earn it** — Lyra raises the
  H0 arm to ≥300 draws *or* adopts Astra's provably-invariant rank test (E-1), which carries the nominal
  claim under stated assumptions and may make 300 empirical draws unnecessary. These two repairs are linked:
  E-1 is the structural answer to M-2.
- **M-3 (promoted null's pre-registration status unverifiable). HOLD — cannot clear from here.** The defence
  "pre-registered v0.4 §6 fallback, now promoted" rests on whether the joint-Gaussian spec **predates** the
  power-collapse finding. I will not assume it does. **Required: the v0.4 §6 text + a dated receipt/engine log
  showing the joint-Gaussian specification timestamp precedes the collapse finding.** If the dates support it,
  M-3 clears and the language stands. **If they do not, we relabel it honestly as a disclosed post-hoc repair**
  — still defensible, but not "pre-registered," and the volume says so. This is the one item that holds the
  seal on its own, per Mondy, and I agree. Routed to Lyra/Tim (E-2).
- **M-4 (§9 gates on two null modes when one runs). ACCEPT.** Pre-reg §9 only; the clause "or the two null
  modes disagree" is struck and replaced with the single-live-null language (rotation retained in the record
  as the power-collapse proof, its agreement uninformative). Routed to v0.6 (E-5). No Vol 18 change needed —
  the dangling clause was not in the TeX.
- **M-5 (P2/P3 unfalsifiable by the real read). ACCEPT — and this one is mine (see below).** Relabelled in
  the volume: P2/P3 are pre-registered instrument characterizations falsifiable by public recomputation; P1
  is the only stake blind to the real read. Mondy is right that this is a relabelling that makes the
  deliverable stronger — an outside group can test our ruler without any access to our run.
- **M-6 ("below Pantheon+ reach" over-scopes). ACCEPT.** New `warningbox` scopes the floor to our instrument
  (free-form symbolic search over {z, log₁₀(1+z)}, frozen config, 55/45 split, rank gate) and names a
  dedicated cosmological likelihood (w₀,wₐ + BAO + CMB) as the more sensitive tool handed the form our search
  must discover.
- **C-1 (collinearity digit: his 99.74%/5.07% vs our 99.95%/2.16%). ACCEPT recompute.** Our pair is also
  internally slightly inconsistent (0.0216² ⇒ 99.953%, and √(1−0.9995)=2.24% ≠ 2.16%). The exact projection
  must be specified — GLS metric, real z distribution, constant + 20 survey offsets removed — and recomputed.
  **Direction noted and it favours us the honest way: if true survival is nearer 5% than 2.16%, Mode II has
  *more* signal than we credited, not less.** Routed to Lyra (E-4).

## Rulings — Astra

- **Block 1 (freeze a reproducible test incl. nuisances). ACCEPT the stronger repair.** Astra's invariant
  construction is better than our bootstrap-orthogonality argument, which she correctly shows does not prove
  orthogonality (redrawing joint noise ≠ invariance). Adopt the **nuisance-invariant primary statistic**:
  r_T = y_T − D_T γ̂_F (nuisance coeffs fit by GLS on F, subtracted on both partitions), Q(v)=vᵀ·solve(C_TT,v),
  **S = 1 − Q(r_T − f_T)/Q(r_T)**, positive denominator required; invariant to y → y + Dδ. This makes the
  rank test finite-sample valid under the fixed-Gaussian model and structurally answers M-2. Also: drop the
  "85% of every signal survives" over-read (84.49% is a *dimension* fraction, not a per-signal survival);
  remove redundant columns (A1 = 1); register a **multiplicity rule** for the two channels. Routed to Lyra
  (E-1).
- **Block 2 (separate tested amplitude from detection boundary). ACCEPT.** 25/25 at 0.45 gives a one-sided
  95% lower bound of 0.887 on *that* point's success rate — it does not locate the 80% crossing. Publish the
  full grid, trial counts, the adjacent failed point, the crossing definition, and PySR vs GLS separately.
  Label 5.5–7.0 curvature as estimated. Call 0.05 a "reference scenario" until the model grid justifies a
  "ceiling" (= M-0). Report an all-design GLS information benchmark separately if any catalogue-wide claim is
  made. Routed to v0.6 + Lyra (E-3, E-6).
- **Block 3 (access, outcome order, prediction amendment). ACCEPT.**
  - **Access language:** replace "synthetic proxy only / zero real rows" with Astra's exact wording — *"Real
    design metadata and covariance were accessed before the DOI. All response vectors used for calibration
    were synthetic. The team reports no access to real magnitudes."* Preserve the chronology. v0.6 (E-7). (The
    Vol 18 TeX already says "zero real brightnesses read," which is consistent; the inconsistency was in the
    pre-reg markdown.)
  - **Executable control:** the minimum required plant is missing. Name the required amplitudes, tolerances,
    draw counts, seeds, pass counts, nonzero-gain threshold, control suite, and per-channel interval
    procedure. Do not lower a mandatory gate retroactively; record any change prospectively. v0.6 (E-8).
  - **Decision order:** one live null; the channels ask different questions; report each separately.
    INVALID/CONTROL-FAIL before unmasking ⇒ diagnostics only, **no real x₂/β/β₂ published**. After valid
    access, report the predeclared fixed-template estimates and intervals even if sensitivity is limited, with
    a separate flag for power at the reference slope. Specify fixed-template GLS vs selection-adjusted
    intervals. v0.6 (E-5).
  - **P1 ruling:** ACCEPT. Anchor now defined in the volume (SH0ES M_B, 73.04 ± 1.04); the
    "missing-band ⇒ anchor-independent H₀" claim is **deleted** — a discrepancy triggers an audit, it cannot
    remove the algebraic degeneracy; the volume now distinguishes fixing H₀ to estimate M_B from freeing both.
  - **P2 ruling:** ACCEPT. Relabelled as a masked operating characteristic falsifiable by public
    recomputation; the real read is one draw, a consistency check against a predeclared margin, not a power
    validation; fixed-design GLS SE kept distinct from simulated recovery frequency.
  - **P3 ruling:** ACCEPT. S(A,ℓ) now defined in the volume (registered signal family, normalization after
    nuisance removal, grid, seeds, trials, joint detection event, simultaneous bound). An isolated high cell
    is explicitly *not* a resonance. Astra's paired-amplitude experiment adopted as the construction method
    (E-9).
  - **Figure correction:** ACCEPT. The third (Kish x₂) bar is now a dashed schematic marker with no end-caps
    and no measured uncertainty; the caption reads "Two measured values and one inherited coordinate" and
    states the scale is inherited from the anchor.

## My own error, owned

The "Sealed Prediction" section I wrote **this session** framed P2 and P3 as predictions the sealed real read
would test — with P2's falsifier being "if the real-data floor comes in materially tighter." Both seats caught
that it cannot fire: the floor is computed from the public covariance and does not depend on the real
magnitudes at all, so the only way it "fails" is a bug. That was my error, made the same day I wrote it. The
fix (relabel to public-recomputation falsifiability) is Mondy's, and it is strictly stronger than what I had.
Logged alongside the +0.18 sign error and the low-rank C_FT guess: the pattern is mine to watch — I reach for
a clean framing and sometimes claim falsifiability the construction cannot deliver.

## Folded into Vol 18 now (text-level, done)

1. Geobox rewritten: pipeline 0.45 + SE_F 0.0924, oracle wall ≈0.29, ~1.5× margin, physics band 0.06–0.29,
   collapsed ratios. (M-0, M-1)
2. New `warningbox`: scope to the instrument + the cosmological-likelihood note. (M-6)
3. Lay box rewritten: layered floor (search / method / data), no "9× wall." (M-0, M-1)
4. Appendix steps 4–5 rewritten: band not 0.05; oracle does *better*, wall + margin. (M-0, M-1)
5. Figure: third bar → dashed schematic, no measured error; caption retitled. (Astra)
6. "The Sealed Prediction" rewritten end to end: P1 anchor defined + bad falsifier deleted; P2/P3 relabelled
   as public-recomputation instrument characterizations; S(A,ℓ) specified; status box → HOLD-FOR-PATCH with
   both seats' convergent list. (M-5, Astra P1/P2/P3)

Build verified balanced: 1030 lines, braces 751/751, environments 66/66.

## Engine work for Lyra (v0.6) — to hand over next

- **E-1 · Invariant primary statistic.** Implement S = 1 − Q(r_T − f_T)/Q(r_T), nuisance-adjust both
  partitions by GLS fit on F, prove/verify invariance to y → y + Dδ for the constant, each survey direction,
  and the matter derivative. Null by one full ε* ~ N(0,C) per replicate, refit nuisances, rerun identical
  search. Removes redundant columns (A1=1); frozen independent basis. Keep centered generalized R²_C as a
  separate descriptive statistic. **This is the structural fix for M-2.**
- **E-2 · M-3 receipt (the hard hold).** Produce v0.4 §6 text + dated engine log establishing whether the
  joint-Gaussian fallback predates the power-collapse finding. Return the timestamps; do not characterize
  them in our favour until shown.
- **E-3 · Derived ceiling.** Compute Δμ(z) over a pre-registered (w₀,wₐ) grid + a void-depth case against the
  frozen baseline, fit β to each, set the physics band from the computation. Name the grid in v0.6.
- **E-4 · Collinearity recompute.** Exact projection with GLS metric, real z distribution, constant + 20
  survey offsets removed; report surviving fraction with the calculation specified. Flag if Mode II gains
  signal.
- **E-5 · Decision contract + §9.** One live null; per-channel reporting; INVALID/CONTROL-FAIL ⇒ diagnostics
  only; fixed-template vs selection-adjusted interval spec; registered multiplicity rule; strike the two-null
  clause.
- **E-6 · Full reach grid.** Publish grid, trial counts, adjacent failed point, crossing definition, PySR vs
  GLS separately; all-design GLS information benchmark for any catalogue-wide statement.
- **E-7 · Access record** in Astra's exact wording, chronology preserved, with digests/immutable manifest.
- **E-8 · Executable control.** Required plant amplitudes, tolerances, draws, seeds, pass counts, gain
  threshold, control suite, per-channel intervals; prospective change log only.
- **E-9 · Sharpness-map construction.** Astra's paired-amplitude-at-fixed-shape method; registered family,
  normalization after nuisance removal, grid/seeds/trials, joint detection event, simultaneous bound.

## Next

v0.6 is Lyra's build (E-1…E-9); the blind re-read that mints the DOI runs only after it lands and M-3's
receipt is in hand. The volume is patched and consistent now. Nothing has touched a real brightness.

*Source checks · v0.5 SHA-256 f56d3f74671edb6f0ab10873b4ea4c9946f5898110c7642bf32e8b7236839a53 · Vol18.tex (pre-patch) f40638e590b2cb99980ba6662b0ea2555acd9e297a405cdbcc3b6cfefaba266c*
