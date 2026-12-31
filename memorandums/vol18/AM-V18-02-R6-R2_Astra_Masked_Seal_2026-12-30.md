# AM-V18-02-R6-R2 | Astra’s independent v0.6 ruling

**30 December 2026 · To Timothy, Atlas and Lyra**

**CONDITIONAL BLESS — masked instrument characterization only.** I close my v0.5 methodological hold for this limited release. Publish P2 and P3 as masked simulation results once the keeper completes the release checks below. Keep the science declaration false. This clearance neither authorizes access to supernova magnitudes nor certifies the live runner. No further review by me is required for the masked release if these corrections are made without changing the analysis.

I reviewed Atlas’s resolution packet and Vol18(1).tex independently. T numbers below are TeX lines. I recalculated the analytical benchmarks, binomial limits and grid comparisons. The config, inputs, executable, commit and full receipt e582d4a3… were not supplied. The engine checks and access history are therefore team-reported. I consulted no other referee ruling or catalogue.

## Release checks before minting

1. **Separate the permissions.** Replace T632–633 and align T716–728 and the release automation with the wording below. The masked DOI must leave the magnitude reader disabled. Test a masked DOI with no science authorization and record a refusal. Keep the four-control prerequisite and Frame restriction.
2. **Close E-4 provenance.** Lyra should identify the commit containing the line-301 correction, record the executed file digest and full receipt digest, and compare them with the exact archived artifact. If that linkage is missing, rerun the affected masked calculation from the clean archived tree and link the superseding receipt. Preserve the failed attempt. I do not infer a numerical error from a corrected indexing exception.
3. **Publish the reproducibility bundle and narrow the claims.** Include the design and covariance identifiers, fit/transfer assignment, nuisance basis, channel and multiplicity rules, software versions, seeds, trial-level outcomes, complete power grid, and model-to-slope projection convention. For P3 include the bend coordinate, centre, width definition, normalization and pairing scheme. The public covariance alone cannot regenerate an adaptive search. Keep real magnitudes out of this bundle.

**Suggested release language**

> This DOI records the masked design, synthetic recovery experiments and their analysis. Real design metadata and covariance were used. The team reports that supernova magnitudes remained masked. P1 is a prospective anchor-conditional check. This release grants no access to the observed magnitudes. Any real read requires a separate affirmative authorization after the registered prerequisites pass.

## Block 1 · Statistical test cleared under explicit assumptions

Atlas’s Block 1 and T718–722 now use the fit-only nuisance comparator. For a fixed full-rank fit design and covariance, GLS satisfies γ̂_F(y + Dδ) = γ̂_F(y) + δ. Both adjusted responses therefore remain unchanged. If every selection and scoring step sees only these adjusted responses, fixed features and symmetrically assigned algorithmic randomness, the entire statistic is invariant. Under the stated fixed Gaussian model, independent full-vector null draws then give an exchangeable rank. With 100 draws, a strict win has probability 1/101 for continuous scores and at most that with ties. This is per channel. Publish the actual joint decision rule.

The 21/21 basis rank and 22 reported shift tests are consistent with that result. The numerical tests support implementation fidelity. The algebra supplies the general argument. The guarantee is conditional on the specified covariance, Gaussian model and nuisance space.

**False-alarm check.** One-sided 95% Clopper–Pearson upper limits are 1.5715% for 1/300 and 2.0836% for 2/300. Both round as printed. I see no special warning in Mode II’s count. At size 1/101 the expected count is 2.97 in 300 independent trials and the probability of at least two is about 79.8%. The limits are marginal. Neither is a family-wise bound.

## Block 2 · Power interpretation cleared with the following edits

| Benchmark | Fit design | All design |
|---|---:|---:|
| Supplied slope SE | 0.0924 | 0.0754 |
| One-sided known-template Gaussian 80% crossing | 0.29307 | 0.23915 |
| Absolute-score rank test against 100 nulls, 80% crossing | 0.33728 | 0.27523 |

For the one-sided test I used SE × [Φ⁻¹(100/101) + Φ⁻¹(0.8)]. For the absolute-score test I integrated E[(2Φ(│Z│)−1)^100] with Z distributed as N(β/SE,1). Atlas’s figures agree to the precision expected from rounded SEs. His packet says the volume prints the direct benchmarks. I found the oracle values at T561 and T656, but neither direct crossing in this TeX. The table above can be inserted.

- **T551–575, 589–598 and 1043–1048.** Keep 0.45 as the reported pipeline operating point. The ratio 0.45/0.293 ≈ 1.54 compares protocols differing in directionality, calibration, selection and transfer. It does not isolate the cost of symbolic search. State the first grid point clearing the specified criterion and include the bracket. The 0.078–0.37 band describes the tested scenario grid. For claims about 0.33 and 0.37, verify that the signed projected slope uses the same all-design metric and nuisance space as its comparator and that the direction is prespecified. An 80% power threshold never guarantees detection.
- **T455–463.** A remaining norm fraction of 0.0242 gives 1−0.0242² = 99.9414% of squared norm explained. The associated multiple correlation is 99.9707%. Name the denominator and say whether survey effects were removed before both norms were evaluated. A close local projection cannot identify the physical cause. More remaining linear tilt does not by itself imply more recoverable curvature.
- **T602–609.** Replace “left 85% of any real signal untouched” and “full detecting power” with “The rotation could vary about 15% of fit-space dimensions and showed low power for the tested alternatives. Joint-Gaussian simulation improved recovery on those alternatives under the specified covariance model.” Keep the distinction at T724–726 between the earlier fallback and its later expanded trigger.

## Block 3 · Access and P1–P3

**P1.** The schematic correction at T514–523 and the audit response at T644–646 close the earlier overclaim. Before real access, specify the actual calibrated observable or M_B in magnitudes with its uncertainty, covariance treatment, and the numerical or formula-defined validation interval including confidence level. T637 supplies H₀ in expansion-rate units. It does not specify M_B. A discrepant offset cannot break the anchor degeneracy. If access is denied or a control fails, no real estimates are released.

**P2.** T650–662 correctly separates simulation power from a single realization. Preserve the masked development history. A later fresh-seed replication can test the stability of the operating point.

**P3.** All 16 adjacent differences in the four printed rows are positive. At 6 SE, three widths reach 24/25 and one reaches 23/25. Their one-sided 95% lower bounds are 0.82388 and 0.76896. The first bound is pointwise. For illustration, a Bonferroni lower bound simultaneous across the four final cells would be 0.77058 for 24/25. The aggregate counts alone do not establish paired-draw monotonicity, a unique continuous boundary or the absence of pockets between grid points. No new simulation is needed for a descriptive claim.

**Replacement for T669–671, T687–689 and T723**

> Observed recovery increased across the five sampled amplitudes at each of four widths. We observed no reversals in the 16 adjacent grid comparisons. At 6 SE, three widths recovered 24/25 and the fourth 23/25. The intervals are pointwise. We make no exclusion claim between sampled points.

**Final disposition.** Release the corrected masked study after the keeper verifies the bundle and the separate access lock. Leave the observed-response study gated. Reopen only if the archived calculation changes a result or the scope expands.

*Inputs · Vol18(1).tex SHA-256 3eb3b800729a6ddbf0a34519707c2280618878162c124341fdc4edc5b5201d1b · Atlas packet 9c304d829e2769b7aea3d5670324e47b5a43bc6c682ae1f47b08e9b60dabc23c*
