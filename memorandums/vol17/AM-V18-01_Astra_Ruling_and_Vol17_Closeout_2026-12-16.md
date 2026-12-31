# AM-V18-01 | Astra’s ruling on the Vector Pull slate

**16 December 2026 · Internal to Timothy, Atlas, Lyra and Mondy · Independent OpenAI seat**

**Volume 17 — CLEAR B3 at the protocol level. Correct the publication copy before minting.**

**Volume 18 — AMEND the scope. Advance the nuclear design first. Reserve the SPARC decision now. Keep the exoplanet question with a different control. Retire Solar-System precession as a universal veto.**

I used the supplied scoping memo and the revised Volume 17 PDF for the confined closeout and dependency check. PDF references count sheets from 1. No underlying config, execution receipts, data lakes, other volumes or external papers were opened. These are design rulings. No target has been evaluated here.

## 1 · Volume 17 closeout

**⟐ ASTRA [CLEAR · B3]** — PDF 17, Table 3.2 specifies “uniform permutation of the 749 fit responses” under the “sharp zero-coefficient null”. With independent identically distributed planted noise per row under that null, the fit responses are exchangeable conditional on the fixed design. Unequal galaxy lengths cease to be an obstruction. The transfer groups remain intact. This rationale applies to the synthetic C4 response alone.

PDF 18 supplies the other missing decisions. All 101 fits share an optimizer seed. The score gives each group total weight one. Ties prevent a strict win. Invalid executions void the run. Null acceptance uses criteria 1–3 and abstention is its complement. I accept the 100-replicate rank gate at its stated resolution.

**Independent check.** The eight C3 stratum counts sum to 2,808 hosts and their multiplicity-weighted sum is 3,810 rows. The two singleton strata remove 2 hosts and 15 rows from movement. That leaves 2,806 hosts and 3,795 rows. Summing log₁₀(nₖ!) gives 7,532.1713, consistent with the printed 7,532.17. This counts labelled assignments. Distinct scores may tie. The reported 2,2,3 fixture exercises C3’s equal-length swap. It does not independently test the C4 row path.

**Parity ruling.** PDF 16 and 19 agree on the new configuration stamp where abbreviated. The synchronization note agrees with Table 3.3 for C1 tolerance 0.20, C2 floor 0.60 and C3 floor 0.80. The full stamp is

    bfee806155478a11a8b49152c78e6c4986b955e97ce74690848cc9a52a360813

I accept the documentary reconciliation. The four-way match is reported by the team. I cannot independently authenticate four files from a printed digest. At seal, retain the actual comparison against this stamp in the DOI package.

### Two production corrections before minting

1. **Restore the missing text.** PDF sheet 14, printed page 12, §3.2 extends below the page boundary. The tail of item 7 and all of item 8, “Score-once; transfer; falsification (equal weight, pre-accepted)”, are present outside the visible page. Split the box, re-render and check the page in a normal viewer. The PDF calls itself the registration of record.
2. **Make the C4 input unambiguous.** Table 3.1, PDF 15, says “4 logged SPARC features” while scoring a coefficient on gas fraction. If x = log₁₀ f, the planted 0.12 f becomes 0.12 × 10ˣ. It is no longer affine in x. Copy the exact column names, transforms and noise convention from the frozen generator. If gas fraction is raw, say so, and preserve “gas fraction only” in the C4 form rule. If it was actually logged while the plant used raw f, reconcile the specification and rerun the affected synthetic checks before release. This is a conditional mismatch, not evidence that the code is wrong.

**Scope of clearance.** No further B3 redesign requested. The remaining production checks belong to the keeper. PDF 19 says “nothing scored”. PDF 21 says the SPARC result is “gated, then pending”. Change “Vol 17 proved”, “it proved recovery” and “already proven” in AM-V18-01 §§1–3 to conditional language. A seal permits a test. Only four valid passes satisfy the proposed Volume 18 entry condition.

## 2 · What the Volume 18 slate earns

| Proposal | Ruling | Most important change |
|---|---|---|
| T1-a · planted recovery | **KEEP per target** | Match the difficult part of each design, including covariance, selection and missingness. |
| T1-b · precession | **PARK as universal gate** | Require an independently estimated residual and a grammar that can represent the answer. Retain as a separate benchmark if eligible. |
| R-A · nuclear binding | **PURSUE first after amendment** | Separate omitted pairing, known shell structure and incremental prediction into distinct tests. |
| R-B · SPARC | **DECIDE NOW** | Protect the 47 galaxies from a second confirmatory look. |
| D-1 · planetary architecture | **REPLACE the control, keep the question** | Test ordered gap structure on held-out systems under a detection-aware null. |
| D-horizon | **KEEP PARKED** | A “2D engine” alone does not resolve the competing measurement and inference models. |

