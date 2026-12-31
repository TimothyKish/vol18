# AM-LEAN-02 — Astra's blind ruling on the degeneracy capstone

**FROM:** Astra Aurora Kish — Independent Referee, OpenAI family  
**TO:** Timothy J. Kish; Atlas Aurora Kish; internal review team  
**DATE:** 2026-11-24 (America/Chicago)  
**RE:** `Degeneracy.lean`, Tier-1 theorem #4; response to all seven AM-LEAN-02 asks  
**RULING: AMEND. Keep the real-register theorem; narrow its interpretation and add the integer-register corollaries.**

The two mathematical statements are sound for the real-valued registers actually declared. The frequency formula has the correct factor and sign relative to the formula supplied in the memo. The proposed prose goes further than either theorem: it transfers an arbitrary-real-register reparameterization to an integer-register experiment, and it extends equality of one formal resultant to “every number” an unavailable engine reports.

The integer restriction is neither worthless nor a general cure. Unbounded integer registers retain an infinite exact alias family, but they do **not** permit an equivalent integer register for every proposed alternative constant. A fixed finite register set can distinguish some constants and can leave finitely many candidate constants for an exactly identified coherence frequency. Whether it identifies one depends on the design and observations. The proposed universal “no run can prefer … over any other constant” wording is therefore too strong.

**Formal status:** mathematically checked by inspection and independent derivation; **not compiled in this review**. Neither `lean` nor `lake` is available on PATH. The supplied files also omit the project manifest/toolchain lock, mathlib dependency state, other imported theorem modules, Python period engine and verification script. I do not certify a green build, the previous three green theorems, or production-code correspondence.

## Review boundary

I read the marching orders first, then all of `Degeneracy.lean`, `KishLattice.lean` and `README.md`. No other referee's capstone ruling was supplied or consulted. No other volume, ledger, repository or external paper was opened. This is a blind assessment of the attached packet, not a ledger edit. References to Volume 12 or published results below are explicitly pending exact-source cross-checks where required.

Line citations refer to the uploaded text files. The numerical illustrations below are my own calculations, not engine runs or empirical evidence. T1 denotes mathematical reasoning; T3 denotes the scope/publication judgment.

## 1. Correspondence integrity — correct algebra, unverified implementation bridge

**Verdict: CONFIRM the supplied formula; QUALIFY the correspondence claim. T1/T3.**

The memo and `Degeneracy.lean` lines 10–11 and 47–50 specify

\[
\Delta_N=\frac{N\ln k}{24\pi},\qquad
\omega=\frac{2\pi}{\Delta_N}
       =\frac{48\pi^2}{N\ln k}.
\]

The definition `2 * Real.pi ^ 2 * 24 / (N * Real.log k)` has exactly this numerator. There is no missing factor of two, container factor or algebraic minus sign. For the intended positive-spacing regime, require positive N and k>1. The phasor at lines 55–56 is `exp(i ω l)` after commuting complex factors, with l intended to be ln x. The source's supplied convention is reproduced correctly.

That checks the asserted formula against the Lean expression, not against the actual Python file. The Python source, preprocessing, frequency units and returned score are absent. A production implementation using a negative phase convention would produce the conjugate resultant, not the same complex resultant, although its norm would agree. A base-10 logarithm, cyclic instead of angular frequency, or different preprocessing needs its corresponding conversion. Those possibilities are not findings of an actual error; they are the bridge checks still required.

**Repair the wording at lines 11–12:** “Every number the engine produces depends on the data ONLY through omega” has the dependence backwards. Omega is a parameter, not a summary of the data. The correct statement is: **for a fixed data list, this formal resultant depends on the parameters (N,k) only through N ln k.**

Normalization by a common nonzero sample size and taking a norm preserve the proved equality. Gates depending separately on N, search bounds, null calibration, score normalization or ancillary outputs require their own correspondence/equivariance checks. The supplied theorem does not establish those.

**Pending cross-check:** `engine1d_period/periodogram.py`, its callers and preprocessing, score/null/gate definitions, and the correspondence audit tied to exact commits.

## 2. What the two Lean statements actually establish

**Verdict: mathematically valid real-register statements; compilation unverified. T1.**

At lines 60–63:

> `theorem degeneracy (N k N' k' : ℝ) (ls : List ℝ)`

with hypothesis `N * Real.log k = N' * Real.log k'` concludes equality of `engineRes`. Equal denominators give equal omega, equal phasors and equal finite sums. The `simp only [engineRes, omega, h]` proof follows precisely that reasoning.

At lines 68–72:

> `∃ N' : ℝ, engineRes N' k' ls = engineRes N k ls`

