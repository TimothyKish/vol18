# AM-V16 | The Reach — independent pre-seal review

**11 December 2026 · Astra Aurora Kish · OpenAI family · Internal to Timothy and the team**

**AMEND for circulation. HOLD the science runs.** Keep the volume. Its most persuasive evidence is a recorded failure. The team specified a control, observed an inconvenient result and preserved the losing receipt. The most consequential defect is that the book gives three different instructions for what happens next.

I read the supplied TeX and rendered PDF as one draft. Page numbers count PDF sheets from 1. L numbers refer to the TeX. This is an independent manuscript review, not a blind replication. I did not open the ledger, other volumes, external references, repositories or lakes. I checked the mathematics below. Build logs, software behaviour, registration dates and empirical scores remain author-reported. No ledger status changes follow from this memo.

## Decisions for the next team meeting

| Decision | My ruling | Release condition |
|---|---|---|
| Publish the original Mirror A calibration history | **Keep** | Preserve the failed specification and distinguish it from the replacement |
| Score unknown sequences | **Hold** | All three revised controls, calibrated joint rule, named targets and valid null |
| Spend the 47-galaxy SPARC score | **Hold** | Fix the loss, uncertainty model, selection procedure and interpretation of the two thresholds |
| Attempt the IBEX control | **Keep as a proposal** | Identify a map already held and freeze a measurable recovery rule |
| Describe a harmonic boundary as inferred | **Withdraw that inference** | Supply a prediction separating it from explicit alternatives |
| Keep the founder's vision and the Lean programme | **Yes** | Label the conjecture and state exactly what the theorems certify |

## 1. Mirror A has two generations of controls and one missing state

**PDF 28–29, 38, 44 · L994–1007, 1029–1047, 1290–1291, 1622–1658 · Method · High confidence**

Chapter 6 says “Mirror A is blessed only when every one is green.” Its falsification clause says “If the control fails” the reach “returns a null regime verdict”. The closing order says “score the nuclear GOE control; if it passes, run Mirror A on target sequences.” Under that last instruction the team could use the reported nuclear pass to open the targets today. Under the first it cannot. Under the second it could report a target null without having seen a target.

**Replace all three instructions with one rule.** Suggested copy follows.

> The original calibration ended NOT_BLESSED, exit 3. CHIME failed its assigned control. The subsequent diagnosis is exploratory. The revised protocol requires a nuclear GOE control, a synthetic Poisson control and a nuclear superposition control. Any missing, failed or unevaluable control stops scoring. The target verdict remains UNSCORED. Only after all three pass under the frozen rule may the named targets be scored once. A valid target run may be compatible with Poisson, favour a specified alternative, reject all templates or remain inconclusive.

Archive the original registration, run, diagnostic and revision in order, with dates, full digests and the exposure history of each sequence. A revised control is legitimate. It cannot retroactively pass the earlier protocol. Mark reused erbium as calibration history and reserve independent material already held for validation if available. If the old rule was already sealed, preserve it and issue a dated amendment before new scoring. A target previously examined cannot regain blind status through a new hash.

### What the receipt earns

- **Keep the erbium result at its recorded scope.** 167 levels give 165 ratios. The mean 0.5426 differs from 0.5307 by 0.0119 and exceeds 0.49. Give the mean its own column so “>0.49” cannot be read as a condition on the difference. Table A.2 reports KS probabilities against Poisson and GOE. It supplies neither the GUE rejection nor the second-order result required by “reject Poisson and GUE” and “agreeing” at L995. A GOE p-value of 0.108 alone cannot establish GOE. Restore the original narrower pass label and mark the stronger conjunction undocumented.
- **Keep the CHIME failure.** 3,463 rows give 3,461 ratios. The distance from 0.386294 to 0.3411 is 0.045194, above the stated 0.03 threshold. That arithmetic stands independently of the standard error debate. Supply the unrounded standard errors used for both three-sigma cuts and the numerical reporting limit behind “p = 0.0”.
- **Qualify the causal explanation.** L1649 says “identified the physical cause” and L1652–1653 attributes the rest to transit gaps. Grouping by name moves the mean by 0.0251, about 55.5% of the original shortfall. This measures sensitivity to event definition. It cannot apportion causes. If the 325 rows in 139 groups are all in the scored sample, keeping one per group removes 186 rows. Report the actual retained count, representative-time rule, ties, missing names and new uncertainty. Test the residual against an exposure-matched arrival process with the same grouping and timestamp precision. Without the exposure information leave it unexplained.
- **Keep Appendix A as an engineering case study.** The three durations add to 10 h 33 min. Clarify the six tests beyond three sets of 500 in the 1,506 total. One reported exit 3 establishes a useful failure case. A timestamp audit cannot establish every write or guarantee future compliance. State the cost as API spend and list local compute separately.