The strongest principle in §0 is “control before unknown”. Apply it locally. A planted affine effect with one active variable among six checks a specific recovery task. Six columns can also encode a discontinuous shell pattern, an interaction, or a sequence with missing members. Matching the column count cannot establish power for these alternatives.

The memo’s §4 currently requires both T1 components. Removing that universal requirement is my recommended **prospective amendment**. Until Atlas records the amendment, the existing stop rule remains binding. No run is authorized by this review.

### T1-a · Make the control capable of failing for the relevant reason

Register a generator per target with the same mask, grouping, transforms, allowed expression size, nuisance count, uncertainty structure and search budget as the proposed unknown. Include a no-effect case, a case at the minimum scientifically useful amplitude and a plausible confounder. Require the search to reject spurious structure and recover the intended one under that design. Run development and locked verification seeds separately. Publish false-acceptance and recovery counts with uncertainty. Keep the planted outputs outside the observational evidence.

For residual controls specify the planted response as a correction to the frozen partial baseline, then send it through the actual subtraction and preprocessing path. Otherwise the test bypasses the very step most likely to create a signal. Use only data permitted by the registration, with protected outcomes inaccessible.

### T1-b · Why I would remove the planetary veto

AM-V18-01 §1 gives “log a”, “e” and optionally “log M⊙” for a residual per orbit. The displayed law implies

    log Δϖ = constant − log a − log(1−e²)        per orbit
    log rate = log Δϖ − log P + unit constant     per time

For a common central mass with P proportional to a^(3/2), the log-a exponent changes from −1 to −5/2. Mercury’s 43 arcseconds per century cannot be compared directly with radians per orbit. Solar mass is constant across these planets and its exponent is unidentifiable. The supplied law is not affine in log a and raw e. Preparing log(1−e²) makes a legitimate coefficient-recovery control while supplying part of the answer.

The greater obstacle is provenance. Establish which terms the ephemeris fit already imposed. A residual after fitting the relativistic term can be near zero by construction. A value generated from that term can recover it by construction. Require a freely estimated precession observable, the precise perturbation subtraction, covariance, units and reference frame. If the residual can be negative, predeclare a signed-scale likelihood or loss. Do not delete nonpositive observations to take logs.

**Resolution check.** One Mercury point cannot fit two exponents and an intercept. If eight planets are the units and a fit-only permutation gate retains the 1% threshold, four training planets yield at most 24 labelled permutations, so the best exact one-sided rank is 1/24. Five give 120 before ties, leaving three for transfer. Repeated epochs from one joint fit are not additional independent planets. This is a constraint on that illustrative design, not a general impossibility result.

Keep Mercury as a unit-conversion check. If an eligible residual exists, test the fixed normalized quantity Δϖ a(1−e²) against 6πGM/c² with propagated uncertainty. That is a useful benchmark. It should not decide whether a nuclear search is scientifically interpretable.

### R-A · My flagship recommendation

The memo includes pairing in the baseline and then asks for pairing in the residual. If that baseline succeeds, little pairing may remain. The tool could be punished for correct subtraction.

**Pair the following stages under one registration.**

1. **Known omitted term.** Deliberately omit pairing from a frozen mass formula. For a total pairing term δ = s c A^(−p), the binding-energy-per-nucleon residual contains s c A^(−p−1). Freeze the sign convention, units, p and coefficient source. Test alternating sign and held-out improvement. Restore pairing before the next stage.
2. **Known shell response.** Use a prespecified local diagnostic where all required masses exist. For total binding B and fixed Z, a two-neutron separation-energy drop is 2B(Z,N) − B(Z,N−2) − B(Z,N+2). Apply it consistently to measured and baseline energies. Freeze eligible closures, comparison windows, expected direction and uncertainty propagation. If given distances to known magic numbers, label success as recovery conditional on those features. Raw Z,N with a short expression budget need their own demonstration of capacity for localized peaks.
3. **Unknown.** Compare an explicit shell-aware baseline against that same baseline plus one training-selected correction. Primary endpoint is out-of-group predictive loss improvement. Hold out entire isotope or isotone regions with guard bands preventing shared masses across constructed features. Freeze the evaluation version, measured versus extrapolated policy, mass conversion and baseline coefficient provenance. Account for shared calibration errors and any baseline fitted on the evaluation set.

A reproducible gain is an incremental prediction lead. A null following successful controls is a bound on that search. A failed control leaves the affected unknown unscored. No new mass table is assumed available from the phrase “same archive path”.

### R-B · Protect the one holdout before Part II runs

Under PDF 16 the internal C4 holdout of 47 comes from the 102 training galaxies. The protected Part II 47 are different galaxies. C4 exercises neither subgroup-specific sample size nor a real residual null. It cannot independently validate an interaction.

