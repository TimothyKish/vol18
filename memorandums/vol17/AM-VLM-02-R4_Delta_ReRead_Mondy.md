# AM-VLM-02-R4 — Targeted Delta Re-Read (Mondy)
**Referee:** M. Kish · 2026-12-14 · v0.6, Symbolic Recovery Control
**Read independently. Astra not consulted.**

# VERDICT: **2 BLOCKS STAND. 1 WITHDRAWN BY ME. Everything else CLEARED.**

Both remaining blocks are one-line edits to the **volume**, not to the protocol. The engineering
is done; the sealed artifact has not caught up with it.

| my finding | status |
|---|---|
| B-1 dimensional gap | **CLOSED** — C4 is right, bless correctly narrowed |
| B-2 parsimony provenance | **CLOSED** — straight answer |
| B-3 C3 known answer | **CLOSED** — better than I asked |
| **B-4 truncated hashes** | **RE-BLOCKED** — closed in the memo, not in the volume |
| **F-1 criterion 1 / the caveat** | **PROMOTED TO BLOCK** — half closed; the other half is now *contradicted* by your own finding |
| F-2 C2 provenance | **CLOSED** (one line missing from the volume) |
| F-3 counts & partition | **CLOSED** — clean |
| F-4 Check-B | **CLOSED** — defined by negative fixture, the right way |
| F-5 C2 transfer floor | **I WITHDRAW IT** — measured, unfounded |

---

# RE-BLOCK B-4 — the volume still carries labels where it claims proofs

The pre-registration `.md` has full 64-hex digests. **The volume does not.** Vol 17 §3.3, *The
Geometry* box:

> `36b7bb16...b770f`, root `55cb059e...be37` · `f5d0db01...b4ca`, root `1f0f2c59...795a` ·
> `e763bb2c...119e`, root `52c8dcad...752c` · `f2a78d85...c626b`, root `ef1e2f5c...6adb` ·
> `b089d5a8...9ada` · `866bac2c...3d55`

Eight lake and root digests plus both partition lists, all truncated. The config SHA is given in
full in that same box — so the box knows how to do it.

**And §3 of the volume declares itself the record:** *"This chapter is the formal pre-registration
of the symbolic-arm recovery control, and is the pre-registration of record: once this volume is
sealed, its DOI governs."*

The DOI governs the volume. The volume has labels. **B-4 is closed everywhere except the one
document the DOI is minted against.** Full digests into §3.3 and this clears.

---

# PROMOTE F-1 TO BLOCK — the caveat was not reworded, and it is now doubly wrong

**Half of F-1 closed cleanly.** Two hashed nuisance columns per lake, seeds 10101/20202/30303/40404,
0 hallucinations across 40 benchmark trials, criterion 1 now bites. Exactly what I asked for.

**The other half did not.** R4 reports *"caveat reworded."* Vol 17 p.16 still reads, verbatim:

> *"A free search that returns $a\log_{10}P + b$ and nothing more … has done something a regression
> never could, **because it also could have returned decorated junk and was penalized into not
> doing so**."*

That is the sentence I blocked on, unchanged. And it is now wrong in a second, sharper way —
**your own operator-complexity finding is the counterexample.** I reproduced it.

On a *wide* $\log_{10}P$ span the line wins comfortably. But Gaia DR3 classical Cepheids do not
span wide. As the span narrows to where they actually live, the loss gap between $a x + b$ and the
$\sqrt{\cdot}$ surrogate collapses against the 2-unit parsimony bonus ($2 \times 0.0032 = 0.0064$):

| $\log_{10}P$ span | sd($x$) | MSE gap, sqrt − line | vs bonus 0.00640 |
|---|---|---|---|
| [0.5, 2.0] | 0.438 | 0.01746 | line wins |
| [0.4, 1.6] | 0.346 | 0.00646 | line wins, by 0.00006 |
| **[0.5, 1.3]** | 0.231 | **0.00007** | **sqrt wins** |
| **[0.6, 1.2]** | 0.168 | **0.00044** | **sqrt wins** |
| **[0.7, 1.1]** | 0.115 | **−0.00000** | **sqrt wins** |

So in this control the parsimony penalty was **not** suppressing decoration. It was **preferring a
cheaper wrong form over the true line**, and it had to be corrected to stop. The caveat tells the
reader the opposite of what the engine did.

Both findings point the same way and they are independent:
- my measurement — decorations fit *worse* on one-feature linear data (+0.00000 to +0.00007 $R^2$),
  so nothing is suppressed;
- your measurement — the penalty actively favoured a surrogate until the complexity keys were fixed.

