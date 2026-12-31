# AM-VLM-02-R2 — Pre-Seal Referee Response (Mondy, blind)
**Referee:** M. Kish · 2026-12-14 · Vol 17 Part I, the Symbolic Recovery Control
**Read independently. Astra not consulted.**

# VERDICT: **4 BLOCKS, 5 FIXES, 3 NITS.** Hold the seal.

The protocol is right. Graduated bless, score-once, DOI wall verified closed, falsification
weighted equal, honest expectation filed in advance, no law-aware seeding, toolchain pinned.
I attacked the structure and it holds.

**What does not hold is the match between the controls and the run they license.** All three
controls are single-feature, linear-in-log recoveries. Part II is a multi-feature unknown at
n = 47. I measured the gap and it is larger than the volume's own explainable-variance budget.
Three of my four blocks follow from that; the fourth is a seam in the freeze.

Everything below is fixable before seal and most of it is only fixable before seal, because it
changes lake hashes.

---

# BLOCKS

## B-1 — The bless rule extrapolates across a dimensional gap the controls never cross

C1, C2 and C3 each hand the search **exactly one feature** and a target that is linear in it.
Part II hands it the SPARC residual at n = 47 with several features. These are not the same
regime, and the difference is measurable.

I fit a **pure-noise target** — no signal exists at all — and took the best in-sample $R^2$ over a
transform dictionary (identity, log, sqrt, reciprocal per feature), subsets up to 3 terms,
200 trials per regime. This is the headroom a complexity penalty has to overcome:

| regime | dict cols | median $R^2$ from pure noise | 90th pct | max |
|---|---|---|---|---|
| **C1** Cepheid, $d{=}1$, $n{=}577$ | 4 | **0.0043** | 0.0107 | 0.0212 |
| **C2** BTFR, $d{=}1$, $n{=}55$ | 4 | 0.0534 | 0.1275 | 0.3205 |
| **C3** Kepler, $d{=}1$, $n{=}3837$ | 4 | **0.0007** | 0.0018 | 0.0067 |
| **Part II** SPARC, $d{=}4$, $n{=}47$ | 16 | **0.1406** | 0.2255 | 0.3794 |
| **Part II** SPARC, $d{=}6$, $n{=}47$ | 24 | **0.1739** | 0.2489 | 0.3979 |

**The arm is validated where overfit headroom is 0.004 and then trusted where it is 0.14.** A
factor of 33.

And the number that should stop the room: **0.1406 exceeds Volume 16's own ceiling of 0.1153.**
A free symbolic search on the Part II lake, fitting *literally nothing*, typically reaches more
apparent variance than the entire budget the sealed resolution gate says is explainable. That is
not a flaw in the gate — the gate is a properly penalized held-out quantity. It is a statement
about where the danger lives in Part II, and the controls do not go there.

**Required: C4 — a planted-law control at the Part II feature dimension.** Real SPARC `train`
features, a synthetic target carrying a known planted law at the real residual's noise level,
the same frozen config, the same five criteria. It reads no test data, pulls no new source, and
is the only control that exercises the arm at the configuration Part II will actually run.

Without C4 the honest bless wording is **"blessed for single-feature linear-in-log recovery at
this capacity,"** not "blessed for unknown targets." Either add the control or narrow the claim.
Both are clean; the current pairing is not.

## B-2 — `parsimony = 0.0032` has no stated provenance, and it is the one tunable number

The config flags it in the volume's own words as *"the non-default penalty that enforces 'stop at
the line'."* So the document says plainly that this number is load-bearing for criterion 1.

And §3.2 retains gplearn as a *"non-scoring local shakeout"* on these same lakes. **A non-scoring
shakeout is still a look at the answer.** If 0.0032 was chosen by watching shakeout behaviour on
C1/C2/C3, then criterion 1 was fitted to the controls before the seal, and the no-tuning rule was
broken in the one place the rule exists to protect.

I am not asserting it was. I am saying the sealed text does not say, and it must. State inline:

- **inherited unchanged from the Vol 16 SPARC config** (fine — it predates the controls, and the
  bless transfers honestly), or
- **chosen during Vol 17 stand-up** — then say on what data, and record it as a declared
  limitation of the control.

Atlas asked whether the freeze chain has a seam. This is it. Everything else in the chain is
hashed, pinned, or walled; this one number was chosen by a person and the document does not say
when.

## B-3 — C3's known answer is not 1.5, and the stated reason for the fallback is wrong

Dropping $-\tfrac12\log M_\star$ gives, exactly:

$$\hat s = \tfrac32 - \tfrac12\beta, \qquad \beta = \frac{\mathrm{Cov}(\log a,\ \log M_\star)}{\mathrm{Var}(\log a)}$$

Verified to four decimals at $\beta = 0, 0.05, 0.10, 0.20, 0.30$ — recovered slopes
1.5001 / 1.4749 / 1.4500 / 1.4000 / 1.3500 against predicted 1.5000 / 1.4750 / 1.4500 / 1.4000 / 1.3500.