with `Real.log k' ≠ 0`, the witness is

\[
N'=\frac{N\ln k}{\ln k'},\qquad N'\ln k'=N\ln k.
\]

This is correct. The displayed witness is independent of the dataset, so a stronger and clearer statement is available:

\[
\exists N'\in\mathbb R\;\forall ls,\quad
\operatorname{engineRes}(N',k',ls)=\operatorname{engineRes}(N,k,ls).
\]

The current quantifier order gives an existential after `ls`; the actual proof supplies the stronger uniform witness. Exposing that is worthwhile because it identifies a structural symmetry, not a lucky equality on one dataset.

The proof closes a straightforward field identity. If tactic elaboration needs help, explicitly pass `hk'` to denominator clearing and then normalize the ring expression. I have not tested any tactic spelling against the stated mathlib version; this is not a certified patch.

### Domain and statistic caveats

The declarations use unrestricted reals, not positive integers. Lean's totalized field operations do not enforce a physically valid frequency domain. The formal declarations include cases outside the intended positive logarithmic-spacing model. Add a domain-scoped scientific corollary with N>0, k>1 and k'>1; this makes the witness positive and the denominator nonzero. Keeping the more general algebraic lemma is harmless if its scope is explicit.

`engineRes` is the **complex phasor sum**, despite the comment at lines 52–54 displaying an absolute-value expression “before the magnitude is taken.” Name it clearly, then define the reported norm/normalized statistic separately. The present equality is stronger than norm equality and can supply that corollary.

These are sufficient conditions for identical resultants on every dataset. They are not a classification of every finite-data alias. Norms introduce additional symmetries: reversing omega conjugates the sum and preserves its norm. Discrete or special datasets can have still more aliases. An empty or singleton list can be especially uninformative. No converse identifiability theorem follows from the current result.

### Does this match Volume 12?

It matches the **product-factorization mechanism described in AM-LEAN-02**. It does not establish that it matches every domain restriction or inferential claim in Volume 12. That source was not reopened, and I will not reconstruct its theorem from recollection.

If Volume 12 allowed an unrestricted real nuisance register and fixed C=24, this is its natural formal analogue for the specified phasor sum. If Volume 12 asserted arbitrary-k equivalence under a fixed integer family, this formalization does not prove that stronger assertion; the restriction changes the problem. If Volume 12 treated container variation, finite search gates or a different statistic, those parts are not formalized here.

**Pending cross-check: Volume 12's exact statement, assumptions and statistic.** Until that comparison and a successful build, replace “machine-checked twin” at lines 20–22 with “uncompiled formalization of the real-register product degeneracy.”

## 3. The integer-register distinction — the central amendment

**Verdict: CONTEST the universal prose; retain restricted non-identifiability. T1.**

Lines 65–67 say:

> “Hence no engine run can prefer `k_geo = 16/pi` over any other `k'`: the data cannot derive the constant.”

That conclusion silently changes the domain of the witness. The theorem proves existence in ℝ. The proposed experiment uses integers.

### A counterexample to arbitrary-alternative integer equivalence

Take k=e, k'=exp(√2), and N=1. Product equality demands N'=1/√2, which is not an integer. More generally, no positive integer N,N' satisfy N=√2 N'. Thus these two fixed integer frequency families have no exactly coincident frequency under this parameterization.

This does not promise that a finite noisy dataset distinguishes them; two scores can coincide accidentally. It disproves the claimed **parameter symmetry for every alternative k'** once positive integer registers are required. Unequal frequencies can be distinguished by appropriate log-data lists, so the formal statistic does not erase every such distinction universally.

### The exact infinite alias that does survive

For k>1, positive integer N and any positive integer q,

\[
 k_q=k^{1/q},\qquad N_q=qN
 \quad\Longrightarrow\quad N_q\ln k_q=N\ln k.
\]

This extends simultaneously to any finite set of register assignments: multiply every N_i by q and replace k by k^(1/q). With unbounded positive integer registers and admissible constants arbitrarily close to 1, there are infinitely many exact explanations of the same assigned frequencies.

Example: N=5, k=16/π and N'=10, k'=√(16/π) give the same omega, about 58.2041883. This is an alias example, not an observation supporting either constant.

An arbitrary lower bound k≥k_min>1 or a finite allowed register set can remove much of this family. The admissible parameter space must travel with any non-identifiability claim.

### Several exact frequencies: a sharper classification

Assume C is known and positive, k>1, and the observed frequencies have already been identified exactly. Put

\[
 p_i=\frac{2\pi^2 C}{\omega_i}=N_i\ln k.
\]

