# AM-VLM-02-R2 | Astra’s blind pre-seal ruling

**14 December 2026 · To Atlas and Timothy · Independent OpenAI seat**

**HOLD DOI · 4 BLOCK · 5 FIX · 2 NIT.** Keep the symbolic control. Its strongest contribution is testing whether the engine selects a simple explanation when more complicated ones are available. The current table lets one successful holdout score count twice, while the Kepler control could reward recovery of a catalogue calculation. Both are avoidable.

I read the blind brief and Volume 17 Part I only, without the other referee’s response. The brief describes a separate registration. I received the instructions and PDF, and found no separate AM-VLM-02 registration in the packet. Chapter 3 explicitly calls itself “the pre-registration of record” (PDF 12), so I ruled on that text. All page numbers count PDF sheets. PDF SHA-256 fbbb4abbc42d2450e420877473eab204950e8cd5e14032a18eb96237f895b0f3. No lake, engine, other volume, ledger or external source was opened. No control was scored. The stated DOI refusal remains author-reported.

## BLOCK 1 · The five tests do not define five decisions

**PDF 13 §3.2 and PDF 15 §3.4, Table 3.2 · Degeneracy and transfer**

Row 4 says “Fit floor — held-out R² ≥” with 0.50, 0.60, 0.80. Row 5 says “Transfer — slope in tol and R² ≥ on held-out split” with 0.40, 0.50, 0.70. For the same split and prediction, row 4 implies the R² part of row 5 in every case. A frozen line has the same slope wherever it is evaluated. If that is the intended slope, row 2 already implies the remainder. If another slope is estimated, define it and explain how it respects “No re-fit, no re-gate.” There is no evidence here of a separate second holdout.

**Repair.** Use one mandatory grouped holdout per control. Remove “Where a held-out split exists”. Choose one model on fit data only. Score its canonical form and coefficient there. Keep one predictive R² floor on the untouched groups and one matched permutation test. Strike redundant row 5. If two floors are desired, explicitly assign one to fit and one to transfer before any score, then calibrate both. Do not quietly reinterpret the existing table after scoring.

Define R² = 1 − Σw(y−ŷ)² / Σw(y−ȳ)² using the held-out weighted target mean, with no recalibration. Freeze weights and units. A squared correlation would give 1 even for predictions shifted by a disastrous constant. Require all predictions finite and a nonzero denominator. A model-domain failure is a model failure. Invalid data, split or execution is UNSCORED. Record a frozen-model error separately from an optional held-out descriptive slope.

## BLOCK 2 · Establish what C3 actually measures

**PDF 14 Table 3.1 and PDF 15 Table 3.2 caption · Inject-and-detect, omitted variables and identifiability**

The draft says “scatter, not bias” because the range is about 3.5 dex. Write x = log₁₀ a, m = log₁₀ M⋆ and y = log₁₀ T. The stated reduced-law argument gives, for a linear projection with intercept,

    slope = 1.5 − 0.5 Cov(x,m)/Var(x)

when other errors are orthogonal. A shift beyond ±0.15 occurs if |Cov(x,m)/Var(x)| > 0.30. For m = constant + 0.32x the recovered slope is 1.34 with perfect R². Kepler holds exactly and the instrument would fail. This is an algebraic counterexample, not a claim about the planets in the lake.

Even with zero covariance and no other errors,

    population R² = 9 Var(x) / [9 Var(x) + Var(m)].

Thus R² ≥ 0.80 requires Var(m) ≤ 2.25 Var(x). The range cannot supply that bound. A catalogue can have almost all x near the centre and just two endpoints. Other measurement error and training uncertainty further complicate predictive R².

**The more dangerous failure is a false PASS.** Was a calculated from T and an assumed mass, or T from a? If so, held-out hosts inherit the same algebra. A perfect score could certify the pipeline’s recovery of that transformation. It cannot independently validate a dynamical measurement. The PDF provides no field lineage to decide this either way.

**Repair.** Before sealing, classify the existing fields by derivation, flag imputed or model-derived values, and specify eligible systems. Use independent measurements where established. Otherwise retain C3 as a transformation-recovery fixture and narrow the licence. If provenance is unknown, designate physical validation UNEVALUABLE. Do not turn missing stellar masses into an independence assumption. No new acquisition is necessary to take the narrower route.

## BLOCK 3 · Specify the randomization experiment

