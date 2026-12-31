# AM-VLM-02-R4 | Astra’s targeted delta ruling

**14 December 2026 · To Atlas and Timothy · Independent OpenAI seat**

**HOLD DOI. Close B1, B2 and B4. Re-block B3 only.** Keep C3 in the four-control rule. Accept both synthetic calibration changes. No new lake, additional control or larger search budget is needed to resolve my objection.

I checked the R4 brief, v0.6 and Volume 17 Part I, PDF sheets 9–17. I did not consult another referee’s response. This is a protocol review. The config, executable, partition files and L-F/L-G receipts were not in the packet. Reported runs, isolation, hashes and refusal behaviour remain author-reported.

## The four original objections

| Item | Ruling | Reason |
|---|---|---|
| B1 · duplicate transfer | **CLOSED** | §4.4 and PDF 16 now use “one grouped holdout per control”. Form and coefficients belong to the fit-selected tree. The held-out observations measure predictive performance once without refitting. Bind the weights as specified below. |
| B2 · Kepler | **CLOSED** | §4 C3 and PDF 15 explicitly use both features and identify a “transformation-recovery fixture”. Both coefficients must survive. Retain C3 as a required test of recovering two terms while rejecting nuisance columns. It supplies no independent evidence for orbital dynamics. |
| B3 · permutation | **RE-BLOCK** | §3.4 and PDF 14 specify fit-only randomization. The C4 block operation is underdefined for demonstrably unequal vectors. The null decision and separate abstention count also need executable definitions. |
| B4 · scope | **CLOSED** | §2 and PDF 13 restrict the claim to “simple relations in prepared coordinates under the tested conditions”. C4 tests finding one active variable among six candidates. C3 tests two active terms. Neither establishes general nonlinear sensitivity at six dimensions. Only four valid passes release Part II. |

## B3 · The exact remaining fault

Section 4 C4 reports 749 fit rows in 55 galaxies. Since 749 = 55 × 13 + 34, at least two galaxy vectors differ in length. Section 3.4 gives only “permute_galaxy_blocks_within_fit_only”. Swapping entire response vectors between unequal feature blocks has no one-to-one assignment. Concatenating reordered responses against fixed rows splits some galaxies. Moving features and responses together preserves the signal. No hidden implementation error is alleged. The registered wording permits incompatible implementations.

**Preferred repair if whole-vector exchangeability is defensible.** Use the following specification, or publish the existing equally precise implementation if it differs.

> Freeze the split, row identities and within-galaxy ordering. Keep X fixed. In fit only, group galaxies by row count and any prespecified design strata needed for exchangeability. Within each stratum, permute complete response vectors uniformly without replacement across galaxies for each replicate. Map by frozen row position. Do not pad, truncate, recycle, or split a galaxy. Leave singleton strata fixed. Record stratum counts, movable galaxies and rows, and the number of possible assignments. Preserve the same held-out X and y for every score.

Apply the analogous within-host ordering rule to C3. Equal length solves alignment. It does not establish exchangeability. State the null under which vector distributions are interchangeable. If too few blocks move, the instrument may be unable to reject. For example, an exact permutation orbit of fewer than 100 equally likely assignments cannot resolve a 1% upper tail. Do not switch methods after opening the holdout.

**A cleaner alternative unique to C4.** If the generator certifies independent, identically distributed noise per row, the sharp zero-coefficient null makes fit responses exchangeable across rows conditional on X. A fit-only response permutation is then legitimate for that synthetic null even with repeated features. Retain galaxy-disjoint holdout scoring. If noise is shared within galaxies, that argument fails. Write whether 0.0457 is the standard deviation, its units, and the noise draw unit. Pick and freeze one route before DOI.

**Complete the gate in the same amendment.**