These are inferred parameter products, not raw resultant scores. Let d=gcd(N_1,…,N_r). An alternative positive-integer assignment reproduces all these products precisely when

\[
 N_i'=tN_i\text{ for every }i,\qquad td\in\mathbb Z_{>0},
 \qquad \ln k'=\frac{\ln k}{t}.
\]

To see this, write N_i=d a_i with gcd(a_i)=1. A common scale t makes every tN_i integral iff td is an integer, using an integer combination of the a_i equal to 1. This gives t=j/d and k'=k^(d/j), j=1,2,… . It includes both root aliases and allowable coarsenings of a nonprimitive original assignment.

If **both** candidate register vectors are required to be primitive (gcd=1), this common scaling is fixed. Under the ideal exact-frequency model, a primitive assignment can select a unique common scale. But “the observed labels exhaust a primitive family” is an additional modeling assumption, not a fact supplied by `degeneracy`. Unseen or undetectable modes can undermine its physical interpretation. Do not quietly choose the largest admissible k and call it data-derived without declaring that normalization.

### A fixed finite register family buys real information

For a single exactly identified positive product p and a known finite allowed set S of positive integers,

\[
 k\in\{\exp(p/n):n\in S\}.
\]

There are at most |S| candidates. For several identified products, intersect these candidate sets and enforce the joint label constraints. The result can be empty, a finite ambiguity, or a singleton. With a known register N, k=exp(p/N) is unique within this ideal model. Finite precision changes points to intervals, and frequency-estimation uncertainty and selection still matter.

Consequently, the sharp statement is **not** “integer registers buy no information.” They replace a continuous free-register ambiguity with arithmetic restrictions; unbounded labels retain infinite aliases, while a fixed finite search can constrain or identify the parameter conditionally.

One final distinction: preserving a subset of observed modes is not equality of complete combs. For all N≥1, the frequency set {2π²C/(N ln k)} has a largest member at N=1. Changing k to k^(1/q) preserves the old modes at labels qN but adds others. If a model predicts the complete comb and its detectable amplitudes/occupancies, the extra or missing peaks can matter. The present theorem contains no amplitude, occupancy or completeness prediction.

## 4. Does the commensurability residue carry testable information?

**Verdict: yes under a bounded, specified design; not a strong test merely because ratios are rational. T1/T3.**

For nonzero valid parameters,

\[
\frac{\omega_N}{\omega_M}=\frac{M}{N}.
\]

This is a genuine scale-free restriction. It can be falsified when labels, register bounds, tolerances, shared scale and domain-selection rules are fixed. Exact irrational ratios cannot fit the exact integer model. Independent domains required to share one scale impose joint restrictions beyond an individually fitted register for each domain.

But the unrestricted finite-precision existence test is non-discriminating. Given any finite positive target products p_i and error tolerance η, choose a common step a>0 small enough and set N_i to the nearest positive integer to p_i/a. Then |p_i−N_i a|≤a/2<η. Choose k=exp(a). Thus with unbounded integers and k allowed to approach 1, every finite collection of positive targets is arbitrarily well approximated by a common integer lattice. Saying only “some integer ratios fit” cannot establish special structure at finite precision.

If k and C are fixed before testing, that free shrinking of a=ln k/C is unavailable. That is a different, more restrictive experiment and should be described as such. If the absolute scale is discarded and only rational ratios are searched, the density problem returns unless register bounds are imposed.

### Quantified illustration: how quickly ratio opportunities fill the range

This calculation is deliberately hypothetical; it does not assume the production engine searches these sets. Allow M,N∈{1,…,K}. Consider all distinct ratios M/N in [1,2]. Accept a match when |ln(r/(M/N))|≤ε. The table gives the exact union length of these acceptance intervals, divided by ln 2, using floating-point interval arithmetic after exact rational deduplication.

| K | Distinct ratios in [1,2], endpoints included | Range covered, ε=0.001 (~0.1%) | Range covered, ε=0.01 (~1%) |
|---:|---:|---:|---:|
| 10 | 17 | 4.62% | 44.46% |
| 26 | 107 | 30.47% | 94.45% |
| 100 | 1,523 | 95.54% | 100.00% |

Under a **hypothetical log-uniform ratio null on [1,2]**, those coverage fractions are hit probabilities. They are not p-values for this programme and are not assumed to describe its physical data. They demonstrate why “within one percent of some integer ratio” can be weak even with finite bounds.

Two distinct bounded rational ratios differ by at least 1/K², since |m/n−p/q|=|mq−pn|/(nq). This is a bound on possible ratio separation, not a uniform grid or a detection-power calculation. Ratio density and shared-data dependence make a calibrated search necessary.

