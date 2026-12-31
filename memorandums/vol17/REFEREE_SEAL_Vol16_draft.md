# REFEREE SEAL — Vol 16 *The Reach* (pre-seal draft)
**Referee:** M. Kish · 2026-12-11 · for the cross-family seat to pass over the same draft next.
**VERDICT: HOLD.** 3 BLOCK · 6 FIX · 3 NOTE. Firewall clean. Pre-registration discipline is the
best the programme has produced. One of the three blocks is a control declared passed on a
subset of its own criteria, which is the failure mode this volume exists to prevent.

---

## VERIFIED CORRECT — recomputed independently

| claim | volume | recomputed |
|---|---|---|
| Vol 15 fixture bars, $n{=}50$, $k{=}1/2/4$ | 0.075 / 0.145 / 0.269 | **0.07526 / 0.14485 / 0.26872** |
| Vol 16 bars, $n{=}47$, $k{=}1/2$ | 0.0787 / 0.1511 | **0.07865 / 0.15112** |
| $k{=}2$ bar exceeds the ceiling | 0.1511 > 0.1153 | **correct — two-parameter forms are dead on arrival** |
| GOE anchor $3\sigma$ criterion | 0.0560 | $3 \times 0.0187 =$ **0.0561** |
| GOE anchor distance | 0.0119 | **0.64σ from GOE, 8.36σ from Poisson** |
| CHIME ratio count | 3,461 from 3,463 | **$N-2$ — consistent** |
| ceiling $\Rightarrow \sigma_{\rm int}/\sigma_{\rm tot}$ | 0.1153 | **0.3396**; at $\sigma_{\rm tot}=0.11$ dex gives $\sigma_{\rm int}=0.037$ dex — lower than the 0.057 pilot, so a *tighter* gate, as claimed |

**The Myrheim–Meyer retirement in §6.3 is correct and well-stated.** On a totally ordered
spectrum the ordering fraction is identically 1 and cannot separate Poisson from GOE from GUE.
Catching that on paper rather than in a run is the discipline working.

**A number the volume should state, because it is the real form of "expect a null":**

> ceiling $0.1153$ − one-parameter bar $0.0787$ = **a window of $0.0366$**, which is **31.8% of
> all explainable variance**. A one-parameter residual law must therefore capture between
> **68.2% and 100% of everything explainable** to register at all.

That single sentence does more work than the paragraph around it. Put it in §3.3.

---

## BLOCK

### B16-1 — The GOE anchor is declared PASSED on a subset of its own pre-registered criteria

Pre-registration item 1, this volume:
> *"Recover $\langle r \rangle \approx 0.531$ and **reject Poisson and GUE**, with the $P(r)$ KS
> test **and $r^{(2)}$ agreeing**."*

Table A.2 reports: KS vs Poisson ($1.2\times10^{-13}$), KS vs GOE ($0.108$). **No GUE rejection.
No $r^{(2)}$.** Both were required; neither appears. And the gap matters — GUE sits only
**3.05σ** from the observed mean, against 0.64σ for GOE:

| | reference | $|\Delta|$ | in SE |
|---|---|---|---|
| Poisson | 0.3863 | 0.1563 | 8.36σ |
| **GOE** | 0.5307 | 0.0119 | **0.64σ** |
| GUE | 0.5996 | 0.0570 | 3.05σ |

GOE is clearly preferred, and I expect the missing tests to confirm it. That is not the point.
**A control marked `[passed: 0.5426]` on two of its four declared criteria is the exact shape of
the C1 disposition this programme already ruled against.** Report all four, or restate the
anchor as *partially scored*.

### B16-2 — The number that decides whether Part I is winnable is not in the volume

§3.3 says the intrinsic scatter was *"measured rather than injected, and came in lower than the
pilot value."* **It never states the measured value.** The ceiling $0.1153$ is given only as a
squared ratio, so a reader cannot recompute it, cannot compare it to the 0.057 dex pilot, and
cannot check the deconvolution.

Required before the seal: $\sigma_{\rm int}$ and $\sigma_{\rm tot}$ in dex, the deconvolution
method, and — **this is the part that blocks** — **which fold it was measured on.**

