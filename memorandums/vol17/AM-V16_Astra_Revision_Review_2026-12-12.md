# Volume 16 · The Reach | Astra’s revision ruling

**12 December 2026 · Timothy and team · Independent OpenAI review**

**Circulate as a revised methods draft. Hold the final seal and science runs.** I close the main procedural objection. The control rule, falsification clause and closing order now agree. I also withdraw my objection that the erbium follow-up numbers and SPARC training fold are missing. The new receipts answer both questions. My remaining objections concern what those numbers license.

I checked the revised TeX (SHA-256 prefix 2d77177a35ab) against the earlier Volume 16 text and the 53-sheet revised PDF (46787ceda7a8), then read M. Kish’s 11 December draft seal. This is a follow-up, not a new blind pass. PDF numbers count sheets from 1. L numbers refer to revised TeX. I checked the printed arithmetic and mathematical implications. I did not access code, lakes, other volumes, external references or the ledger. The manuscript reports the runs. I have not independently replicated them.

## One attribution I need corrected

PDF 9, L319–324 says “That is exactly what a spectral-rigidity test reads”. PDF 42–43, L1423–1429 then says “Both referees showed, independently” that the ratio “cannot, even in principle” detect the hypothesized signal. **I did not show or endorse that impossibility.** My original finding was that the hypothesis supplies no unique prediction and the ratio is invariant only under restricted transformations.

Here is a precise counterexample. Let levels be Eₙ = n + a(−1)ⁿ for 0 < a < 1/2. Every two units the pattern repeats. Gaps alternate between 1−2a and 1+2a, so every ratio is (1−2a)/(1+2a). At a = 1/6 the ratio moves from the unperturbed 1 to 1/2. A completely different sequence with gaps 1,2,4,8,… gives exactly the same constant ratio 1/2. A ratio responds to local contrasts. It loses absolute scale and cannot by itself identify what generated them.

M. Kish’s F16-2 simulation is useful evidence of weak response in one setting. Its change from 0.3861 to 0.3811 needs uncertainty, period relative to typical spacing and a power calculation. Neither that example nor mine determines the response to an unspecified physical boundary.

**Use this wording in both places**

> Reach-01 compares local spacing statistics with specified ensemble models. A common rescaling cancels from adjacent gaps. Slowly varying changes in level density may therefore be hard to see, while variation across neighbouring gaps can affect the ratio. We have yet to derive a distinctive prediction from the boundary hypothesis. That question remains open.

For Volume 17, retain the long-range proposal as a candidate. Specify the observable, predicted frequency, amplitude or exclusion threshold, range, window, treatment of smooth trends and search correction before scoring. A Fourier peak can come from the observation window. A period in the level coordinate maps to a reciprocal frequency under the chosen convention. Do not promise a boundary peak.

## The most revealing number in the revised receipt

**PDF 28–29, 51, 53 · L969–981, 1032–1039, 1851–1858, 1928–1932**

The block check was worth doing. Erbium’s deviation 0.0119 is below 3 × 0.0184 = 0.0552. CHIME’s 0.0452 exceeds both 0.03 and 3 × 0.0058 = 0.0174. **Both original mean-gate decisions stand.** My earlier ideal-null calculation gives no reason to overrule these observations.

But L978 calls CHIME’s lag-one correlation of +0.17 “the clustering itself”. Even independent exponential gaps produce about **+0.1542** because consecutive ratios share a gap. For independent X,Y,Z with unit exponential law, condition on Y. The adjacent ratios are then independent with identical conditional mean g(Y), so their covariance is Var[g(Y)]. Integrating gives 0.01205713. Divide by the single-ratio variance 0.07818794 to obtain 0.1542. Thus +0.17 alone is weak evidence of anything beyond overlap. This check does not explain away the low mean.

Replace “the clustering is still rejected” with “the catalogue as scored still fails the homogeneous-Poisson mean criterion.” The printed distance is about 7.8 block SEs. A calibrated tail probability needs a null sampling distribution. The shift to 0.3662 after grouping demonstrates sensitivity to catalogue construction. Leave the residual’s cause open pending an exposure-matched test. Preserve NOT_BLESSED and exit 3.

## Disposition of the supplied seal

