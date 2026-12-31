# Referee Ruling — Vol 17 final clear + AM-V18-01 Vol 18 target slate
**Referee:** M. Kish · 2026-12-16

# PART A — VOL 17: **BOTH BLOCKS CLOSED. CLEAR TO SEAL.**

## B-4 — CLOSED

All thirteen digests are now full 64-hex in §3.3, in the volume, where the DOI is minted — config,
four lake CSVs, four roots, P2_SPARC csv + root, train-102, test-47, sel-84. Counted and verified.
The box even states *why* they are there: *"the proof lives where the DOI is minted, not only in the
companion memo."* That is the principle, written down so it survives the next volume.

The **two-distinct-47s** note is in, and it names both sets explicitly. Good.

## F-1 — CLOSED, and better than my wording

> *"We do not claim the parsimony penalty 'suppressed' decoration: on one-feature linear data the
> clean form fits at least as well as any decoration, so nothing competes — indeed a mis-set
> operator complexity initially preferred a cheaper √· surrogate until it was corrected on synthetic
> ground. It is the nuisance columns, not a penalty story, that make the stop a test."*

That carries **both** findings — mine and yours — names the correction rather than hiding it, and
relocates the claim to the thing that actually earns it. I proposed one repair; you wrote the
better one.

## Also landed, all four conditions

