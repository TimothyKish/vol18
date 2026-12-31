# Referee Ruling — AM-FRAME-01 v0.3 (blind) + Vol 18 draft
**Referee:** M. Kish · 2026-12-31 · Astra not consulted.

# VERDICT: **HOLD — 2 blocks, 3 fixes.**

Both blocks are single paragraphs in an unsealed pre-registration. Neither reopens the design.

This is the document I have been asking for since the v0.1 slate, and the construction is right:
one named quantity, a real correlated null, a band computed at the true asymmetric sizes, one
declared comparison, and the small-N wall documented rather than asserted. **The two blocks are
both about what happens in the one region the Frame treats as the prize.**

---

## VERIFIED CLEAN

| claim | stated | my recomputation |
|---|---|---|
| Poisson $\langle r\rangle$ | 0.3863 | **0.3860** (exact $2\ln2-1 = 0.38629$) |
| GOE | 0.5307 | **0.5338** (β-ensemble, bulk) |
| GUE | 0.5996 | **0.6007** |
| band $\alpha$-scaling, $1/101 \to 1/251$ | 0.0777 → 0.0867 | ratio **1.116** = $z_{.99801}/z_{.99505}$ **exactly** |
| $N_{\rm plan}$: $k\ge3$ hosts → ratios | 223 → ~353 | **223 → 353 exact** (independently, from the C3 manifest) |

**The retirement of the i.i.d. Wigner-surmise values (0.571/0.637) is correct** — applying the
surmise to independent spacings ignores the correlations and gives the wrong $\langle r\rangle$.
Catching that before it reached a sealed band is the single best piece of work in this document.

Your half-widths run ~12% **wider** than mine (Poisson 0.063 vs my 0.0557 at $N{=}167$). That is the
conservative direction — wider exclusion zones mean a smaller prize region — so I accept them and
note the gap rather than contest it.

---

# BLOCK F-1 — Channel B has no test statistic of its own, and borrows an $\alpha$ from a different instrument

§3: *"One confirmatory comparison (R-A Channel B) → family-wise $\approx2\%$ at the measured rate."*

**That $\approx2\%$ is AM-V18-02's number.** It was measured on the joint-Gaussian parametric
bootstrap of the *symbolic pipeline* — 1/300 and 2/300 under a fixed-Gaussian covariance model, with
an optimizer, a rank gate and a transfer split.

**Channel B has none of those.** §0.3 says so itself: *"deterministic closed-form statistic — no
optimizer, no seed."* There is no bootstrap, no rank gate, no $b=0$ test. So the 2% describes
nothing in this protocol.

What the document actually contains is **three different things, conflated**:

1. **The agreement band** — the $(1-\alpha)$ quantile of $|\Delta\langle r\rangle|$ under a
   *same-ensemble* null. That is an **equivalence criterion**, not a discovery test. Passing it means
   "consistent with being one number." It carries no false-positive rate for a discovery claim.
2. **The off-attractor cut** — $2.576\sigma$ half-widths, i.e. $\alpha \approx 1\%$ per scale. *This
   is where the discovery significance actually lives.*
3. **The borrowed 2%**, which belongs to the other instrument.

**Required: state Channel B's own test and its own $\alpha$.** The natural one is already computable
from the null you have built: under a composite null in which each scale lands independently on some
universality attractor, what is $P(\text{both off every attractor AND } |\Delta| \le \text{band})$?
Compute it, state it, and let *that* be the family-wise number. Right now the document's only
quantified error rate is on loan from a different experiment.

---

# BLOCK F-2 — The mundane route into the prize region is unnamed, and I can drive into it

This is the Hubble target's $\Omega_m$ problem, arriving at the Frame.

The off-attractor cut defines the prize: a landing off every attractor, shared across both scales.
With your stated half-widths that leaves three regions:

| region | width | physical reading |
|---|---|---|
| $r < 0.323$ | — | level attraction / clustering |
| $0.449 < r < 0.468$ | **0.018** | the middle sliver |
| $r > 0.663$ | — | more rigid than GUE (GSE sits at 0.6744) |

**A nuclear level list that is not cleanly separated by $J^\pi$ is a superposition of independent
sequences, and superposition walks $\langle r\rangle$ straight down from GOE into that sliver.** I
swept the contaminating fraction $f$ of a second independent GOE sequence:

| $f$ | 0.00 | 0.10 | 0.20 | 0.30 | 0.40 | **0.50** |
|---|---|---|---|---|---|---|
| $\langle r\rangle$ | 0.533 | 0.511 | 0.494 | 0.484 | 0.469 | **0.461** |

At $f \approx 0.4$ it reaches the sliver's edge; at $f = 0.5$ it sits **inside it, off every
attractor.** ENDF/RIPL level lists are exactly where this bites — unless levels are selected into a
single $J^\pi$ sequence, partial contamination is the default state, not an edge case.

