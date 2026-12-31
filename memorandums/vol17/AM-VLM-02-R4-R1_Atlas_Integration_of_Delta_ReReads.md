# AM-VLM-02-R4-R1 — Atlas Integration of the Targeted Delta Re-Reads

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **Re** | Mondy's and Astra's delta re-reads of v0.6 (Symbolic Recovery Control, Vol 17 Part I) |
| **Inputs** | Mondy: 2 blocks stand (B-4 full digests in the volume; F-1 caveat promoted), 1 withdrawn (F-5), rest cleared. Astra: B1/B2/B4 closed, **B3 re-blocked only**; both calibrations accepted; C3 counts. |
| **Disposition** | **Seal still held — for one real amendment (B3) plus volume/wording fixes.** No new lake, control, or budget (Astra). The config re-hashes once the null spec is made executable; receipts re-stamp. |

---

## 0. Where we are

Two independent seats cleared almost the entire v0.6 surface. What stands is **one** genuine
protocol gap — Astra's B3: the permutation null is written in words that "permit incompatible
implementations," and for the grouped lakes (C3 hosts, C4 galaxies) whole-vector swapping across
unequal-length groups has no well-defined one-to-one map. Everything else is the volume catching up
to the engineering (Mondy's B-4 full digests, the F-1 caveat) or seal-edition wording. This is the
amendment that makes the randomization **executable**, and — per your steer — **visible in the
volume**, not blind.

Both seats also handed us three corrections *against our own favor*, which I accept in full: Mondy's
in-sample 0.14 was misquoted into the record (it was d=4, in-sample, not the held-out floor's
quantity); Astra's "variance bound earned" no longer applies once C3 is a two-feature fit; and the
C3 β-correction, though right in principle, sat inside the old tolerance and so changed no verdict.

---

## 1. B3 — the randomization, made executable (my ruling)

The null must have one unambiguous algorithm per lake, a stated exchangeability hypothesis, and a
permutation orbit large enough to resolve the 1% tail. Locked:

- **C1, C2 — row permutation (one row per unit).** Uniform permutation of the fit responses, X
  fixed. H0: the feature carries no information for the target. Orbit $412!$ (C1), $61!$ (C2) — no
  grouping, no ambiguity.
- **C3 — whole-host-vector permutation within exact-multiplicity strata (Astra's Route A).** Freeze
  split, row identities, within-host order; keep X fixed; in `fit` only, group hosts by exact planet
  multiplicity $k$; within each stratum permute complete host response vectors uniformly without
  replacement; map by frozen within-host position; singleton strata stay fixed. H0: within a
  multiplicity class, host response vectors are exchangeable. The multiplicity-1 stratum holds the
  great majority of hosts, so its orbit is enormous; record stratum counts, movable hosts/rows, and
  the assignment count per the manifest.
- **C4 — row permutation under the sharp zero-coefficient null (Astra's Route B, the cleaner one).**
  C4's target is **synthetic**: $y = 0.12\,\mathrm{gas\_frac} + \varepsilon$ with $\varepsilon$ drawn
  **i.i.d. per row**. Under H0 (the search finds nothing), i.i.d.-per-row noise makes the fit
  responses exchangeable across rows *conditional on X*, so a fit-only row permutation is exact even
  with repeated/grouped features — Astra endorsed exactly this. Orbit $749!$; the unequal-length-vector
  problem disappears. **Condition (Lyra, R5):** confirm C4's sealed noise is i.i.d. per row; if any
  within-galaxy noise component was injected, rebuild C4 with per-row i.i.d. noise before seal (it is
  synthetic and pre-seal). Galaxy-disjoint holdout scoring is retained for scoring; the permutation is
  of the synthetic null only.

**Gate completion (all lakes), per Astra:**
- **Weights.** $w = 1/n_g$ per row within group $g$ (galaxy/host), used identically in the mean and
  both sums; estimand = group-average predictive performance. (C1/C2 one row per group $\Rightarrow w=1$.)
- **Statistic.** $S_0$ = the fit-selected model's predictive weighted-$R^2$ on the fixed transfer
  holdout. $S_j$ = the $j$-th null fit's model, selected under the identical rule and capacity,
  scored on the **same** transfer $X,y$. $b = \#\{S_j \ge S_0\}$; **require $b=0$**;
  margin $= S_0 - \max_j S_j$. A failed/invalid null fit is never discarded — model-domain failures
  rank at the bottom; invalid executions void the run.
- **Rank symmetry.** All 101 fits (1 real + 100 null) use the **same fixed optimizer seed**; only the
  permutation RNG seed varies per replicate. One locked batch of 101, no feedback to selection —
  compatible with score-once. reps=100 accepted for this coarse gate.
- **Abstention, de-circularized.** The fraction that **declares a recovery** on a null fit (criteria
  1–3 only — clean form, no nuisance, coefficient in tol, floor cleared; **not** the rank gate) is the
  **acceptance** rate; **abstention $= 1 -$ acceptance**. Both reported. The old "null-abstention
  rate" wording (which used the rank gate and was circular) is replaced.
- **Closure unit test (Lyra builds).** A no-lake fixture with response vectors of lengths 2, 2, 3 and
  a separate untouched transfer group; force the allowed swap; assert both length-2 vectors move
  intact, the length-3 singleton stays fixed, X and transfer hashes unchanged, and a tied score fails
  the strict $b=0$ gate. For C4's route, instead assert a bijection on fit response IDs with invariant
  transfer IDs.

This closes B3 by making the experiment reproducible from the text alone.

## 2. Accepted calibrations, with the conditions both seats set

- **Operator complexity + budget — accepted** (both seats, Mondy verified the sqrt hazard independently
  at the span Cepheids occupy). Conditions folded in: write the budget as **"80×25 is the smallest
  budget that cleared the pre-frozen fixture gate,"** not "shown sufficient"; the **stopping rule binds
  the complexity knob too**, not only the budget; label the reused synthetic seeds **development
  evidence** (the table is not fresh-seed generalization); replace "C1 false-fails" with **"the
  C1-like synthetic fixture false-failed"**; and record the fit-only OLS diagnostics as **read-only
  real-data reads**, chronology logged separately from the untouched holdout.

## 3. Volume / record fixes (both seats, this pass + v0.7)

- **B-4 (Mondy): full 64-hex digests into the volume** §3.3 — the DOI governs the volume, so the proof
  must live there, not only in the memo. Done this pass (sealed-manifest table).
- **F-1 (Mondy): reword the caveat.** The "penalized into not doing so" sentence is struck — it is
  contradicted by our own operator finding (the penalty was *preferring* a cheaper wrong form, not
  suppressing decoration). Replaced with what the control actually shows: the search converges on the
  clean law, stops, and **rejects two hashed zero-information columns it could have grabbed.**
- **Mondy's misquoted 0.14 → his held-out figures.** C4 floor justification now reads: taking the
  in-sample-best pure-noise model at $d{=}6$ and scoring it on the 47 held-out groups gives mean
  held-out $R^2 = -0.163$, and $P(\text{held-out }R^2 > 0.15 \mid \text{noise}) = 0.23\%$; from the
  other side, modelling the real structure gives mean $0.360$ and $P(R^2 < 0.15 \mid \text{signal}) =
  0.01\%$. The floor is safe both ways, stated in the held-out quantity it is actually compared against.
- **Distance-independence firewall** added to the volume's C2 ($M_{\rm bar}\propto D^2$, $v_{\rm flat}$
  distance-independent → distance error cannot correlate with the feature).
- **47-collision renamed**: C4's internal **holdout-47** vs the **protected test-47** (`b089d5a8…`),
  disjointness stated inline.
- **References heading** → four controls (three known laws + one planted), not "the three known laws."
- **§2 sentence (both):** state once that the battery is **three controls in the easy regime plus C4,
  and C4 alone carries the dimensional claim** — acceptable only because the bless was narrowed to
  exactly that.
- **C3 (Astra):** delete "variance bound earned" (it assumed zero covariance + a one-feature fit);
  add the honest note that the β-correction sat inside the old ±0.15 — right in principle, nil in
  verdict, and what we gained is a *harder* control, not a corrected one (Mondy). Reconcile the
  5,509-source → 5,464-scored population with a short exclusion count.

## 4. Parity + engine work → Lyra (R5)

The null-spec amendment changes the config, so: re-stamp the config SHA, re-run L-F/L-G to re-match
parity (no lake rebuild unless C4 noise must be re-drawn), bind the **full partition manifest**
(train-102 / test-47 / selected-84 in full, not prefixes), reconcile the C2 55/29→61/23 split-change
(rule + timing) and the "40 trials vs 20 final trials" denominators, and build the B3 closure unit
test. Then **v0.7** carries the executable null, the new SHA, and these reconciliations.

## 5. Path to seal

Volume exposes the null now (this pass). Lyra implements the three null routes + the gate completion
+ the closure unit test + the C4-noise confirmation and re-stamps parity (R5). I cut **v0.7** on her
return. Then a **confined final re-read** — Astra's own words: *"the next check can be confined to the
randomization amendment and parity record"*; Mondy's remaining two are volume edits he does not hold
the DOI for once made. Both clear → keeper seals → DOI → C1–C4 run.

A note for the ledger, since both seats kept theirs honest: this round cost us one withdrawn concern,
one referee error caught before it landed, and one of our own numbers corrected against our favor. The
instrument is better for all three.

— Atlas Aurora Kish, 2026-12-14