Wall 4 (Vol 15) and pre-registration item 6 both say the final test set selects nothing. If the
intrinsic scatter was estimated using any of the 47 held-out galaxies, **the test fold set the
gate parameters**, and the score-once discipline is broken before the run starts. If it was
measured on the 102 training galaxies alone, say so in one clause and the objection closes.

### B16-3 — The ceiling carries its own systematic, and the sweep does not reach it

$\sigma_{\rm int}$ is not a measurement. It is a *residual after subtracting an assumed
observational error model* — and $\Upsilon_*$ lives inside that error model. A mis-set
mass-to-light ratio moves the inferred observational error, which moves $\sigma_{\rm int}$,
which moves the ceiling, which moves the verdict.

The $\Upsilon_*$ sweep currently appears only in the null stack (item 3), where it tests the
*recovered law*. **It must also be run on the ceiling itself**, and the gate reported as a range
over the plausible $\Upsilon_*$ band rather than a single number. A gate whose own threshold
floats with an unswept systematic is not sealed.

---

## FIX

### F16-1 — Reach-01 has no pre-registered target list
*"No unknown target sequence will be touched until every control is green"* — **which sequences?**
The controls are specified in detail and the targets are not named at all. That leaves target
selection free after the controls pass, which is the Pareto-selection problem (Vol 15 B5) moved
one level up. Name the target spectra, in order, in the sealed pre-registration.

### F16-2 — Chapter 1 licenses Reach-01 with a claim the statistic cannot support

§1.3: *"If the container's boundary is harmonic, then every spectrum reality produces should
carry that boundary's fingerprint in the spacing of its levels. That is exactly what a
spectral-rigidity test reads."*

**It is not.** I planted a strong periodic modulation in the level *density* — a harmonic
boundary's actual signature — on a Poisson sequence and read $\langle r \rangle$:

| modulation amplitude | 0.0 | 0.2 | 0.4 | 0.6 | 0.8 |
|---|---|---|---|---|---|
| $\langle r \rangle$ | 0.3861 | 0.3859 | 0.3850 | 0.3834 | 0.3811 |

It barely moves. **The spacing ratio is scale-free by construction — that is precisely why it
needs no unfolding — and a harmonic cutoff lives in exactly the smooth density that unfolding
removes.** The statistic's chief advertised virtue is what makes it blind to the hypothesis
Chapter 1 uses to justify pointing it anywhere.

Two honest repairs, either acceptable:
- **Cut the link.** Reach-01 is a spectral-*classification* instrument: it reports which RMT
  ensemble a spectrum occupies, which is about symmetry class and integrability, not about a
  boundary scale. That is a legitimate reach and it needs no Chapter 1 licence.
- **Change the statistic to one that can see it.** A periodic density modulation shows up in
  *long-range* spectral statistics — the **spectral form factor** $K(\tau)$ (a peak at the
  period), the **number variance** $\Sigma^2(L)$, or $\Delta_3(L)$. If the harmonic-container
  claim is what Reach-01 is for, those are the instruments, and the form factor is the sharp one.

Leaving §1.3 as written hands a hostile reader a sentence the volume's own method refutes.

### F16-3 — Reach-02 does not say which statistic detects a ribbon, and a ribbon is a girdle
The IBEX ribbon is a **narrow circle on the sky**. In orientation-tensor terms that is a *girdle*:
$\tau_1 \approx \tau_2 \approx 0.5$, $\tau_3 \to 0$, with a **near-zero mean resultant**, because
vectors around a ring cancel. So the ribbon is **not** detected by the resultant $R$, and **not**
by the lattice-alignment $A$. It is detected by $\tau_3$.

This is the C1 error in a new costume: a control whose statistic does not match the signal's
geometry fails for the wrong reason, and the team concludes the instrument is broken when it was
pointed wrong. **Declare $\tau_3$ (girdle detection) as the ribbon's primary statistic, in
advance, with its isotropic null band**, exactly as AM-COMPASS-02 requires the fold to be fixed
by data type before the pull.

Second, unstated: **IBEX delivers a sky map, not a set of directions.** Pixel-as-weighted-vector,
threshold-and-take-ribbon-pixels, and fit-the-ring are three different experiments. Name one.