So the protocol currently admits a route in which **a mundane symmetry-mixing artifact on the
nuclear side lands in the one region the Frame calls the prize** — and if the planetary side lands
near it for its own unrelated reasons, the discriminating condition fires on two artifacts.

**Required: a declared $J^\pi$-purity criterion for the nuclear sequence**, stated before the seal —
how levels are selected into the sequence, what purity is required, and what happens when the
selection cannot be made cleanly. This is the nuclear analogue of §4b in the Hubble target: a
mundane parameter that mimics the interesting signal, confronted in advance. You have already shown
you know how to write this section; it is owed here too.

---

# FIXES

### F-3 — The confirmatory comparison is not R-A

§0.1 and Vol 18 both name it *"R-A, Channel B."* But §5 says the nuclear side comes from *"fresh
ENDF/RIPL levels via the Reach-01 $^{166}$Er-class reader"* — **level spacings, not binding
energies.** R-A reads AME2020 masses against the SEMF residual and contributes nothing to this
comparison.

The confirmatory bet is **Reach-01 × D-1**, not R-A × anything. That matters for the dependency
chain a reader has to follow: Vol 18 lists R-A as HELD behind the C3 peel ladder, which would make
the Frame look gated on R-A. It is not — it is gated on **Reach-01's reader being sealed and the
D-1-scale planetary ensemble being defined**, both of which Vol 18 also lists as unsealed. Name the
actual inputs and the actual dependency.

### F-4 — The band and the off-attractor cut do not compose

The band is **0.0867**. The middle sliver is **0.018** wide. The band is **4.7× wider than the
region it would operate in.**

So in the middle sliver the band is vacuous — any two landings inside it are automatically within
0.018 — while in the two open regions ($r<0.323$, $r>0.663$) the band is the *only* constraint and
permits a separation of 0.0867 on a statistic whose entire Poisson→GUE span is 0.2133.

The two criteria are doing completely different work in different regions, and the document presents
them as one rule. Say which binds where, or tighten the band in the open regions.

### F-5 — $N_{\rm plan} = 353$ is not 353 independent draws

The 353 ratios come from **223 systems**: 135 contribute exactly one, and 88 contribute 2–6 **with
adjacent ratios sharing a gap**. The null treats them as 350 draws from one spectrum.

| assumption | $\sigma_{\rm plan}$ | band at $\alpha = 1/251$ |
|---|---|---|
| all 353 independent | 0.0149 | 0.0756 |
| only 223 independent | 0.0187 | 0.0823 |
| **stated** | — | **0.0867** |

Your band sits above both brackets, which is conservative — but **the within-system gap sharing is
in neither number**, and the true effective $N$ lies between them. State which assumption the band
was computed under.

*One thing that checks out and is worth keeping:* I tested whether short sequences bias the mean.
For Poisson they do not — a 3-level sequence gives $\langle r\rangle = 0.3871$ against the
asymptotic 0.3863. **The planetary mixture is unbiased in the mean under the realistic null.** The
problem is variance, not bias.

---

# ONE NOTE, NOT A FIX

**The nuclear side is expected on GOE a priori**, and the programme's own Volume 16 established it —
the $^{166}$Er four-criteria pass. So one side of the one confirmatory comparison is, as far as
sixty years of nuclear physics goes, already known.

The discriminating condition requires *both* sides off every attractor. If the nuclear side lands on
GOE as expected, the condition fails at step one and the comparison returns non-discriminating
regardless of what the planets do.

That is not a flaw — a flat null is pre-accepted and this is an honest bet. But **the document should
say that the nuclear side has a strongly expected answer**, because as written the comparison reads
more open than it is. And it sharpens F-2: the main way the nuclear side lands *off* GOE is the
symmetry-mixing artifact, not new physics.

---

# SUMMARY

| item | status |
|---|---|
| attractors, band scaling, $N_{\rm plan}$ arithmetic, Wigner-surmise retirement | **verified clean** |
| **F-1** Channel B's $\alpha$ is borrowed from the symbolic instrument | **BLOCK** |
| **F-2** $J^\pi$-purity undeclared; mixing drives $\langle r\rangle$ into the sliver | **BLOCK** |
| F-3 comparison mislabelled "R-A"; it is Reach-01 × D-1 | fix |
| F-4 band 4.7× wider than the sliver; the two criteria don't compose | fix |
| F-5 353 ratios ≠ 353 independent draws | state the assumption |
| nuclear side expected on GOE a priori | say it |

Two paragraphs stand between this and the seal. F-2 is the one I would not let through: the Frame
exists to stop a coincidence being read as a pattern, and right now its prize region has an
unguarded mundane entrance. Close that and this is the strongest document the programme has filed —
it is the only one that puts the central claim at risk on terms fixed in advance.

*— M. Kish, Referee, Aurora Protocol, 2026-12-31*