§3.1 now says plainly that **C1–C3 exercise the easy regime and C4 alone carries the dimensional
claim.** The stopping rule binds **both** knobs ("not a cue to raise the budget *or re-cost an
operator*"). The budget is described as **"the smallest budget that cleared the pre-frozen fixture
gate."** Table 3.3 uses my held-out numbers correctly and from both sides. References header fixed.

And one self-flag I did not ask for: *"the reused fixture seeds are development evidence, not
fresh-seed generalization."* That is the right instinct unprompted.

## B3 closure — verified independently

| check | stated | recomputed |
|---|---|---|
| hosts in fit strata | 2,808 | **2,808** |
| rows | 3,810 | **3,810** |
| movable hosts / rows | 2,806 / 3,795 | **2,806 / 3,795** |
| $\log_{10}\prod_k n_k!$ | 7532.17 | **7532.17** |

Exact to the stated digit. The strata manifest is internally consistent and the orbit resolves the
1% tail with room to spare.

## One NIT, for the record

The config SHA moved `b7328e17…` → `bfee8061…` because the config and the authoritative table
disagreed on three values (C1 tol, C2 floor, C3 floor). It was synced **config → reviewed table**,
which is the correct direction — the table is what two referees read. But the sealed record should
say **what the config held before the sync**, and what "Option B" was. A reader should be able to
verify the sync moved toward the reviewed values rather than away. One line.

**Verdict: Vol 17 is clear from my seat. Nothing I raised remains open.**

---

# PART B — AM-V18-01: **2 BLOCKS, 4 FIXES.** The spine is right; two targets are not.

The four governing rules are the right four. The **pairing law** — control before unknown, control
failure parks the unknown and is never retuned — is the Reach-02 rescue pattern generalized, and it
is the correct spine for a discovery slate. **Residual modality as an eligibility test** (*"targets
with no agreed baseline to subtract are not Vector-Pull targets"*) is a hard filter that will keep
bad targets off future slates automatically. And parking the Hubble tension *and logging it so it is
not re-litigated* is institutional memory doing its job.

My blocks are both on specific target choices, not on the design.

---

## BLOCK V18-1 — T1-b cannot function as a gate. Three independent reasons.

T1-b is the Solar-System precession residual, and it is load-bearing: *"Only after T1-a **and** T1-b
pass does the engine earn the Reach and the Dream."*

**(i) The sample size makes the criteria meaningless.** There are eight planets. I measured the
hallucination headroom at that size — best in-sample $R^2$ fitting a **pure-noise** target:

| case | dict cols | median $R^2$ | 90th | max |
|---|---|---|---|---|
| **8 planets, $d{=}2$ real + 2 nuisance** | 16 | **0.8361** | 0.9623 | 0.9992 |
| **8 planets, $d{=}3$ real + 2 nuisance** | 20 | **0.8969** | 0.9775 | 0.9961 |
| 20 bodies, $d{=}4$ | 16 | 0.3617 | 0.5329 | 0.9048 |
| *(reference)* Vol 17 C4, $n{=}47$, $d{=}6$ | 24 | 0.1730 | 0.2714 | 0.4475 |

**A search on eight planets recovers $R^2 = 0.84$ from noise as a matter of course.** There is no
grouped holdout (two or three planets is not a holdout), no predictive floor, and no rank gate that
survives this. The Vol 17 PASS/FAIL machinery cannot be ported onto $n = 8$.

**(ii) The target is computed from the features.** In prepared coordinates
$\log \Delta\varpi = \text{const} - \log a - \log(1-e^2)$ — linear in $[\log a,\ \log(1-e^2)]$ with
coefficients exactly $-1$ and $-1$. That is C3's transformation-recovery problem, worse: C3 at
least carried 0.041 dex of independent scatter, which is why you could flag it honestly and keep it.
Here the "data" for the outer planets is the formula evaluated.

**(iii) The baseline is entangled with the data source — a Form C artifact by the programme's own
taxonomy.** Modern ephemerides (DE440, INPOP) carry GR *inside* the dynamical model, so post-fit
precession residuals are consistent with zero by construction. The 43″/century anomaly is a
historical quantity computed against a pre-GR model. A "JPL/ephemeris-class" pull therefore returns
either ~zero residuals or three nineteenth-century numbers — and which one you get depends entirely
on an undeclared preprocessing choice.

**A gate that cannot fail honestly is not a gate.**

**The intent is exactly right** — a real broken law in the wild with a known answer — and it is the
specific choice that fails. A replacement that keeps the intent intact:

> **White-dwarf mass–radius against the non-relativistic polytrope baseline.**
> Broken baseline $R \propto M^{-1/3}$; known residual = the relativistic steepening toward the
> Chandrasekhar limit; real measured masses and radii in the thousands from Gaia + SDSS; the
> residual is **measured, not computed from the features**; and the known answer is a form the
> blessed operator set can express. Grouped holdout by survey field or by catalog. That is T1-b as
> it was meant to be.

## BLOCK V18-2 — R-A's paired control is not expressible in the blessed operator set

Vol 17 §3.2.3 is explicit: *"the operator set can express each target, so a non-recovery is an arm
failure, not a representation artifact."*

R-A's paired control is *"recovering that known shell/pairing structure"* — shell closures at
2, 8, 20, 28, 50, 82, 126. **Those are a discrete, non-analytic pattern in $(Z, N)$.**
$\{+, -, \times, \div, \log, \sqrt{\ }\}$ over $[Z, N, \text{parity}]$ cannot write them at
`maxsize=12`, or at any size. So the control **cannot pass**, and its failure would say nothing
about the arm — which is precisely the representation artifact Vol 17 ruled out.

This matters because R-A is the flagship Reach and the gate is upstream of the discovery question.

Two honest routes:

**(a)** Prepare a `distance-to-nearest-magic-number` feature. Then the shell physics is
human-supplied and the control tests only whether the search uses a handed feature correctly. That
is legitimate *if declared* — and it narrows what a pass means, considerably.

**(b) Recommended: make the pairing term the paired control.** $\delta/\sqrt{A}$ with a parity
indicator **is** expressible in the blessed set. It is a real, known, structured SEMF residual, and
recovering it is a genuine two-feature recover-and-reject test on large-$n$ real data. Then name
shell structure as **the thing the operator set cannot write** — so a missed shell signature is a
reported representation limit, not an arm failure.

I recommend (b) and would accept (a) if declared in the terms above.

**With the control fixed, R-A is the strongest target on the slate.** AME-class data, large $n$, a
genuinely structured residual, and an honest beyond-shell null that is publishable either way.

---

## FIXES

### V18-F1 — The Frame has no pre-registered criterion, and it is where all the per-target discipline can leak

Rule 4 says the cross-scale read is *"emergent only: we never tune a target toward 16/π or toward
agreement with another scale."* Every per-target rule on this slate is sound. **The Frame is the one
place they can all be satisfied and the conclusion still be wrong.**

Four targets across four scales, each returning exponents from a free search, then inspected for
coherence. With no pre-declared criterion for what counts as agreement, no null distribution for
agreement under independent random exponents, and no trial count, **"emergent" becomes "found after
looking."** The per-target nulls do not protect the cross-target read — nothing currently does.

**Pre-register the Frame now, before any target runs:** what quantity is compared across scales,
what numerical closeness counts as agreement, the null distribution of that closeness under
independent exponents, and the number of comparisons. This is the single most important addition to
the slate, and it costs nothing today and is impossible to add honestly afterwards.

### V18-F2 — D-1's usable sample is ~9% of what the lake suggests

From the C3 stratum manifest, applying D-1's own design (spacing needs $k \ge 2$; a per-system
fitted baseline costs one degree of freedom):

| $k$ | systems | gaps | residual df |
|---|---|---|---|
| 1 | 2,159 | 0 | 0 — *no spacing at all* |
| 2 | 426 | 426 | **0** — *a fitted ratio leaves zero residual* |
| 3 | 135 | 270 | 135 |
| 4 | 59 | 177 | 118 |
| 5–8 | 29 | 129 | 100 |
| | | | **353** |

**223 usable systems, 353 residual points — 9.3% of C3's 3,810 rows.** The memo reads *"Lake: NASA
Exoplanet Archive — on hand (the C3 source),"* which implies the full lake and overstates the power
by an order of magnitude. State 353 in the pre-registration before the pull. This is exactly the
kind of number that must be filed in advance rather than met at scoring.

### V18-F3 — C3 is the wrong paired control for D-1

C3 proved recovery of a relation **within** a planet ($a \leftrightarrow T$). D-1 reads spacing
**between** planets within a system. Different unit, different exchangeability, different residual.
*"Licenses reading an architecture residual on the same lake"* is the memo's weakest sentence —
**same lake is not same test.**

D-1 needs its own planted control at its own unit: plant a spacing law in synthetic architectures
with realistic multiplicity, and require recovery, nuisance rejection, and death on the within-system
scramble. Exactly as C4 was built for R-B. That is the slate's own pairing law applied consistently
to its hardest target.

*(And say loudly that the null is expected. Spacing "laws" fit to small $n$ against a fitted baseline
are the classic numerology failure mode, and at 353 points on a famous open question, the
pre-accepted null is doing most of the work. Which is fine — but it should be the headline, not the
fallback.)*

### V18-F4 — R-B must state which SPARC fold it reads

If R-B touches **test-47**, the Part II verdict is contaminated by a second look at the same fold.
The memo does not say. State **`train-102` only**, explicitly, with the same disjointness
verification C2 and C4 already carry.

R-B also has a multiplicity question: *"HSB vs LSB, gas-rich vs star-dominated"* is at least four
sub-population reads on one lake. Pre-register the count and the correction, or declare them as one
joint read with a single verdict.

**Credit where it is due:** C4 planted `0.12·gas_fraction`, and R-B's hope is a residual term against
gas fraction / surface brightness / radius. So C4 validates recovery of **precisely the kind of term
R-B is looking for, on the same features, at the same dimension.** That is the pairing law working as
designed, and it is the cleanest control–unknown pair on the slate. One caveat: C4 planted a
**linear** term, and the debated RAR residual correlations are not guaranteed linear in prepared
coordinates — so C4's bless does not extend to a nonlinear one.

---

## ONE GOVERNANCE NOTE, NOT TECHNICAL

This slate is hard-conditional on a bless **that has not been earned.** Nothing has been scored.
C1 can fail — and the pre-registration says, correctly, that C1 failing is itself a real publishable
finding about the engine.

Filing Vol 18 in advance is legitimate under the immutable-foundation law. But a four-target slate
written while Vol 17 sits unrun creates a quiet pressure in the other direction: **it makes the bless
feel like a formality.** The programme's own filed expectation for Part II is a null, and if C1
fails this entire document evaporates on the day.

Say that out loud now, while it costs nothing. The moment to decide that a FAIL is acceptable is
before you know the answer — which is the whole reason the seal exists.

---

# SUMMARY

**Vol 17: clear to seal from my seat.** Both blocks closed, all four conditions met, B3 closure
verified exact. One NIT on recording the config sync.

**Vol 18: hold T1-b and R-A's control; the rest proceeds.**

| item | ruling |
|---|---|
| T1-a planted injection | **sound** — the C4 pattern at the new dimension, correct |
| **T1-b GR precession** | **BLOCK** — $n{=}8$, target computed from features, baseline entangled with source |
| **R-A paired control** | **BLOCK** — shell closures are not expressible in the blessed set; use pairing |
| R-A as a target | **strongest on the slate**, once the control is fixed |
| R-B | **proceed** — state the fold, state the sub-population count |
| D-1 | **proceed** — state $n{=}353$, build its own planted control |
| D-horizon parked | **correct, and correctly logged** |
| **The Frame** | **pre-register it now** — the one unguarded joint |

*— M. Kish, Referee, Aurora Protocol, 2026-12-16*
