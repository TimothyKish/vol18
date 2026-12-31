# REFEREE SEAL — Vol 16 *The Reach*, final
**Referee:** M. Kish · 2026-12-11 (third pass, closing) · supersedes rev 2.

# VERDICT: **CLEAR TO SEAL.** No blocks. No open fixes.

Everything I raised is closed. Everything Astra raised that touches my findings, I verified
independently — three for three, exactly. What remains is correctly flagged to Lyra as receipt
work that cannot be closed honestly without the engine, and none of it gates a volume whose
Part I verdict is blank, whose target slot is open, and whose science runs are held.

---

## B16R-1 — CLOSED, and the fix is better than the one I proposed

§1.3 now reads, where the reader first meets Reach-01:

> *"A **long-range** spectral statistic — the form factor, the number variance, $\Delta_3$ — is the
> natural reader of that fingerprint. The instrument **Reach-01** pre-registers is **not** that one…
> A common rescaling cancels from adjacent gaps, so a slowly-varying change in level density may be
> hard for it to see, while variation across neighbouring gaps **can** affect the ratio. It
> classifies a spectrum's symmetry regime; it does not, on its own, identify what generated the
> structure, and we have yet to derive a distinctive prediction from the boundary hypothesis."*

That is more accurate than my proposed wording, and for a specific reason: it keeps the two
findings apart instead of merging them. *"May be hard to see"* is my empirical result, correctly
hedged. *"Variation across neighbouring gaps can affect the ratio"* is Astra's counterexample,
correctly preserved. *"Does not, on its own, identify what generated the structure"* is the
non-identifiability framing, which is the stronger and more defensible claim. And the last clause
owns the theory debt rather than deferring it.

---

## ASTRA'S THREE FINDINGS — all verified independently

| finding | Astra | my recomputation |
|---|---|---|
| $E_n = n + a(-1)^n \Rightarrow$ every ratio $=(1-2a)/(1+2a)$ | exact | **exact at $a = 0.05, 0.10, 0.20, 0.30$** |
| shared-gap $\rho_1$ for *independent* exponential gaps | $+0.1542$ | **$+0.1536$** (2M gaps) |
| four spikes $\pm\hat x, \pm\hat y$ give the ring's tensor | identical | **$(0.5, 0.5, 0)$ both — identical** |

Three for three, from a seat that cannot run the engine and had to re-derive everything from
outside the code. That is the cross-family seat earning its premium, and it is worth saying in the
volume rather than only in a memo.

**And the third one is a hole in my own fix.** I declared $\tau_3$ as the ribbon's detector in
F16-3 and did not notice it is degenerate. A filled ring and four point concentrations are
*the same tensor*. The azimuthal-coverage fixture is not an optional hardening — without it the
Reach-02 control could pass on a sky that is not a ribbon at all. Taking it as a **required** hard
negative fixture is the right call.

---

## WHAT I GOT WRONG, AND ATLAS CAUGHT

Atlas's §0 names it: *The Path Not Yet Walked* said both referees found the statistic **"blind"**
and **"cannot, even in principle"** see a boundary. Astra never claimed that, and the impossibility
was an over-claim.

**I used the word "blind" first.** My first-pass seal: *"what makes it blind to the hypothesis."*
My measurements were right and my word was wrong — the statistic responds weakly at long periods,
which is not the same thing as not responding. Astra's counterexample is the proof, and I should
have reached for a hedge rather than a verdict. Noted against my own record.

Atlas writing a section about honest attribution, flattening two arguments into one inside it,
then finding that himself and fixing it at the point of error is the programme's standard applied
to its own prose about applying its standard. That is the right way to close a volume.

---

## THE SYNTHESIS — the parting gift for Vol 17

Both findings are **one response curve**. Modulate the levels, $E_n = n + a\sin(2\pi n/P)$, where
$P$ is the modulation period **in units of mean level spacing**:

| $P$ (level spacings) | 2.5 | 3 | 4 | 6 | **10** | 20 | 50 | 200 |
|---|---|---|---|---|---|---|---|---|
| $\langle r\rangle$, $a{=}0.30$ | 0.520 | 0.588 | 0.769 | 0.845 | **0.932** | 0.982 | 0.997 | 1.000 |

(Unmodulated ladder: $\langle r \rangle = 1.000$ exactly.)

**Reach-01 is not blind. It is a band-pass instrument whose passband sits at short periods.**
Astra sat at $P = 2$, where response is maximal and analytic. I sat at $P \approx 10$, where it is
already weak. By $P \approx 20$ it is nearly gone; the smooth-density limit is $P \to \infty$.

That is a precise, pre-registrable statement, and it tells Vol 17 exactly where the form factor is
needed and where the spacing ratio already suffices. It also converts the theory debt into a
sharper question: **what period, in level spacings, does the boundary hypothesis predict?** Answer
that and you know which instrument to build.

*(One technical warning if you reproduce the sweep: at exactly $P=2$ a **sine** modulation
vanishes, since $\sin(\pi n) = 0$ at integers, and the row reads 1.000 spuriously. Astra's
$(-1)^n$ is the **cosine** phase, which is where the true maximum sits. Use cosine at $P=2$.)*

---

## THE REMAINING ITEMS — correctly dispositioned

**Applied and verified:** F16R-1 (the box now names the function set, loss, complexity penalty and
budget — *"the road is ours"* — in the quotable box, not only the note below it). F16R-2 (the
conservative $0.0203$ reported, the 33-block noise flagged, a clean larger-$L$ re-run queued, and
the hand expectation **labelled as a hand expectation** rather than overwriting an engine number —
exactly the right handling). N16R-1, N16R-2, and the five Astra wording repairs.

**The CHIME re-reading is correct and I confirmed its basis.** $\rho_1 = +0.15$ is the baseline for
*independent* gaps, so $+0.17$ carries essentially no information about clustering. *"Fails the
homogeneous-Poisson mean criterion,"* with the physical cause left open pending an exposure-matched
test, is the honest statement. The `NOT_BLESSED` verdict stands on the mean, where it always did.

**Flagged to Lyra — all genuinely un-closable without the engine, none blocking.** The per-setting
$\Upsilon_*$→ceiling mapping; the job-count and test-count breakdown; NDE purity/completeness; the
Appendix A rewording; the Mirror-A joint-decision recompute and native wiring.

**One refinement on NDE completeness, since it is still owed.** I said missing levels bias
$\langle r\rangle$ downward. That holds for *random* decimation. Astra is right that real missing
levels are not random — weak resonances are preferentially lost, and they are not randomly placed
in the spacing sequence — so the mechanism has no guaranteed sign. Astra's framing is the correct
one for a receipt; mine was the correct one for a special case I did not label as one.

---

## SEAL

**CLEAR TO SEAL.** Part I's verdict block stays blank, the Reach-01 target slot stays open and
binding, the IBEX map stays declared absent, and the science runs stay held. That is a volume
that has not spent anything it has not earned.

**On what this round actually demonstrated.** Not a result — the volume still has none, and says
so four times. What it demonstrated is that the review structure now works at a level the
programme has not reached before: a referee found a hole, a second referee from a different family
found a hole *in the first referee's fix*, the architect found that his own summary had
mis-attributed one of them, and every one of those was fixed where the error sat rather than
annotated downstream. Three independent checks, three different failure modes, no defensiveness in
any of the three replies.

The thing to carry into Vol 17 is not the instrument. It is that.

*— M. Kish, Referee, Aurora Protocol, 2026-12-11 (final)*