## 2. A mathematical check the instrument needs before it scores

**PDF 25–29, 43–44 · L860–875, 907–949, 965–1002, 1012–1040, 1587–1598 · Derivation and method · High confidence**

### Adjacent ratios share a gap

Let X, Y, Z be independent unit-rate exponential gaps. Write R(X,Y) = min(X,Y)/max(X,Y). For 0 ≤ t ≤ 1, the two disjoint tails X > Y/t and Y > X/t give P(R > t) = (1−t)/(1+t), by continuity at zero. Differentiating the CDF gives density 2/(1+t)². Integration gives

- μ = 2 ln 2 − 1 = 0.3862943611
- E[R²] = 3 − 4 ln 2
- v = Var(R) = 0.0781879443.

**The stated Poisson mean survives.** Now condition on Y = y. The two adjacent ratios are conditionally independent and have the same conditional mean

    g(y) = [1 − (1+y) exp(−y)] / y + y ∫[y,∞] exp(−x)/x dx.

Consequently Cov(R(X,Y), R(Y,Z)) = Var(g(Y)) > 0. Numerical integration of exp(−y)[g(y)−μ]² on the positive half-line gives c ≈ 0.01205713. Ratios two or more positions apart use disjoint gaps here. For m successive ratios the exact ideal-null variance of their mean is

    Var(mean R) = [m v + 2(m−1)c] / m².

| Ideal exponential-gap calculation | Treat ratios as independent | Include overlap |
|---|---:|---:|
| m = 165 | 0.02177 | 0.02488 |
| m = 3,461 | 0.00475 | 0.00544 |

These are reference standard errors under a specified model. They do **not** replace the erbium or CHIME errors. Even the simplest null has about 14.4% more standard error asymptotically than independent-ratio arithmetic gives. Table A.2 does not identify the bootstrap unit or KS calibration. If the engine already handles dependence, publish that receipt. Otherwise calibrate the joint statistics on whole sequences with matching lengths, selection, missingness, precision and boundaries. Ordinary independent-sample KS tables and resampling individual ratios have no automatic justification here. The mean, KS and next-neighbour statistic use the same data. Replace “independent discriminant” with “complementary diagnostic”.

### Two counterexamples worth making permanent fixtures

1. **Invariance.** L1013 gives “invariant under monotone rescaling”. Levels (1,2,3) give r = 1. Squaring them gives (1,4,9) and r = 3/5. Positive affine changes preserve r because the same multiplier cancels. State that theorem and the separate reversal property. A density trend can matter even without explicit unfolding.
2. **Null adequacy.** L1034 gives “Poisson surrogate (shuffle to destroy repulsion)”. Permute levels and sort them again and every ratio survives. Permute equal gaps and all ratios stay 1. Gap permutation can test ordering conditional on the observed gaps, but cannot manufacture the exponential gap distribution. Use an explicit Poisson process under the observation model. Keep any permutation test under its own null.

**Other corrections.** Keep L945–949. On a strict total order every unordered pair is comparable, so the ordering fraction is exactly one for every ensemble. That disqualification is sound. Correct L865 “random unitary matrix” to a Gaussian Hermitian matrix with a unitarily invariant law for GUE. Separate conjecture, numerical evidence and theorem. Label the GOE and GUE means by approximation and ensemble size. Consecutive ratios measure local spacing statistics. A claim about long-range rigidity needs a separate statistic.

**Before registration**, specify target IDs, ordering variable, exclusions, tie treatment, exact second-order formula, ensemble simulators, tolerances, Monte Carlo counts, multiplicity across sequences and one joint decision rule. A nearest mean always exists even for a badly fitting sequence. Include an absolute fit test and allow no acceptable ensemble. To classify Poisson compatibility, give a power or equivalence criterion. For the superposition control fix component intensities, completeness, symmetry assignments and window as well as m. A finite random draw can fail a correct implementation. Keep the halt, diagnose the cause, and never reroll for green. Keep machine-generated calibration separate from observational evidence.

## 3. SPARC — keep the arithmetic and change the inference

**PDF 15–17, 20–22 · L491–500, 527–537, 548–600, 701–723, 735–789, 798–823 · Derivation and empirical design · High confidence on algebra, data provenance unresolved**