**The bias depends only on the covariance. It does not depend on the range of $\log a$.** Holding
$\beta = 0.20$ and sweeping the spread of $\log a$ across 1.0, 3.5 and 10 dex returns
$\hat s = 1.4000$ every time. So the claim in §3.4 — *"the $\sim$3.5-dex $\log a$ range dwarfs
it"* — is not an argument for scatter-not-bias. Widening the range changes the scatter and leaves
the bias untouched.

Whether the conclusion survives is an empirical question about $\beta$ in this lake, and the sign
argument does not favour zero: transit geometric probability $\propto R_\star/a$ means
large-$a$ detections come preferentially from large (hence massive) stars, which makes $\beta$
**positive** and pushes the recovered slope **below** 1.5, straight into the tolerance budget.
RV selection pushes the other way. Which wins is not something to reason out — it is one line of
code on a lake that is already frozen.

**Required:** compute $\beta$ on `C3_kepler_lake.csv` before seal (`st_mass` is in the same
Archive table the semi-major axes came from), report it, and set C3's known answer to
$\mathbf{1.5 - \beta/2}$ with the tolerance around *that*. If $\beta \approx 0$ the claim is then
earned at zero cost. As written, $\pm 0.15$ is silently absorbing a known systematic of unmeasured
size, and a recovery at 1.42 would be scored as a noisy hit when it may be an exact recovery of
the reduced law.

## B-4 — Truncated hashes in a sealed record

Every digest in §3.3 is given as `0db94b1b...e6baa`, `6bcccf8d...d7c7`, `0efe1029...d962b`,
`b089d5a8...9ada`, and the roots likewise.

Atlas's closing line is *"the hash is the proof."* **A truncated hash is not a proof. It is a
label.** The sealed DOI must carry full 64-hex digests for every lake, every root, and the
exclusion list. This is the cheapest item on the page and the one that most directly contradicts
the volume's own standard.

---

# FIXES

## F-1 — Criterion 1 is nearly vacuous as built; add nuisance columns while you still can

With one feature and a truly linear-in-log target, I measured what the decorations are worth.
Best decorated form minus the line, in $R^2$:

| noise sd | 2-term decorated | 3-term $a x + c\sqrt{x} + b$ |
|---|---|---|
| 0.05 | **+0.00000** | +0.00000 |
| 0.15 | **+0.00002** | +0.00002 |
| 0.30 | **+0.00007** | +0.00007 |

**The parsimony penalty never has to fire.** The loss alone picks the line, because when the truth
is linear in the one feature on offer, every monotone decoration fits worse or identically. So the
Honest Caveat in §3.3 —

> *"it also could have returned decorated junk and was penalized into not doing so"*

— is not true in this configuration. It could not have. Nothing was suppressed because nothing
competed.

This is the Vol 16 "blind" pattern again: correct mechanism, word stronger than the evidence.
Two repairs, and I want both:

1. **Reword the caveat** to claim what the control shows — that the search converges on the clean
   law unforced and does not decorate it — without asserting that the penalty was what stopped it.
2. **Add two pre-registered pseudo-random nuisance columns** per lake (fixed seed, hashed in).
   By construction they carry zero information, so any surviving term involving them is
   unambiguously a hallucination, and criterion 1 becomes a test instead of a formality.

Item 2 changes the lake hashes, so it is **now or never**. After the seal the control can never be
made to test the thing it is named for.

## F-2 — C2's 3.85 needs its citation at the point of use, and must not come from the C2 lake

§3.3 gives `s = 3.85 (canonical 4 inside tol)` with no source attached. Lelli+2016 sits in the
references as "the BTFR slope reference" and nothing ties them together.

- If 3.85 is the **published** Lelli value for $V_{\rm flat}$ at $\Upsilon_\star = 0.5$, say so
  inline — paper, table, velocity definition, $\Upsilon_\star$ — and anchoring to it is entirely
  defensible. I withdraw the concern.
- If 3.85 was **measured on `C2_SPARC_BTFR_TrainOnly`**, the control is circular: the known answer
  came from the data about to be scored. Then the reference must be the published value.

The sealed text has to distinguish these two, and right now a reader cannot.

On the tolerance: $\pm 0.50$ is roughly $5\times$ the published uncertainty and $13\%$ of the
value, against $6\%$ for C1 and $10\%$ for C3. C2 is the loosest control in fractional terms.
Since the discrimination does not live in criterion 2 anyway, I can accept it — but say that,
rather than leaving a window that looks calibrated and is not.

**One point in C2's favour that the volume does not make and should.** $M_{\rm bar} \propto D^2$
while $v_{\rm flat}$ is a Doppler velocity and distance-independent. So SPARC distance errors
inflate the scatter and **cannot** correlate it with the feature. The classic BTFR systematic
does not reach the slope here. That is a real firewall, it is currently unstated, and it is worth
more to the reader than the tolerance discussion.

## F-3 — The SPARC counts do not reconcile

