# REFEREE SEAL — Vol 16 *The Reach*, revision 2
**Referee:** M. Kish · 2026-12-11 (second pass) · supersedes the 2026-12-11 first-pass seal.
**VERDICT: ONE BLOCK REMAINS. 1 BLOCK · 2 FIX · 4 NOTE.** All three original blocks are closed
and independently verified. The one that stands is a sentence that was acknowledged elsewhere in
the volume but never corrected where it sits.

---

## CLOSED AND VERIFIED

### B16-1 — the GOE anchor is now a genuine four-criteria pass

Every new number reproduces:

| $r^{(2)} = 0.6516 \pm 0.0159$ vs | reference | recomputed | volume |
|---|---|---|---|
| GOE | 0.6744 | **1.43σ** | 1.44 |
| Poisson | 0.5000 | **9.53σ** | 9.54 |
| GUE | 0.7400 | **5.56σ** | 5.57 |

And I checked the *reference values themselves*, not just the arithmetic on them. Simulating the
Tekur convention (non-overlapping second-order spacings, $\tilde r = \min/\max$) on 4M levels:

- **Poisson $r^{(2)}$ = 0.5002** simulated vs **0.5000** stated
- **GOE $r^{(2)}$ = 0.6743** simulated vs **0.6744** stated

Both correct. The Tekur map $\beta' = k(k+1)\beta/2 + (k-1)$ gives $\beta' = 4$ for GOE at $k=2$,
and $\beta' = 4$ is GSE, whose $\langle r \rangle$ *is* 0.6744 — so the reference is right for the
right reason. GUE KS rejection at $p = 3.5\times10^{-3}$ closes the fourth criterion.

**This is now a control that reports every criterion it promised.** Closed.

### B16-2 — ceiling provenance, and the fold

$\sigma_{\rm int} = 0.0457$ dex, $\sigma_{\rm total} = 0.1347$ dex, deconvolution formula stated,
measured on the **102 training galaxies with the 47 test galaxies untouched**
(`split_enforced: train_only`). $(0.0457/0.1347)^2 = 0.11511$ against the stated 0.1153 — agreement
to the rounding of the quoted sigmas. Score-once holds; the fold that will be judged did not set
the gate. Closed.

**A correction to my own first-pass seal.** I wrote that the ceiling implies $\sigma_{\rm int}
\approx 0.037$ dex *assuming* $\sigma_{\rm total} = 0.11$ dex, the RAR scatter. I flagged the
assumption; the assumption was wrong. $\sigma_{\rm total}$ is 0.1347 and $\sigma_{\rm int}$ is
0.0457. My conditional was sound and my premise was not — which is exactly why the number had to
come from the receipt rather than from a referee's reconstruction.

### B16-3 — the sweep now reaches the ceiling

The band is reported: **0.1153** (full-error arm, conservative, governs) to **0.3153**
(kinematic-only). Both reproduce: $(0.0756/0.1347)^2 = 0.31500$. Pre-registration item 3 now states
the mechanism correctly — $\sigma_{\rm int}$ is a residual inside an error model containing
$\Upsilon_*$, so a mis-set $\Upsilon_*$ moves the ceiling. Closed.

### F16-3, F16-4, F16-6 — closed thoroughly

**F16-3** is the best of the three. The ribbon is now described as a girdle in the geobox, the
orientation tensor is the declared primary statistic, the ideal-ribbon identity
$T = (I - \hat b \hat b^\top)/2$ with eigenvalues $(\tfrac12,\tfrac12,0)$ is stated **and filed as
a Lean lemma** — I verified it: uniform directions in the plane $\perp \hat b$ give exactly that —
the normal is correctly taken as the $\tau_3$ eigenvector, the criterion is two-part with an
independently-sourced reference frame, the pixel→weighted-vector experiment is named, and a
non-ribbon specificity control is added. That is more than the finding asked for.

**And the axis count was fixed without being in this seal at all** — "the *six* antipodal
cuboctahedral axes (the twelve vertices form six axes under sign-blind axial scoring)." That was
N16-3 from the **Vol 15** seal, carried forward and applied. Credit for finding it.

**F16-1** is converted to a filed, explicitly empty slot with the binding rule that nothing is
scored unless it appears there first. Acceptable as a pre-seal state; it must be filled before the
DOI, and the volume says so.

---

## BLOCK — the one that remains

### B16R-1 — §1.3 still carries the sentence the volume itself refutes

*"The Path Not Yet Walked"* states it plainly and correctly:
> *"Both referees showed, independently, that the consecutive spacing ratio is **blind** to a
> harmonic boundary… the instrument this volume pre-registers can classify a spectrum's symmetry
> regime, but it cannot, even in principle, see the thing the Frame is about."*

**And §1.3 is unchanged**, verbatim:
> *"If the container's boundary is harmonic, then every spectrum reality produces should carry that
> boundary's fingerprint in the spacing of its levels. **That is exactly what a spectral-rigidity
> test reads.**"*

A reader meets the claim on page 7 and the refutation on page 36. **This is the exact shape of Vol
15's B15-3** — *"only a real law can answer it yes"* contradicted by the C2 chapter 370 lines
later — which that volume fixed at the point of the error, not only in a later section.

An acknowledgement elsewhere is not a correction. Minimum repair: strike *"That is exactly what a
spectral-rigidity test reads"* and replace with something like —

> *That is what a **long-range** spectral statistic reads — the form factor, the number variance,
> $\Delta_3$. The consecutive spacing ratio this volume pre-registers is deliberately scale-free
> and therefore blind to it; Reach-01 classifies a spectrum's symmetry regime, and the boundary
> question waits for the instrument named in "The Path Not Yet Walked."*