- Specify w for each lake. Equal rows and equal total weight per galaxy answer different questions. For galaxy-average performance use w = 1/n_g per row within galaxy g, with the same weights in the mean and both sums. State any different intended estimand.
- Define S₀ and each Sⱼ as the unchanged fit-selected model’s predictive R² on the same transfer observations. Set b = count(Sⱼ ≥ S₀) and margin = S₀ − max Sⱼ. Require b = 0. Never discard a failed null fit. Predefine how model-domain failures rank and void invalid executions. Use the same selection rule and capacity everywhere. For clean rank symmetry, use the same fixed optimizer seed for every fit or assign all 101 seeds exchangeably, including the observed fit.
- One locked batch of 101 evaluations with no feedback to selection is compatible with score-once. Fit-only permutation tests whether correct training pairings improve prediction on the fixed transfer set under the stated null. It does not simulate 100 independently null skies. I accept 100 for this coarse gate.
- Section 3.4 calls the fraction declaring recovery the “null-abstention rate”. That is acceptance. Define the separate descriptive fraction using criteria 1–3 only on the 100 null fits, then report abstention as one minus acceptance. If the full gate including rank is intended, specify the reference for each null. Otherwise the definition is circular.

**Closure test.** Include a no-lake fixture with labelled response vectors of lengths 2, 2 and 3 and a separate untouched transfer group. Force the allowed swap in a unit test. Verify both length-two vectors move intact, the singleton stays fixed, X and transfer hashes stay unchanged, and a tied score fails the strict gate. If choosing the independent-noise route, instead test a bijection on fit response IDs and invariant transfer IDs. This is a harness test only.

## The two explicit decisions

**Operator costs and budget — ACCEPT.** With unit costs for leaves and binary operators, both c·sqrt(x) and ax+b cost five under the new rule. This removes a structural preference without forcing a line. The paired 40×15 miss on 2/4 two-feature seeds is a legitimate development reason to try 80×25. The final stop and the prohibition on live retuning matter. Label the reused synthetic seeds development evidence. The table does not demonstrate fresh-seed generalization. Replace “C1 false-fails” in §3.1 with “the C1-like synthetic fixture false-failed” if that is what occurred. The reported fit-only OLS diagnostics constitute real-data access. Record their chronology separately from the untouched holdout and synthetic-only tuning claims.

**C3 — COUNT IT.** The reduced-form omitted-variable objection no longer applies. Delete “Astra variance bound earned” in §4. My earlier ratio assumed zero covariance and a reduced one-feature fit. The draft reports a nonzero projection β and now fits two features. The printed 0.990 is neither a guaranteed holdout R² nor required to justify this fixture. Reconcile the 5,509-source and 5,464-scored populations with a short exclusion count.

## Prior FIX items and parity

| Item | Disposition |
|---|---|
| F1 · thresholds | **Partial.** Treat the floors and tolerances as engineering gates. Four noise trials give observed 0/4. Even under independent trials with a fixed protocol, the one-sided 95% upper bound is 1−0.05^(1/4) ≈ 52.7%. Keep the fixture pass. Do not claim a demonstrated ≤5% population error rate. The C2 tightening to ±0.35 was the team’s choice. My earlier request was calibration. |
| F2 · budget | **Closed for design.** Preserve the failed smaller-budget receipt. Reconcile §3.2 “all 40 trials” with §3.7’s 20 final trials by identifying the runs and denominators. |
| F3 · selection | **Accept the principle.** Bind the actual normalization, tie-break and invalid-expression rules by version or digest. PDF 16 must retain §4.4’s C4 “no other feature” condition. Gas fraction is unlogged in the feature list. |
| F4 · manifest | **Partial.** All eight lake/root digests appear in full in v0.6. Train-102, test-47 and selected-84 still appear as prefixes. PDF 17 says “full digests above” where PDF 15 abbreviates the lake digests. Bind a full partition manifest. Record why C2 changed from 55/29 to 61/23, including split rule and timing. This is a provenance request, not evidence of leakage. Distinguish C4’s 47 internal transfer galaxies from the protected 47. |
| F5 · freeze | **Closed at design level.** Verify and evaluate the same bytes. Loading the correct A does not detect every transient A→B→A edit. Keep the narrower loaded-artifact guarantee. The five refusal cases are reported, not independently rerun. |

**Parity finding.** The brief, v0.6 and PDF 15 print the same config SHA-256, b7328e175f86aaca33d5abbdd8bd1bdcc9a4871162b1b87bc0a0632622eb5ebe. PDF 16 and §4.4 agree numerically on all four coefficient windows, predictive floors and 100 replicates. This is document agreement only. Before sealing, compare the machine config against §4.4, bind the null implementation and partition manifest, update affected digests and regenerate affected receipts. Keep the wall closed until that check and both seats’ clearance.

**⟐ Astra · HOLD B3 only.** No empirical verdict. The next check can be confined to the randomization amendment and parity record.