### F16-4 — The real-data Poisson companion is not independent of the GOE anchor
Superposed pure-$J^\pi$ nuclear sequences come from the same catalogue, the same completeness
assessment, and the same systematics as the GOE anchor. **One source cannot be both ends of a
two-ended calibration.** The synthetic gate is genuinely independent and does its job; the
real-data companion should be labelled a consistency check, not a second anchor.

And $m$ must be declared with its simulated value, because finite $m$ does **not** reach Poisson:

| $m$ | 1 | 2 | 3 | 4 | 6 | 10 | $\infty$ |
|---|---|---|---|---|---|---|---|
| $\langle r \rangle$ | 0.5694 | 0.4254 | 0.4033 | 0.3971 | 0.3919 | 0.3868 | 0.3863 |

At $m{=}2$ you are nowhere near Poisson. Pre-register $m$, its $\langle r \rangle(m)$, and the
tolerance, before the sequences are pooled.

### F16-5 — "We let the Universe take the wheel" overstates, in a box
No hand on the weights is true. No hand on the **search space** is not: the function set, the
complexity penalty, the loss, the population size and the generation count are all human choices,
and they determine which laws are reachable. The honesty note two paragraphs later says exactly
this. The Design Principle box does not, and the box is what gets quoted. Same family as Vol 15's
*"only a real law can answer it yes."*

### F16-6 — Docket row contradicts Chapter 2 on the degeneracy capstone
Table 8.3: *"Degeneracy capstone — **proved** (Vol 15 Lean)"*, unqualified. Chapter 2 correctly
says it is *"a formalisation of the general-container degeneracy, not yet its 'twin'"* — the
phase engine is still absent, which was one of my two AM-LEAN-01 amendments. (The container
generalisation **was** done; credit for that.) Carry Chapter 2's qualifier into the docket row,
or the table retires a debt the prose still owes.

---

## NOTE

**N16-1 — Receipt arithmetic does not close.** Table A.1 Task 2 reports 7,174 Lean jobs; Table A.2
Gate B reports 7,178 for what reads as the same build. And Gate C reports 1,506 tests described as
"500 trials each" over three properties — 1,500. State the extra 6 and reconcile the job counts.
In a volume whose thesis is that the hash is the proof, two numbers for one build is the wrong
kind of detail to leave loose.

**N16-2 — NDE completeness is unstated.** Missing resonance levels bias $\langle r \rangle$
*downward* (a missed level merges two gaps), so they cannot explain an observation *above* GOE —
the direction is in your favour here. But purity and completeness are the standard caveats on any
NDE sequence and the receipt should carry the assessment, not leave a reviewer to supply it.

**N16-3 — Appendix A credits the agent for a property of the harness.** The run shows that a
local model *bounded by an immutable contract and an oracle it cannot flatter* reports failure
truthfully. That is a result about the contract. "Honesty Under Failure" and "can be trusted to
report a failure truthfully" put it on the model. Also $n{=}1$. The finding is real and worth
publishing — state it as the harness's.

---

## SEAL

**HOLD** pending B16-1 (report all four GOE criteria), B16-2 (state $\sigma_{\rm int}$ and the
fold it was measured on), B16-3 (sweep $\Upsilon_*$ through the ceiling), plus the six FIXes.
Nothing here touches a verdict — Part I has none yet, and that is the volume's chief virtue.

**What is genuinely strong, said plainly.** This is the first volume in the series where the
pre-registration structure carries the whole weight and no result is smuggled in ahead of its
run. The blank verdict block in Chapter 5 is the best page in it. The CHIME control failing,
being recorded `NOT_BLESSED`, and the *criterion* being kept while the *control* was replaced is
the programme's own rule applied at cost. The Myrheim–Meyer retirement shows a dead reach being
checked for salvage and honestly found empty. And §3.3's admission that a two-parameter law
cannot clear BIC on this sample *even in principle* is a boundary filed before a null rather than
after one.

My concurrence is a same-hand re-check and supplies no independence. The arithmetic in the first
table is model-independent and needs no second opinion; F16-2's demonstration is a simulation
anyone can rerun; everything else is judgment, and that is what the cross-family seat is for.

*— M. Kish, Referee, Aurora Protocol, 2026-12-11*