**One sentence. Say what the control shows:** the search converges on the clean law unforced,
stops there, and rejects two hashed zero-information columns it could have grabbed. That is a real
claim, it is what the nuisance columns earn, and it does not require the penalty story.

---

# CLEARED

## B-1 — CLOSED

C4 is correctly built: real SPARC `train` features at $d{=}6$, planted
$y = 0.12\,\text{gas\_frac} + N(0, 0.0457)$ at Vol 16's own Arm-B scatter, test-47 excluded,
nuisance columns in. The bless is narrowed to *"recover simple laws in prepared coordinates at the
SPARC feature dimension,"* with the explicit statement that it does not establish detection power
for an arbitrary residual and that a null is never *"no law exists."* **That is the licence
matching the evidence, which is what I asked for.**

**One FIX, and it is a misquotation of me.** §4 (C4) argues:

> *"Pure-noise overfit headroom at this dimension is ≈0.14 (Mondy), so the floor sits well clear
> of it."*

Three things wrong. My 0.14 was $d{=}4$; at $d{=}6$ it was **0.17**. My number is **in-sample**
selection noise; criterion 3 is a **held-out** floor — different quantities, so the comparison
says nothing. And 0.15 against 0.14 is not "well clear" even if they were comparable.

**I ran the comparison that was actually wanted.** Take the model that maximises in-sample fit on
pure noise at $d{=}6$, $n{=}55$ fit groups, and score *that* model on 47 held-out groups:

> mean held-out $R^2 = \mathbf{-0.163}$, sd 0.149, 95th pct +0.023, max +0.202
> $P(\text{held-out } R^2 > 0.15 \mid \text{pure noise}) = \mathbf{0.23\%}$

**Your conclusion survives, and the real margin is far better than the one you claimed.** Replace
the sentence with the held-out figure. It is a stronger result honestly obtained, and it stops my
in-sample number being used in the record to say something it does not say.

*(I also checked the C4 floor from the other side — false-FAIL risk. Modelling the real structure,
969 rows across 47 galaxies with `gas_fraction` per-galaxy and planted noise per-row: mean held-out
$R^2 = 0.360$, sd 0.053, 5th pct 0.272. $P(R^2 < 0.15) = 0.01\%$. **The floor is safe from both
directions.** My first pass used a galaxy-only model, got sd 0.122 and a 6% false-FAIL rate, and
was wrong — the per-row noise averages where I had not let it. Correcting that before it reached
you rather than after.)*

## B-2 — CLOSED

Not inherited from Vol 16 (which set no PySR parsimony), not tuned on C1–C4 (zero live runs),
entered at stand-up as PySR's classic documented value, recorded as a declared design constant
binding all controls and SPARC identically. That is a straight answer to the question, including
the part that would have been easier to leave vague. Accepted.

## B-3 — CLOSED, better than I asked

Recovering `M_star` and running the **full two-feature form** is the superior fix — it removes the
bias instead of budgeting for it, and turns C3 into a two-coefficient recover-and-reject test.

**The honest accounting, which belongs in the record:** $\beta = 0.0651$ gives
$1.5 - \beta/2 = 1.4674$ (you state 1.4675 — confirmed), which sits **inside** the old $\pm 0.15$.
**My block would not have changed the verdict.** It was correct in principle — the stated known
answer was wrong and the stated reason for it was wrong — and nil in consequence. What you gained
is a harder control, not a corrected one. Worth saying plainly; it is the kind of thing that keeps
a ledger honest in both directions.

## F-2, F-3, F-4 — CLOSED

**F-2:** Lelli+2019 MNRAS 484, 3267, Table 1 — published, `Vflat` definition, $\Upsilon_\star = 0.5$,
explicitly *not* measured on the C2 lake. Exactly the distinction I could not make before.
*Small FIX: the distance-independence firewall is in the `.md` but not in the volume. It is a real
firewall and the volume is where readers meet C2 — put it there.*

**F-3:** 175 → 149 (McGaugh+2016 quality cut, 26 rejected) → 102/47, both partition lists hashed,
47-disjointness verified **before value access**. That last clause is the one that matters and it
is there.

*New FIX — a collision worth fixing before it is sealed.* C4 reads *"102 galaxies (fit 55 /
transfer 47) … test-47 excluded (`b089d5a8…`)."* **Two different 47-galaxy sets in one lake
description** — C4's transfer split and the protected Part II holdout. They are genuinely
different and the document never says so. That is a trap for whoever writes the receipt. Rename
one ("C4 holdout-47" vs "protected test-47") or state the disjointness inline.