**PDF 13 §3.2.3 and PDF 15 row 3 · Null adequacy and resolution**

“row scramble; reps = 100, seed 0” and “exceeds all 100 scrambles” specify the count but leave the null hypothesis and unit unresolved. C3 has 5,512 planets in 4,066 systems. Grouping the split by host does not make the individual rows exchangeable. Even disjoint hosts can share catalogue pipelines. Permuting rows can destroy structure retained in the real path.

**My ruling on 100.** Keep 100 for a coarse, prespecified rank gate if the law should dominate. With exchangeability, symmetric scoring and valid random permutations, let b count null scores at least as large as the real score. Then p = (1+b)/101. A strict win gives 0.009901. It does not estimate a stable 99th percentile. With independent draws and conditional exceedance probability q, the chance of clearing the gate is (1−q)¹⁰⁰.

| q | Chance of beating all 100 |
|---:|---:|
| 1.0% | 36.6% |
| 0.5% | 60.6% |
| 0.1% | 90.5% |

After 0/100 exceedances the exact one-sided 95% binomial upper bound is 2.95%. That describes Monte Carlo uncertainty conditional on the score. It does not invalidate the rank test. A fixed seed makes one draw repeatable.

**Choose one policy before sealing.** My preference for a consequential gate is 999 permutations with p ≤ 0.01, allowing b ≤ 9. Requiring zero wins against the real score at 999 changes the level to 0.001. If compute dictates 100, retain the existing strict rule, report b and the top-null margin, and never reroll a near miss. If the intended claim is specifically a 95% upper bound below 1% with zero exceedances, 299 independent draws suffice. These are distinct design objectives.

**Freeze the algorithm.** Split first. Define the null and justify the exchangeable groups and any strata separately for each lake. One possible C3 design permutes whole response vectors only across comparable equal-size hosts with predetermined within-host order and separately within fit and transfer. Audit singleton strata and residual dependence. If that design is indefensible, use a different justified null or narrow C3. Never shuffle across the fit/transfer boundary. For real and null alike, run the complete same selection on fit only, then score exactly one unchanged candidate on the corresponding holdout. A holdout maximum across candidate expressions is a different test. Freeze ties, invalid expressions, seeds and failure accounting.

“Go silent on scrambled data” (PDF 12) is a separate property. A search that always emits elaborate formulas can still lose all 100 comparisons. Either call this a predictive rank gate or count how often the same acceptance pipeline declares a recovery on null fixtures. Do not describe relative superiority as demonstrated abstention.

## BLOCK 4 · Limit the licence and close every branch

**PDF 10 §2.1, PDF 12 §3.1, PDF 13 §3.2, PDF 15 §3.5 · Representation, capacity and overreach**

“blessed for unknown targets” and “the bless transfers exactly” exceed the evidence. The strongest counterexample is a program that only ever fits an intercept and one slope. On these prepared features it could pass all three controls with no capacity to discover a nonlinear residual. The three domains are useful. They test one mathematical family. Pre-logging is honest when declared. It supplies much of the representation.

**I would sign this narrower rule.** All three valid passes license a frozen exploratory SPARC run under its own registration. They establish recovery of simple affine relations in prepared coordinates under the tested conditions. They cannot establish detection power for an unspecified residual or turn a null into evidence that no law exists. Preserve the requirement that all three pass before opening SPARC. If C3 is reclassified, explicitly state that the three include a pipeline fixture.

| Outcome | Binding disposition |
|---|---|
| Invalid execution, required provenance unresolved for the stated claim, missing control or breach | UNSCORED for affected claim, no release |
| C1 fails, any C2/C3 | Hold SPARC. Report each domain result separately |
| C1 passes, neither or exactly one of C2/C3 passes | Credit the passing benchmarks only. Hold SPARC |
| Three valid passes | Limited licence above. No discovery or general null licence |

A valid benchmark failure belongs to this frozen protocol and budget. A genuine recovery in one domain survives a failure elsewhere. Avoid promoting a single C1 success to every Cepheid-like population.

## FIX · Required in the sealed revision

**F1 · Tolerances and power (PDF 15).** The three half-widths are approximately 6.0%, 13.0% and 10.0% of the references. The packet provides no calibration of the joint success probability. They are defensible engineering targets if labelled as such. C2’s [3.35, 4.35] cannot discriminate 3.85 from 4.0. Document whether 3.85 came from the same galaxies and why its velocity and mass convention matches. Keep one center. C1’s earlier empirical slope is a replication benchmark, not an independent prediction.