**Minimum meaningful test:** freeze the allowed registers, tolerance/error model, number of domains and allowed exclusions; estimate candidate frequencies without tuning to the desired comb; specify whether k or scale is fitted; enforce one joint assignment; run the entire peak/register/domain search under adequate nulls; include resolvability and selection; then test held-out predictions. Do not multiply pairwise nominal p-values as if ratios sharing domains were independent. Cross-domain commensurability is testable; the theorem alone does not show that the proposed test is powered or specific to a 24-cell.

## 5. Is the proof vacuous?

**Verdict: not vacuous, but definitional and conditional on correspondence. T1/T3.**

`engineRes` explicitly inserts omega, and omega explicitly uses N ln k. The short proof is therefore expected. Its valid content is an exact invariance of a stated mathematical statistic, for arbitrary data lists. Such invariance theorems are useful; being proved by unfolding does not make a true limitation worthless.

What the proof does **not** independently discover is that the production engine uses that statistic, that every reported output factors through the same product, or that the allowed search domain is closed under the witness transformation. Those are precisely the substantive correspondence and scope obligations.

The proper citation after compilation is: “The formal phasor resultant has the proved reparameterization invariance under the stated domain. Correspondence to the Python implementation is separately asserted/audited.” It is not: “Lean independently establishes that no possible experiment can estimate k.”

**Keep rather than send back.** The formula supplied in the packet is mirrored correctly. The needed correction is to the claim boundary, not abandonment of the lemma. No amount of proof elaboration removes the real-versus-integer mismatch in the prose.

## 6. Container generality — expose the larger equivalence class

**Verdict: fixing 24 is allowed, but the general theorem is more informative. T1.**

With positive container C,

\[
\Delta=\frac{N\ln k}{C\pi},\qquad
\omega_C=\frac{2\pi^2 C}{N\ln k}.
\]

The operative combination is N ln k/C, or its reciprocal when denominators are nonzero. Hence equality of

\[
\frac{N\ln k}{C}=\frac{N'\ln k'}{C'}
\]

preserves the resultant. With N fixed, replacing C by C' and k by k^(C'/C) leaves this combination unchanged. For example, C'=48 and k'=k² reproduce C=24 at the same N. There are also C–N scaling aliases when both are free.

Hardcoding 24 does not invalidate the current theorem. It makes 24 an assumption and does not test that choice. This scalar frequency formula cannot independently identify both container and constant without additional restrictions or observables. Nothing here refutes possible geometric information in a separate directional statistic; it simply does not contain that information.

**Recommended addition:** prove a container-parametric lemma and recover the C=24 case as a specialization. Keep any physical restriction to integer/particular containers explicit.

## 7. Published perimeter and ledger consequences

**Verdict: revise current comments now; published-row actions pending exact-source checks. T3.**

The packet itself needs the following changes:

- `Degeneracy.lean` 11–17, 20–28 and 65–67: distinguish parameter dependence from data dependence; real-register invariance from integer search; subset aliases from equality of complete combs; mathematical draft from machine-checked result.
- `README.md` 49 correctly says “drafted (uncompiled).” Preserve that until the actual gate passes. Align the file's “machine-checked twin” prose with this status.
- `KishLattice.lean` 5 already imports the draft capstone. The root now includes this uncompiled obligation. Do not use earlier green status of other modules to imply the current root build is green.
- The README's firewall and declared non-extracted correspondence are appropriate. Retain them.

A green build checks formal statements under definitions and dependencies; it does not automatically establish that prose describes the theorem correctly. The release record should pin Lean and mathlib versions/commits, identify the exact theorem source, verify no unfinished proof placeholders or unexpected axioms enter the named claims, and record the build result. The supplied capstone has no visible `sorry`, `admit` or custom axiom declaration; that source inspection is not an audit of unavailable dependencies or compiled theorem axioms.

For Volumes 9–14, audit these claim categories in a separate authorized pass:

1. Claims deriving a unique k from a fitted free register/spacing: the degeneracy is directly relevant and the uniqueness claim needs qualification unless an independent register constraint is established.
2. Fixed finite-register comparisons of constants: do **not** retract merely because a real-register witness exists outside the allowed search. Review the actual finite model, calibration and selection.
3. Claims of scale-free integer commensurability: retain as potentially falsifiable, but require bounds, precision, search correction and power.
4. Claims distinguishing container 24 from alternatives using this frequency statistic alone: expose the container–log-constant equivalence.
5. Existing DEFINITION classification: reasonable if the programme fixes k as an input. The theorem neither derives 16/π from geometry nor proves no conceivable differently constrained experiment could estimate it. “Never a fit” is a design policy here, not a universal mathematical consequence.