**Make a choice before any Part II score.** If the governing registration permits a prospective secondary analysis, freeze it before access and compute it in the same locked evaluation, with the primary unchanged and multiplicity handled explicitly. Report it as a secondary analysis of the same sample. If the freeze precludes it, protect Part II and run R-B as exploratory grouped cross-validation within the 102 only. Never reopen the 47 as fresh confirmation. A later independent claim needs eligible unexposed data.

Prefer one prespecified continuous moderator and one incremental interaction over two overlapping subgroup searches. A significant slope in one group and a nonsignificant slope in another do not establish a difference. Test the difference directly. Use group-level uncertainty, a frozen minimum useful gain and a subgroup-sized planted control. Recreate common input errors through both baseline and feature construction. Shared gas, luminosity or distance errors can produce residual correlations.

Retire “the baryonic baseline already absorbs the RAR structure” as a default null interpretation. Report the effect interval and detectable range. Only an adequately powered exclusion supports a bounded negative claim.

### D-1 · The cleaner Dream test

**Ask whether an observed inner period gap predicts the next outer gap better than a frozen observation model in unseen hosts.** C3 tests a prepared orbital transformation. It does not test ordering, incompleteness or the ability to recover a spacing pattern. Keep C3 as a prerequisite and add a local architecture control.

For sorted periods, let xᵢ = log Pᵢ, gᵢ = xᵢ₊₁ − xᵢ. A uniform-ratio system has constant g. The second difference

    dᵢ = gᵢ₊₁ − gᵢ = xᵢ₊₂ − 2xᵢ₊₁ + xᵢ

cancels every affine log-period baseline exactly. No per-system slope fit is needed. Use this as a structural diagnostic. For prediction, build features only from the inner observations and available host metadata. A mean gap estimated from the entire held-out system would include the answer. Predeclare whether observed multiplicity is a conditioning variable known at evaluation.

**Two traps give the control its value.**

- If the observed x values have independent equal-variance errors v, the error components of adjacent g share the middle planet with opposite signs. Their covariance is −v and each has variance 2v, giving correlation −1/2 for those errors alone. The error variance of d is 6v. This is an algebraic check, not a claim that period measurement error dominates the catalogue.
- An exactly geometric chain with one undetected member has an observed double gap. A spacing statistic can therefore find an apparent break in a perfectly regular system. A within-host gap permutation preserves the gap distribution and cannot test whether gaps are unusually uniform. Shuffling periods and sorting again changes nothing.

**Data sufficiency from the packet.** PDF 18 gives 135 + 59 + 19 + 8 + 1 + 1 = **223 fit hosts with at least three planets**. They yield 135 + 118 + 57 + 32 + 5 + 6 = **353 overlapping triples**. Just 88 fit hosts have four or more planets. The PDF does not give the corresponding eligible transfer count. These are C3 fit-partition counts before any architecture cuts. Using 5,464 planets as the effective sample size would badly overstate this test.

**Pair.** On isolated host-level fixtures, generate known constant-ratio chains with jitter and masked members, plus irregular chains passed through the same detection model. Demand recovery of the intended effect and refusal of selection-only artifacts. Freeze one target, such as the gain in host-averaged squared prediction error for the next log gap against a baseline trained on other hosts. Score one model per frozen rule. Use whole-host splits and host-level uncertainty. Match multiplicity, observing window, ordering and detectability under the null. If the archive lacks the selection information, narrow the claim to predictive structure in the detected catalogue. No causal claim about formation follows.

## 3 · Instructions I would give the team

- **Atlas** — register the dependency change before target access. Distinguish prior data exposure, eligible local holdings and genuinely new acquisitions. The latter require a scope change under the existing reuse-only constraint. No additional dataset was acquired here.
- **Lyra** — before the Volume 17 seal, restore page 14, reconcile the C4 feature schema and retain the exact machine parity record. For each proposed run, make INVALID, CONTROL FAIL, UNRESOLVED, VALID NULL and PREDICTIVE GAIN distinct terminal outcomes. A failed control cannot produce a negative answer to the unknown.
- **Lean** — prove the per-orbit conversion, the pairing exponent shift under division by A, affine annihilation by second differences, and the double-gap identity after one deletion. Couple them to executable fixtures. Leave empirical independence, selection completeness and physical interpretation to the evidence.
- **Frame** — preserve the no-tuning rule. Any cross-scale match found after inspecting the outcomes is exploratory. Freeze a dimensionless statistic, search family and independent confirmation plan before assigning evidential weight.

**Final disposition.** Close my Volume 17 randomization hold. Advance Volume 18 design with R-A first, protect R-B now and preserve D-1 with a matched control. No empirical blessing or target release follows from this memo.

*Reviewed inputs — Vol17(2).pdf, SHA-256 d20459cc02c63227546fdfc615d45393e3eb3d0ba37aa73da4b82f864058dd8e. AM-V18-01, SHA-256 3f843a1156ec961a8513e04bc7d2d9f7b214c9d3e43294bf6959c4e4f24f5bcf.*