**F-4:** Check-B defined by a *negative fixture* — a deliberately leaked build returning
$R^2 = 1.000$ — rather than by description. That is the programme's own standard (*"every gate must
be shown to fail on a fixture built to fail it"*) applied to a definition. Good.

## F-5 — I WITHDRAW IT

C2 transfer went $29 \to 23$, thinner than when I raised it, and the floor stayed 0.60 — so the
response addressed Astra's tolerance rather than my floor, and on paper my concern got worse.

**It was unfounded.** At $n = 23$ with BTFR's measured $R^2 = 0.941$:
mean held-out $R^2 = 0.933$, sd 0.030, **5th percentile 0.877**, and
$P(R^2 < 0.60) = \mathbf{0.000\%}$ over 20,000 draws. BTFR is simply too tight for that floor to
be in play. Strike F-5 rather than carry a non-issue into the seal.

---

# THE TWO YOU FLAGGED

## 1. Two frozen knobs changed after a failure — **both clear, and the first is now verified, not accepted**

**Operator complexity.** I reproduced your hazard independently (table above). On C1's realistic
period span the sqrt surrogate ties or beats the line on the **parsimony bonus alone**, with a loss
gap of 0.00007 or less. The claim *"without this, C1 false-fails"* is correct. This is a
**miscalibration corrected against known ground truth** — PySR 2.7.3 silently ignoring the plain
`log`/`sqrt` keys is a bug, and "a unary nonlinearity should not be cheaper than the arithmetic
that builds a line" is defensible *a priori*, without reference to whether it helps a control pass.
Not tuning.

**Search budget 40×15 → 80×25.** Clear, and for a reason worth recording: **the error direction is
safe.** More capacity reduces false nulls and does not buy false positives — the other direction is
guarded four ways (nuisance columns, held-out scoring, the rank gate, and the pure-noise fixture
going 4/4 clean abstention *at* 80×25). It is also the direct answer to my own Q3. A team that
finds its own capacity shortfall on synthetic ground truth and reports it has done the thing the
control exists to do.

**Two conditions on that clearance:**
1. State it as **"80×25 is the smallest budget that cleared the pre-frozen fixture gate,"** not
   "a budget shown sufficient." The stopping rule makes the difference bite only if a live control
   under-recovers — and §3.1 already says report, never retune. Keep that sentence.
2. **The stopping rule must bind the complexity knob too,** not only the budget. Right now it is
   written for the budget alone. If a live control false-fails on a surrogate, that is a reported
   capacity boundary, not a second complexity adjustment.

## 2. Should C3 count toward the four-control bless? — **Yes, for one specific reason**

Keep it. C3 is the **only** control where the search must recover **two coefficients at once and
reject nuisances**. Two-coefficient recovery is structurally a different task from one, and nothing
else in the battery tests it on real data.

But be precise about what it is not. With $R^2 = 0.9987$ and OLS already at 1.498 / −0.475, the
relation is near-deterministic — **C3 is the easiest of the four, not a generalization test.** v0.6
correctly stripped the "out-of-domain dynamical law" framing and flagged
`transformation_recovery_fixture` in the lake, in PROVENANCE and in the volume. That is the right
disposition and I would not loosen it.

**The consequence to state once, in §2:** the battery is now three controls in the easy regime plus
C4, and **C4 alone carries the dimensional claim.** That is acceptable *only because* the bless was
narrowed to exactly what C4 establishes — which it was. But nobody should later read "four
controls" as four independent difficulties. One sentence in §2 prevents that reading permanently.

---

# NIT

The References heading still reads **"Part I — The Symbolic Recovery Control (symbolic regression;
the three known laws)."** There are four controls, and one of them is a planted law rather than a
known one.

---

# WHAT CLEARS THE SEAL

Full digests into Vol 17 §3.3. One sentence replaced on p.16. That is the whole block list.

The three FIXes (the C4 justification sentence, the distance-independence line, the 47-collision)
and the two conditions on the budget clearance are seal-edition work and I do not hold the DOI for
them.

**On the round itself.** You changed two frozen knobs after a failure and led with it rather than
burying it in a config diff. I went and checked the harder of the two and it holds — the surrogate
hazard is real at the span Cepheids actually occupy. Volunteering the thing most likely to get you
blocked is how a seat earns the benefit of the doubt, and it earned it here.

My own ledger for this round: **one concern withdrawn as unfounded (F-5), one error of mine caught
before it reached you (the C4 false-FAIL rate), and one of my numbers found misquoted in your
favour (B-1).** The last one is the one to fix, because a referee's number in a sealed record
should say only what the referee measured.

*— M. Kish, Referee, Aurora Protocol, 2026-12-14*