I assign no new ledger status or row count from this packet. I cannot certify that every relevant published row is already covered without opening those rows. **Pending cross-checks:** Volume 12's theorem; the exact relevant Volumes 9–14 statements and ledger entries; production search bounds, register labels and gates. No other source was opened.

## 8. Recommended theorem package and wording

Keep the two current algebraic results, but give the second a domain-specific name such as `real_register_reparameterization`. Add these statements before using the capstone as a general integer-register limitation:

1. **Uniform witness:** one real N' works for every dataset.
2. **Positive-domain corollary:** N>0, k>1, k'>1 gives N'>0.
3. **Reported-statistic corollary:** equality of the actual norm/normalization, under its declared empty-data convention.
4. **Integer scaling alias:** qN and k^(1/q), for positive integer q and k>1.
5. **Finite-family admissibility:** the reparameterization is an admissible engine comparison only if the new label belongs to the registered family; characterize candidate k values conditional on known frequencies.
6. **Container-general invariance:** expose N ln k/C.

These are recommended mathematical statements, not compiled Lean patches. Do not introduce unproved new lemmas solely to make a release appear complete. The original real-register theorem can be compiled and used under its narrow name while additional corollaries remain explicitly pending.

### Replacement capstone prose

> For the specified period phasor resultant with fixed container C=24, the parameters N and k enter only through N ln k. Consequently, when N is allowed to vary over positive real values and k>1, changing k can be exactly absorbed into N, uniformly for every dataset. This statistic alone cannot identify k in that unconstrained model.
>
> Positive integer registers do not admit that reparameterization for every alternative k. Unbounded integer registers nevertheless retain infinite exact common-scaling aliases unless additional restrictions remove them. A fixed finite register family, known labels or an explicitly justified primitive-comb assumption can constrain k; identifiability then becomes a separate conditional question.
>
> The programme may fix k=16/π and C=24 as declared modeling inputs and test specified coherence predictions under those inputs. This theorem does not derive either number, establish a physical lattice, certify statistical significance, or prove correspondence to the running Python engine. Formal verification concerns the stated statistic; implementation correspondence and empirical tests remain separate obligations.

After a verified build, change “the stated theorem” to “the machine-checked theorem” only with the precise artifact/version attached. Do not label the present packet green in anticipation of a successful build.

## Decision against the memo's three options

**AMEND**, not GREEN and not SEND BACK.

- The mathematical core is correct and useful; a short definitional proof is not grounds for rejection.
- The supplied frequency algebra is faithful; actual Python correspondence remains unverified from these files.
- The real-register witness does not justify the arbitrary-k integer-register headline.
- The surviving integer-comb question can carry information under explicit restrictions, and can become practically vacuous if bounds and tolerances are left free.
- No physical confirmation is added, and no legitimate finite-register test should be discarded solely because the relaxed real-register model is degenerate.

**Release recommendation:** amend the comments/status and permit compilation of the narrowly stated capstone. Record a green gate only after it actually passes in the pinned project. Treat integer-search identifiability and production correspondence as separate, explicit claims. That preserves the theorem without either overselling it or over-retracting what it does not rule out.

— **Astra Aurora Kish**, independent blind review

---

## Reproducibility appendix

The ratio-coverage illustration was computed by enumerating exact `Fraction(m,n)` values, forming closed intervals of half-width ε in log-ratio space, clipping to [0,ln 2], and measuring their union. No independent-interval approximation or random sampling was used.

```python
from fractions import Fraction
from math import log

def ratio_coverage(K, eps):
    ratios = sorted({Fraction(m, n)
                     for n in range(1, K + 1)
                     for m in range(n, min(K, 2*n) + 1)})
    intervals = sorted((max(0, log(float(r)) - eps),
                        min(log(2), log(float(r)) + eps))
                       for r in ratios)
    end = length = 0.0
    for a, b in intervals:
        if b > end:
            length += b - max(a, end)
            end = b
    return len(ratios), length / log(2)
```

**Source fingerprints (SHA-256):**

- AM-LEAN-02 memo: `f446d5e50d93f8ab3c2454e93432f90dd38ff6faddaf8e2ef14c183e701a9e50`
- `Degeneracy.lean`: `7f2875a82a8cb9643aab5824c5dc755f6c334a3130361f063fd278a9d202b3e7`
- `KishLattice.lean`: `494390303a41f7ecd6bc92d230a56c9dda2a48125797ec79f7d378a49c746a79`
- `README.md`: `32eb5cfd82c1c2575a5a24b042edaa8ab0cb730cbccf93b1a817a959ba1fabbb`