SPARC is 175 galaxies. The volume gives 102 train + 47 test = **149**. Twenty-six are
unaccounted for in a sealed document. State which split they fall in, or why they fall in none.

Related: the **exclusion** list is hashed, the **inclusion** list is not. Hashing only what was
removed lets a reader verify the removal, not that nothing else entered. Hash both, or hash the
partition.

## F-4 — "Check-B self-test" is a memo-wall

Named for C1 in Table 3.1, defined nowhere in the volume. The sealed record must stand alone.

## F-5 — C2's transfer floor is thin at n = 29

Measured pure-noise max in-sample $R^2$ at $d{=}1$, $n{=}55$ is **0.3205**; at $n{=}29$ it is
worse. The transfer floor is 0.50. BTFR is tight enough that this will not bite in practice, but
the *rule* carries about a factor-2 margin at the tail where C1's and C3's carry twenty-fold.
Raise the floor or state the margin.

---

# NITS

**N-1 — Criterion 3 is a plumbing check, not a discriminating gate.** If the 100 scrambles are
scored held-out, their expected $R^2$ is $\le 0$, so the bar sits at zero and any real signal
clears it. That is fine and worth keeping. It should not be presented as one of the places the
control is hard.

**N-2 — the withdrawn 0.7400 reference** is named in the horizon table with no statement of what
was withdrawn or why. The programme's habit is to make its corrections where the reader meets
them; this one is referenced but not made.

**N-3 —** Ch. 5's framing of the spacing ratio as a band-pass instrument is accurate and well
put. Since the volume credits by name elsewhere, credit it properly: it came from two independent
seats finding different ends of one response curve.

---

# ANSWERS TO THE SHARED QUESTIONS

**Q1 — Is anything hidden?** Two memo-walls: Check-B (F-4) and the provenance of 3.85 (F-2).
Plus truncated hashes (B-4), which is worse than a memo-wall because it looks like proof.
Otherwise the config is spelled out value by value and the document does stand alone.

**Q2 — Could a PASS be gamed?** Not by a lucky fit — the scramble and transfer criteria handle
that. But a PASS currently means less than the document claims, because criterion 1 has nothing
to suppress (F-1). The table is not gameable; it is *weaker than advertised*, which is the same
problem pointed the other way.

**Q3 — Could a null be false?** Not at $d{=}1$. The budget is lavish for a one-variable linear
law — PySR finds those in seconds. The false-null risk lives entirely at Part II's dimension,
where `maxsize=12` was set by SPARC and has never been shown sufficient for a SPARC-shaped
target. That is the capacity check I want, and it is the same artifact as B-1: **C4 answers both
Q3 and Q4 with one control.**

**Q4 — Does the control license the bless it claims?** **No.** Three single-feature linear-in-log
recoveries do not license "blessed for unknown targets" on a multi-feature residual at $n = 47$
where pure noise reaches $R^2 = 0.14$. Add C4 or narrow the wording. This is B-1 and it is my
principal finding.

**Q5 — Integrity of the freeze.** The chain is sound in every mechanical respect: hashes, pins,
score-once, verified-closed wall, $H_{\rm pre} = H_{\rm post}$. The seam is not mechanical — it is
`parsimony = 0.0032`, a human choice with no recorded origin, sitting on the criterion that does
the discriminating. B-2.

---

# ANSWERS TO THE SEAT QUESTIONS

**C2 anchoring to 3.85 rather than 4.0.** Defensible *if* 3.85 is the published value for this
velocity definition and this $\Upsilon_\star$, and circular if it was measured on the C2 lake.
The document does not say which, so I cannot clear it. This is not the choice I ended up attacking
hardest — the dimensional gap is far more consequential than the slope anchor.

**The TF firewall.** I tried to break it and could not. `split=='train'`, predicate exclusion,
hashed list, and no numerical path from a BTFR slope into the RAR baseline, which is inherited
unchanged from Vol 16. The test-47 fold is untouched. Two caveats: the counts do not reconcile
(F-3), and the firewall protects the *data* but not the *bless* — a C2 pass earned on SPARC
train galaxies is mild evidence about SPARC test galaxies. C3 exists precisely to cover that, so
I accept it, but the volume should say so rather than leaving the firewall looking total.

**The C3 fallback.** You asked me to construct the bias. I did: $\hat s = 1.5 - \beta/2$, and the
range argument does not touch it. B-3.

---

# WHAT I WOULD SEAL

Fix B-1 through B-4 and F-1, and this is the strongest pre-registration the programme has filed.
The graduated bless rule is a genuinely good instrument — it makes "the arm failed" a publishable
result instead of an embarrassment, which is the hardest thing in this whole design to get right,
and it is right.

The one sentence I would carry into the sealed text, because it is the honest summary of what I
found: **the controls validate the arm in the easy regime and the volume describes them as hard.**
Close that gap and the seal is clean.

*— M. Kish, Referee, Aurora Protocol, 2026-12-14*