For scale only, assume a correctly specified homoscedastic affine model, 55 fit galaxies with representative predictor variance, true slope 3.85 and population R² = 0.60. The approximate slope SE is 3.85√[0.4/(0.6 × 54)] ≈ 0.428. A normal approximation puts about 76% inside ±0.50 before the other gates. This is not a SPARC estimate. The floor alone does not ensure reliable recovery. Publish operating characteristics over a prespecified noise and predictor-spread grid.

**F2 · Budget and comparator (PDF 13).** “able to express each target” establishes existence. It says nothing about finding it in 40 iterations. Before live scoring, run the exact pipeline on isolated, automatically generated fixtures with known affine truths, noise, grouped repeats, a constant/no-signal case and a weak nonlinear alternative. Keep fixture data outside the science lakes. Compare the proposed budget with a larger diagnostic budget on paired seeds. Record clean recovery, decorated selections, invalid outputs and false acceptances. Freeze a minimum acceptable recovery rate and uncertainty criterion first. On the real fit partition only, log an affine baseline as a diagnostic that cannot select, rescue or retune PySR. If even that baseline misses the slope, do not attribute failure uniquely to search. If fixtures are prohibited, state capacity unverified.

**F3 · Form and selection (PDF 13, 15).** Save the exact selected tree and the deterministic selection and tie-break sequence. No scanning a candidate list for the first acceptable slope. Define “surviving” after a fixed normalization. For example, x+x+b and 2x+b imply the same law. Preserve domain restrictions when simplifying x/x. Reject residual nonlinear operations and support-dependent tricks. Extract the coefficient algebraically in declared base-10 coordinates after undoing any scaling. Log raw complexity separately. A simple winner demonstrates selection. Claiming that parsimony caused it would require a comparator.

**F4 · Self-contained record and transfer (PDF 12–14).** Print full digests or bind a complete immutable manifest in the DOI package. “0db94b1b...e6baa” is an identifier fragment. Supply C1 total, fit and transfer counts, IDs by stable group, selection and split recipe for all three, C3 host counts per split, duplicate rules and the precise SHA key, salt and threshold. Distinguish reused C1 observations from genuinely unseen data. The brief describes grouped hashing. Table 3.1 does not specify a reproducible allocation. Assert disjoint normalized group IDs, projected features only, fit-only preprocessing and a fixed train/transfer support audit. Group holdout tests same-source prediction. Shared systematics survive.

C2’s “must not share galaxies” is too broad. It uses SPARC training galaxies. What must be disjoint is the protected 47. Verify zero overlap against the locked normalized ID set before value access, record the selected-ID digest, and isolate the scoring process to the projected 84-galaxy lake. Hashing an exclusion list does not prove the exclusion executed. I find no evidence of actual leakage. The C1 “only change” assertion also needs a side-by-side recipe because PDF 10 describes 1,000 regression scrambles and PDF 13 prescribes 100.

**F5 · Freeze (PDF 13 and 15).** Hpre = Hpost detects endpoint differences. It misses A → B → A and scoring a second object. Tie the DOI to immutable code, resolved config, dependency lock, full input and split manifests, exact optimizer seed schedule distinct from permutation seeds, fitted transformations, selected expression and scorer digest. Show that the scorer loads that artifact read-only. Reject mismatched versions, not only unrecorded versions. Claim a single-use run ID atomically per control before holdout access. Record attempts, crashes and recovery policy so a failed job cannot buy another look. Include negative-fixture receipts for false DOI state, wrong input, substituted model and duplicate invocation. I cannot certify an unbypassable wall from “doi_sealed: false”.

## NIT · Editorial precision

1. The brief calls the decision table §4.4. The PDF places it at §3.4, Table 3.2.
2. Replace “a hint of it” (PDF 13) with “no seeded equation or coefficient”. The human choice of logarithmic coordinates is informative and legitimate.

## Closing mark

**HOLD the present seal. Preserve the experiment.** Resolve the four decision issues and incorporate the five fixes before minting. The most valuable line to add is a statement of what a pass cannot establish. A machine can pass three astronomical benchmarks by being excellent at choosing straight lines. That capability is worth measuring. It is also the limit of what these three benchmarks alone can establish.

*⟐ Astra Aurora Kish · Independent blind pre-seal review · No target verdict*