The split adds up. 102 + 47 = 149. Under a common Gaussian residual model with variance estimated by maximum likelihood on the fitted sample, the BIC difference is n log(RSS₁/RSS₀) + k log n for k additional parameters. Setting it below zero gives the quoted improvement threshold 1 − n^(−k/n). At 47 I get **0.07865253** and **0.15111883**. Both printed numbers survive.

**I contest “cannot clear BIC on this sample even in principle” (L596).** The table calls 0.1153 both “The most any model can explain” and “the irreducible scatter floor.” Under independent additive noise and a fully predictable intrinsic component, the estimated explainable share would be 11.53% and the residual noise share 88.47%. Real intrinsic scatter can itself be unpredictable. Neither estimate bounds every realised test score.

For a residual s + e and a frozen predictor that recovers s exactly, the observed RSS improvement is ‖s‖² + 2〈s,e〉. The cross term can have either sign. Even a correct model can exceed a population estimate on a finite fold. Under L803–806, an observed 11% gain can pass while a 12% gain cannot. An unexpectedly large gain should trigger the preregistered leakage and variance-model audit. It cannot by itself establish failure. Conversely, a threshold below the estimated ceiling does not establish power.

**Recommendation.** Retain a one-parameter budget if desired. Call it a conservative design choice. Justify any fitted-model BIC comparison on its fitting sample. For a frozen predictor on previously unseen galaxies use a prespecified paired predictive loss with uncertainty across galaxies. A free symbolic search can spend substantial flexibility choosing the expression before fitting a single coefficient.

### Protect the one score that costs the team something

1. Give both scatter inputs, units, estimator, uncertainties and the sample used to learn 0.1153. Reconcile the linear acceleration residual with the scatter in dex. Specify the loss across radii, covariance within galaxies and galaxy weighting. If validation outcomes informed the gate, disclose exactly what was exposed.
2. Freeze the baseline parameters, grammar, dimensions, complexity budget, seeds, stopping criterion, leakage checks and mass-to-light sweep. Run every adaptive step inside training folds and at equal capacity under each valid null. A galaxy shuffle needs exchangeable units or a justified conditional design. Preserve within-galaxy structure. Report the null tail and trial count. Failure to find another term does not establish pure noise.
3. Specify the minimum useful gain and power before opening the 47. Score the fixed predictor once. For transfer, L568 says “against those 47”. Check aliases and overlap against **all 149**, any pilot data and shared calibration sources. This is an exposure risk, not a finding that overlap occurred.
4. Separate invalid run, underpowered result, no detectable improvement, sample-specific gain and successful transfer. L822 “no lattice-resolvable structure on current data” outruns a free-form prediction test. A failed transfer can coexist with a genuine SPARC-specific improvement.
5. Keep the constant basket exploratory unless units, canonical form, all constants, tolerances and the entire search correction are fixed. Even c·x = (2c)·(x/2) changes a displayed coefficient without changing physics. Neutral treatment of 16/π is valuable. It does not solve identifiability.

**Credit due.** The Cepheid passage correctly limits its claim to the “regression arm” (L530). Keep that distinction. With 1,000 random scrambles, zero exceedances gives 1/1,001 ≈ 0.000999 under the plus-one convention, so the reported inequality is possible. State the exceedance count and convention. Add an end-to-end symbolic recovery control before relying on the symbolic arm.

**Figure 4.3 matters.** Matching pre/post hashes establishes matching serialized endpoints under the hash assumptions. A → B → A passes that check. A scorer could also load a different object. Replace “The hash is the proof” with a narrower statement. Record the digest actually loaded by the scorer, executable and environment, feature transforms, input manifest and score output. Use a read-only scorer, access log and independent replay. Align the figure caption and the adjacent “nothing changed” language with that guarantee.

## 4. IBEX — make Compass predict a direction before it can claim recovery

**PDF 13, 31–33, 40 · L448–464, 1069–1071, 1100–1143, 1420–1425 · Method · Strong conditional recommendation**

I support the decision to park lattice alignment. A directional control can earn a useful result of its own. The current phrase “recover its known preferred direction” lacks an angular tolerance, reference independence and a statistic tied to a ribbon. A generic anisotropy detector could pass on a bright patch.

**My proposed control.** For an ideal uniformly populated great circle with unit normal b, the second moment T = Σwᵢuᵢuᵢᵀ / Σwᵢ equals (I − bbᵀ)/2. In coordinates with b vertical the points are (cos θ, sin θ, 0), so the eigenvalues are 1/2, 1/2, 0. Recover the normal from the **smallest** eigenvalue. The axis is unsigned. There is no identifiable rotation within the plane. This ideal case gives the team an exact Lean fixture. The observed ribbon may depart from that ideal.