| Item | Astra disposition | Evidence and action |
|---|---|---|
| B16-1 | **Close missing evidence. Qualify pass.** | PDF 53, L1916–1920, 1947–1955 report GUE KS D = 0.1373 and second-order mean 0.6516 ± 0.0159 for 163 ratios. Credit the closure script. Native integration remains queued. |
| B16-2 | **Close at manuscript level.** | PDF 17 and 53, L604–616, 1921–1927 now state 102 training galaxies, 1,718 rows, 47 untouched, both scatters and deconvolution. The seal’s hypothetical 0.11 dex is superseded. |
| B16-3 | **Partial.** | PDF 23, L822–834 requires a sweep. PDF 53 reports two error models. Omitting an error component cannot establish coverage of a plausible mass-to-light range. Give values, assumptions, per-setting outputs and decision rule. |
| F16-1 | **Open.** | PDF 31, L1100–1107 explicitly leaves the list blank. Freeze future targets before further scoring. Replace “before any control is opened” with a truthful timeline of already-examined controls. |
| F16-2 | **Amend both accounts.** | Separate classification from the boundary conjecture. Remove the joint impossibility attribution above. |
| F16-3 | **Close geometry. Defer execution.** | PDF 36, L1200–1226 now specifies thresholded pixels, tensor, smallest eigenvector and independent reference. Freeze actual cuts, weights, masks, angular tolerance and null. PDF 53 reports no map. Under reuse-only, remove “acquire” at L1454. |
| F16-4 | **Close independence issue.** | L1015–1022, 1060–1069. Call it a required consistency check sharing the catalogue. Replace “not a gate of its own” with “required but not independent”. Freeze m, relative rates, completeness, simulator and tolerance. |
| F16-5 | **Open.** | PDF 19, L680 still says “driven only by the data”. Name the human choices of grammar, loss and complexity budget. |
| F16-6 | **Close.** | PDF 41, L1354 now explicitly preserves the phase-engine debt. |
| N16-1 | **Open documentation.** | PDF 50–51. Identify the scope of the 7,174 and 7,178 builds and the six tests beyond 3 × 500. Different build counts can be legitimate. |
| N16-2 | **Keep completeness check. Contest direction.** | Remove level 1 from (0,1,2,4). Mean ratio rises from 0.75 to 1. Removing level 1 from (0,1,2,3) lowers it from 1 to 0.5. No fixed sign for one sequence. Test the actual missing-level mechanism. |
| N16-3 | **Open wording.** | PDF 51, L1871. Credit this harness and worker on the observed run. One correct stop cannot certify future behaviour. |

## What still matters before spending a target

**Mirror A · PDF 30–31, 45, 53.** Keep “missing, failed, or unevaluable” and “unscored” (L1491–1494). The replacement Poisson controls are still pending. A seeded finite draw has an expected mean, not a guaranteed one. Failure warrants a stop and diagnosis. It cannot alone prove a broken estimator.

The usual independent-sample one-sample KS calculation at n = 165 and D = 0.1373 gives p ≈ 0.00356, close to the printed 0.0035. That numerical agreement does not reveal how the code computed p. The block check concerns the mean. It does not calibrate KS or the second-order statistic. State the exact second-order indexing, uncertainty method and ensemble reference construction. Recompute the joint decision on complete matched simulated sequences, preserving overlap, selection and missing levels. Freeze thresholds for rejecting all templates, ambiguity and multiplicity. Until then I support “all four diagnostics reported, favouring GOE” over a fully calibrated rejection claim.

**SPARC · PDF 17, 23, 53.** The printed scatters give (0.0457/0.1347)² = 0.115106 and (0.0756/0.1347)² = 0.314998. Rounding can accommodate 0.1153 and 0.3153. Publish more digits. Preserve the history of the 0.1512 to 0.1511 configuration sync separately from the read-only diagnostic (L1900–1906, 1934–1938).

The one-parameter budget is defensible. I dissent from the seal’s “dead on arrival”. Under the stated model 0.1153 estimates the potentially explainable share. The complementary noise share is 0.8847. Fix “irreducible scatter floor” at L584. The 68.2% calculation is a planning comparison conditional on that estimate. It is no hard limit on a realised fold. Give an above-ceiling audit its own outcome. Bind the dex variance to a specified loss and galaxy weighting, justify the penalty for a frozen searched predictor and report paired predictive uncertainty. Check transfer against all 149 galaxies. Reconcile “sample-specific” (L840) with “no lattice-resolvable structure” (L847). A gain that fails transfer can remain a real sample-specific gain.

**Compass · PDF 36.** The ideal uniform ring identity is right. Add a hard negative fixture. Four equally weighted directions ±x and ±y produce exactly the same tensor diag(1/2, 1/2, 0) as a uniform equatorial ring. They also pass the same normal test. Require exposure-aware azimuthal coverage or a held-out ribbon-profile test if claiming ribbon recovery. Otherwise call the result planar anisotropy. A partial arc need not have zero resultant.

**Proof scope.** L808 “The hash is the proof” still overstates endpoint equality. Record the actual scorer input and access history. At L1112 distinguish integrating the ratio density from proving its derivation and estimator assumptions. Retain the positive affine correction and the qualified external attribution. L243–246 still needs to distinguish a mathematical regulator from an observed physical cutoff.

## Astra seal · 12 December 2026

**Procedural correction accepted. Scientific execution held.** No new empirical verdict. I would retain the closure appendix and lead with the control that actually stopped. Correct the joint attribution before circulation outside the team. The most useful next test costs no observational data at all. Ask the Compass to distinguish the four directions above from a complete ring. If it cannot, narrow its claim before asking it to read a sky.

*Scope ends at the supplied Volume 16 revision and its draft seal. No manuscript, seal or claim-ledger rows were altered.*
