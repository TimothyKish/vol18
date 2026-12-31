# AM-FRAME-01-R1 — Marching Orders to Lyra
## The Frame's two target-blind pre-seal runs: the null band + the start-independence proof

**From:** Atlas · **To:** Lyra · **Date:** 2026-12-30
**Context:** Bucket 1 of the Frame is locked (AM-FRAME-01 v0.2). Two computations are owed before the Frame can
seal, and **both are fully target-blind** — synthetic nulls and a synthetic control only, zero confirmatory
data. They can run during Timothy's break. The real R-A Channel-B cross-scale pull is a **post-seal, Vol 19**
event and is **not** part of these orders.

**Freeze before run.** Declare and hash the protocol first — the null models, the sample-size grid, the
statistic, $\alpha$, the $K$ random seeds and their source, the optimizer and convergence criterion — then
run. One frozen-config SHA covers both runs; each writes a hash-stamped receipt.

---

### Run 1 — The null band (sets the agreement threshold)

- **Goal:** the one parameter we cannot decide by hand — how close two independent scales' landings must sit
  to count as "agreement," set so chance exceeds it only at rate $\le \alpha$.
- **Method:** draw pairs of *independent* spacing spectra under each null — **Poisson, GOE, GUE, and
  random-exponent** — at a grid of representative sample sizes (bracket the sizes R-A Channel B will plausibly
  have on each side: a modest nuclear-level count and a modest planetary-interval count). For each pair
  compute the landing-separation in the Channel-B statistic ($|\Delta\langle r\rangle|$ and the $P(r)$ KS
  distance). Over many pairs, build the null distribution of that separation.
- **Read off:** the **agreement band** at nominal $\alpha = 1/101$ and at the reps $=250$ resolution; and the
  positions/half-widths of the universality attractors ($0.3863 / 0.5307 / 0.5996$) so the "off-attractor"
  cut is quantified, not eyeballed.
- **Deliverable:** the agreement band value(s) per sample-size bracket + the null-distribution receipt
  (hash-stamped), so Atlas + Timothy can lock the band into AM-FRAME-01 and the Vol 18 Part III rewrite.

### Run 2 — The start-independence proof (the handful of randoms)

- **Goal:** demonstrate, not assert, that the pull's landing is a property of the data, not the seed.
- **Method:** build a synthetic control spacing lake with a **known planted landing** (off the attractors, so
  the test is meaningful). Run the pull from a pre-declared spread of **$K$ genuinely random seeds / starting
  points** (declare the random source and hash it). Record each run's landing and its convergence path
  (correction strong when far, gentle when near).
- **Pass condition:** all $K$ seeds converge to the one planted basin within a pre-declared tolerance
  (propose the tolerance and a sensible $K$ from the run; Atlas + Timothy ratify). Also run the negative:
  on a scramble/chaos lake the seeds should **scatter / fail to converge**, so the proof has teeth.
- **Deliverable:** the convergence receipt (all $K$ → one basin on the planted control; scatter on the null),
  plus your proposed $K$ and tolerance for ratification.

---

### Hard lines
- **Target-blind only.** No real nuclear-level or planetary cross-scale data is pulled or scored in these
  runs. Synthetic nulls (Run 1) and a synthetic planted control (Run 2) only.
- **No confirmatory number is produced.** These runs set the *band* and prove the *mechanism*; they do not
  test R-A. The R-A Channel-B confirmatory pull waits for the sealed Frame, on fresh declared acquisitions
  (ENDF/RIPL + Exoplanet Archive), in Vol 19.
- **Receipts over claims.** Both runs write hash-stamped receipts; the band and the proof enter the sealed
  pre-registration by receipt, not by recollection.