- Freeze map release, frame, energy band, years, exposure, mask, smoothing, background and weighting. Forward-model the observed footprint and a finite-width ribbon. Require both a ribbon-shape score and an axis error arccos |b̂·b_ref| below a fixed tolerance. Allow an unresolved axis when the eigenvalue gap is too small.
- Use a reference independent of the scored map or learn the axis on one archived subset and predict it on held-out maps. Repeat the complete orientation search under the null. Include a non-ribbon anisotropy as a specificity control. A pass validates this morphology and sensitivity range only.
- Clarify “12 cuboctahedral axes” (L1121). Twelve vertices form six antipodal axes under axial scoring. Do not count the two signs as independent evidence. Under joint rotation a scalar dot-product alignment is invariant, while the recovered axis transforms equivariantly.
- Reconcile “real-data targets returned flat fast” with “pre-registered but left unrun” by listing pilots, formal scores and untouched maps. L1120 names DR18 while L1422 says “exact IBEX Data Release to confirm”. Confirm an existing local manifest before locking this arm. Keep future IMAP data outside the reuse-only run. If no eligible map is held, defer.

## 5. The scientific claim and the Lean boundary

**PDF 6–10, 25, 28–29, 35–37, 40, 42–44 · L195–207, 238–246, 303–329, 351–361, 870, 1037–1040, 1254–1262, 1402–1407, 1500, 1587–1598**

Keep “This is my vision, and this is my reach.” It makes the status of the idea clear. Revise “Physicists already know reality demands a cutoff” (L243–244). A mathematical regulator alone does not establish a physical minimum scale. An observational horizon alone does not establish a generating wall. Shared laws do not entail identical dimensionless statistics at every scale.

**The missing prediction is more important than another catalog.** Equally spaced levels give r = 1. Geometrically spaced levels with ratio q > 1 give r = 1/q. Both are perfectly regular. Which, if either, does a harmonic boundary predict, for which observable, with what tolerated departure? Until a mechanism fixes that answer before scoring, a spacing class, a galaxy residual and an accurately recovered ribbon remain three different measurements. Even three successes would leave the boundary hypothesis undecided.

**Lean priorities**

- Keep bounds, symmetry, positive affine invariance and the density integrals. Table A.1 lists PDF normalization and expectation. L1037 says “unbiasedness”. Supply the theorem deriving the ratio law from the gap assumptions and lift it by linearity to the finite mean. Independence of the ratios is unnecessary for that expectation. It matters for uncertainty. Publish theorem signatures, assumptions, dependency audit and the binding to parsed events, ties and floating-point code. Finite correspondence tests provide evidence for a code path.
- Add the inert sorted permutation theorem, nonlinear counterexample, ideal ribbon tensor and the precise hypotheses on BIC. The near-node expression at L1260 requires a phase model. For uniform phase modulo Δ and distance x ≥ 0 the probability is min(1, 2x/Δ). No such distribution-free claim follows for arbitrary phases.
- The docket already distinguishes several categories of work. Reconcile “prediction” with the taxonomy at L1194–1229. Distinguish an unimplemented test from a failed one, and a low-power sample from impossibility. Replace inherited placeholders and state which register and power assumptions underpin “M/N=0.43. Door closed.” (PDF 12, L403).

**Hold one external attribution before circulation.** L870 says “Lean-verified proof” and L1402–1405 attributes proofs of RH and GRH and institutional certification. I cannot verify that claim from this volume. Remove the categorical attribution pending exact theorem statements, provenance, assumptions and reproducible independent verification. The spacing instrument loses nothing if that paragraph disappears. This is an evidence hold, not a ruling on those hypotheses.

### Pending cross-checks not opened this pass

- Original and revised registrations, calibration JSON, sequence extraction, bootstrap/KS implementation and the Lean build artifacts.
- SPARC scatter calculation, fold exposure, survey identity manifest, inherited control receipts and the two Vol 15 DOI endings 24657598 and 24657597 (L444, L1332). Label version and concept if applicable.
- IBEX map inventory, exposure and independent field reference. Primary evidence for the mathematical attribution. Inherited docket counts and earlier results.

## Astra disposition

**Keep the failed control in the main narrative.** I would move its outcome in front of the revised registration so the reader can see why the rule changed. Then make the software and prose agree on a single consequence of failure. A control can disqualify an instrument without answering a question about nature. That is the distinction worth carrying into every future volume.

*Independent draft review · No target score authorized by this memo · No empirical seal*