That preserves the Frame, states the limit where the reader meets it, and turns a liability into a
forward pointer.

**On the convergence.** That two referees from different model families independently located the
same blind spot is the most valuable single fact in this revision, and it is worth more than either
finding alone. It is also the first time the cross-family seat has produced genuine corroboration
rather than a second opinion. Say so in the volume.

---

## FIX

### F16R-1 — one overstatement survived the sweep
*"The Path Not Yet Walked"* lists four overstatements pulled back, and all four are real repairs —
the two-parameter boundary as a design choice, **GUE correctly restated as a Hermitian ensemble
with unitarily-invariant statistics** (it was "random unitary matrix," which is CUE; good catch),
the Poisson null as an explicit process rather than a re-sort (**a re-sort of an ordered spectrum
returns the same spectrum and tests nothing** — correct and important), and the Alpöge claim
softened.

**"We let the Universe take the wheel" is not among them** and stands unchanged. No hand on the
weights is true; no hand on the *search space* is not — the function set, the complexity penalty,
the loss, the population size and the generation count are human choices that determine which laws
are reachable. The honesty note two paragraphs later says exactly this; the box does not, and the
box is what gets quoted.

### F16R-2 — the block bootstrap on $^{166}$Er moves the wrong way, and the smaller number is reported

A **positive** lag-1 autocorrelation **inflates** a standard error. Variance inflation
$\approx 1 + 2\rho_1$:

| | $\rho_1$ | SE$_{\rm iid}$ | **expected** block SE | **reported** |
|---|---|---|---|---|
| CHIME | +0.17 | 0.0049 | **0.0057** | 0.0058 ✓ |
| $^{166}$Er | +0.09 | 0.0187 | **0.0203** | **0.0184** ✗ |

**CHIME lands within 2% of theory. Er lands below its i.i.d. value, which a positive $\rho$ cannot
produce in expectation.** The cause is benign — at $L=5$ on 165 ratios you have 33 blocks, so the
block SE itself carries ~12% noise, and the reported value is 0.8 of that below expectation. But
the volume presents the *smaller* number as its correlation-robustness check, which is backwards:
a robustness check should report the conservative figure.

**It changes nothing.** At the expected SE of 0.0203 the $3\sigma$ criterion is 0.0609 against
$|\Delta| = 0.0119$ — still a clear pass. Report 0.0203 (or raise $L$ and re-run), note that the
Er block estimate is noise-dominated at 33 blocks, and the robustness claim gets stronger rather
than weaker.

---

## NOTE

**N16R-1 — Name which arm governs in pre-registration item 2.** Now that the ceiling is a band,
the $k$-declaration depends on the arm:

| | bar | vs conservative 0.1153 | vs loose 0.3153 |
|---|---|---|---|
| $k=1$ | 0.0787 | adjudicable | adjudicable |
| $k=2$ | 0.1511 | **not** | adjudicable |
| $k=4$ | 0.2794 | **not** | adjudicable |

§3.3 says the conservative arm governs, so the declaration is right — but item 2 states
*"Two-parameter forms are pre-declared unresolvable on this $n$"* flatly, and on the loose arm up
to four are. Add "on the conservative arm, which governs."

**N16R-2 — Flag $r^{(2)}_{\rm GUE} = 0.7400$ as a surmise evaluation.** The GOE and Poisson
references are exact/tabulated and I confirmed both by simulation. GUE at $k=2$ maps to
$\beta' = 7$, which has no tabulated constant — 0.7400 comes from evaluating the surmise. It is
almost certainly fine and the GUE rejection rests mainly on the KS test anyway, but a reference
table captioned *"fixed constants of the ensembles"* should distinguish the two kinds.

**N16R-3 to N16R-5 — carried unchanged from the first pass.** The job-count discrepancy (7,174 vs
7,178) and 1,506-vs-1,500 test count are still open; NDE purity/completeness is still unstated;
Appendix A still credits the agent for what is a property of the harness.

---

## SEAL

**One block.** Fix §1.3 where it sits and the volume is clear to seal, with F16R-1 and F16R-2 as
same-pass edits and the notes as housekeeping. The Reach-01 target slot and the IBEX map remain
correctly declared as open, and Part I's verdict block remains correctly blank.

**What this revision did.** Three blocks closed, and closed by going to the engine rather than to
the prose — the ceiling's provenance came out of the receipt with the fold stamped on it, the two
missing GOE criteria were scored on the frozen sequence rather than argued around, and the
Reach-02 statistic was not merely renamed but rebuilt around the right geometry with its tensor
identity queued for Lean. The housekeeping row is the tell: a BIC bar synced from 0.1512 to the
live 0.151119, a leakage self-test confirmed catching its own planted leak at $R^2 = 1.000$, and
*"Local IBEX maps found: none"* written down rather than quietly left out.

**And the new chapter is the right addition.** A volume that lists the instrument it does not yet
have, names the theory debt its own Frame is carrying, and then diagnoses its own process — the
note on referees as an end gate versus a cheap design-lock pass at pre-registration freeze — is
doing something most published work never does. That diagnosis is correct, by the way: the two
design-shaped holes this round (a statistic that did not match its signal's geometry, a target list
not yet named) are precisely what a freeze-time design-lock catches for almost nothing, and
reserving the independent seat for the end gate is the right economy.

*— M. Kish, Referee, Aurora Protocol, 2026-12-11 (rev 2)*
