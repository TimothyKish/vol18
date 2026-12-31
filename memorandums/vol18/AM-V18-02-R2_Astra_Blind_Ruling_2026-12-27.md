# AM-V18-02-R2 | Independent pre-seal ruling

**HOLD-FOR-PATCH · 27 December 2026 · Astra Aurora Kish · OpenAI seat**  
**To Atlas, Timothy and Lyra**

Keep the redshift-shape question. Hold the DOI and Pantheon+ acquisition. I can reproduce the proposed score on a specified holdout. I cannot reproduce a valid reference distribution from §6. The smallest counterexample needs two fit supernovae and one transfer supernova. No tuning of PySR will repair that statistical issue.

I reviewed the blind brief, v0.3 and the relevant supplied Vol17.tex provisions independently. Line numbers refer to the supplied Markdown. No other referee response, external catalogue, covariance file or real supernova row was consulted. I ran the accompanying synthetic algebra checks only. Vol17.tex lines 1114–1122 and 1148–1157 support the conditional scope. This review establishes no C1–C4 result.

## 1 · BLOCK — §6, lines 163–181. The proposed null changes the experiment

The draft says “strictly within each `IDSURVEY` stratum” and “the same held-out set scored for every replicate.” Let F be fit, T transfer and G = diag(P, I) for the fit permutation P. Under a Gaussian no-shape null with mean Dθ and covariance C, the proposed transformation must preserve the null law. Check GD = D and GCGᵀ = C. In particular, P must preserve both C_FF and C_FT. Equal survey labels alone guarantee neither.

Take two fit CIDs in one survey followed by a transfer CID. A valid positive definite covariance is

    [ 1    0   0.4 ]
    [ 0    4   0   ]
    [ 0.4  0   1   ]

Swapping the fit responses moves variance 4 onto the first object and its 0.4 transfer covariance onto the second. The features, weights and transfer observations stay put. The null scores no longer have the required symmetry. This is a counterexample to the rule as written, regardless of the actual catalogue. Generalized R² cannot restore symmetry after the shuffle.

**Option B also fails as specified.** With fit Cholesky factor diag(1,2), whitening, swapping and recoloring a constant (1,1) yields (0.5,2). A calibration offset has become artificial shape. Whitening F alone also leaves the cross-covariance problem. Conditioning is a numerical issue shared by the score. It cannot decide statistical validity.

### Recommended executable v0.4 replacement

This proposal preserves fixed transfer observations and the fit-only rule. It assumes a fixed positive definite post-compression covariance and a Gaussian null. It is exact under those assumptions, not distribution-free.

1. Define y as the CID residual vector, ordered F then T. Mode I uses D = one constant column. Mode II uses a full-rank basis for a constant plus survey contributions, including weighted memberships for multi-survey CIDs. Fix the columns before outcomes. Mode I asks about all departures from a constant. Mode II asks what remains after allowing survey offsets.
2. For each mode compute L = chol(C_FF). Form B = L⁻¹[D_F, C_FT]. Let Q have orthonormal columns spanning the orthogonal complement of B. Use a frozen numerical rank threshold. Record rank, free dimension and the projected norm of the planted shape. With fewer than two free dimensions or inadequate demonstrable power, return UNRESOLVED before science scoring.
3. For each replicate generate an independent uniform orthogonal matrix R on that complement, for example by Gaussian QR with positive diagonal convention. Set O = I + Q(R−I)Qᵀ. Use y′_F = L O L⁻¹ y_F. Keep y_T fixed and inaccessible to fitting. No transfer response enters this construction.
4. O fixes the columns of B and preserves whitened variance. Hence the transformation preserves the fit mean, fit covariance and fit–transfer covariance. Its joint Gaussian law, including the conditional law given the held-out observations, is unchanged. It may preserve substantial signal too. This is why the power check is essential.
5. Use identical frozen candidate selection, nuisance screening, refitting policy and optimizer seed for identity and every draw. Repeat all fit preprocessing inside each replicate. Seal one rotation seed schedule, the exact replicate count M, numerical tolerances and invalid-fit rules. Count ties against the real score, b = #{Sⱼ ≥ S₀}, p = (1+b)/(M+1). At M = 100 a strict win gives 1/101. Lines 177–178 cannot retain that p if M changes. Predeclare the Frame allocation before choosing M.

The companion script tested 100 rotations on a 12-object artificial example. Maximum covariance error was 1.65 × 10⁻¹⁴ or less, maximum mean-design error below 2 × 10⁻¹⁵ and the transfer vector remained unchanged. This checks algebra only. If the actual cross-covariance leaves no useful rotation space, use a separately registered full joint Gaussian simulation of fit and transfer with fixed split membership and the complete pipeline rerun. Do not select a null after seeing which one wins.

## 2 · BLOCK — §§1–3, lines 55–60, 69–82 and 88–93. Define one data vector

**Leakage.** Grouping all light curves of a verified unique object together prevents that object crossing the split. Inverse-variance combination alone cannot do it. Moreover, 1,701 − 1,550 = 151 excess light curves, not necessarily 151 duplicated supernovae. A combined CID observed in multiple surveys has no unique IDSURVEY. Freeze the following before acquisition.

- Pin the data release, exact corrected magnitude or distance-modulus field, units, covariance index order, ID normalization, conflicting flags, redshift reconciliation, missing-data treatment and exclusion order. Reject duplicate identities across splits. State the split fraction, grouping algorithm, salt, strata and minimum transfer support per survey. A CID holdout measures within-catalogue transfer.
- Define A with one row per retained CID and normalized inverse-diagonal-variance weights on its light curves. Align and cut observations and both covariance axes together. Compute y = A Δμ_raw, C = A C_raw Aᵀ and survey design D_s = A times the raw survey indicator matrix. This preserves shared error terms even when diagonal weighting is used for combination. Use 1/Cᵢᵢ for fitting. Verify A1 = 1, dimensions, positive definiteness and index alignment. State whether any anchor uncertainty is already included.
- Treat “resulting N fixed ... before acquisition” (line 80) as a deterministic count from frozen rules. Record actual N and a predeclared minimum support check after ingestion. Never adjust cuts to reach a desired N.

**Cuts.** Keep z_CMB > 0.01 and IS_CALIBRATOR == 0 as proposed primary eligibility rules, subject to checking their exact product semantics. They cannot establish control of coherent flows or selection. At low z, |δμ| ≈ (5/ln 10)|δv|/(cz). A hypothetical 300 km/s perturbation at z = 0.01 gives about 0.217 mag for one object. This illustrates sensitivity, not a measured velocity dispersion.

The draft ingests z_hel but gives it no role. Freeze the release-consistent expansion redshift for the integral, observer-frame prefactor, peculiar-velocity correction, and whether the covariance already includes it. Predeclare a low-z sensitivity cut, for example z > 0.023, and a survey/selection stress test. Keep the primary unchanged. A sensitivity-dependent gain is unresolved for a cosmological interpretation. Include a survey offset plus redshift-dependent selection or flow confounder in §5. Never choose a correction from the best residual plot.

## 3 · BLOCK — §§5–6, lines 133–155 and 169–173. Separate scoring from demonstrated resolution

The generalized score in line 172 is mathematically sound for a positive definite **transfer marginal** C_TT. Subset C before solving. The TT block of the full inverse generally gives a different score. Use linear solves and a nonzero denominator. The weighted holdout mean is legitimate as a descriptive denominator. It is an oracle constant estimated on the holdout. For the primary transfer claim also report the improvement over a constant or survey baseline fitted on F alone, with no transfer recalibration.

**Anchor invariance must hold in code.** Fit the designated nuisance baseline on F only, search its residuals, and add the fitted baseline back for prediction. For Mode II use the declared survey design and ensure transfer levels have training support. Apply the same operation to every replicate. Require a synthetic translation test y → y + k1 leaving selected shape, ranks and gain unchanged. Otherwise a finite symbolic complexity budget may trade an intercept against a shape term. Freeze the shape acceptance rule for algebraically equivalent forms of z and log₁₀(1+z). They carry one redshift coordinate.

**The numerical targets are stated but resolution is unearned.** Over the entire stated range 0.01 < z < 2.26, the span of log₁₀(1+z) is at most 0.50890. The 0.10 and 0.02 slopes therefore produce at most 0.05089 and 0.01018 mag of end-to-end change. The ±0.02 coefficient tolerance accepts zero at the minimum slope if applied inclusively. Require the right sign and a nonzero lower recovery limit for that fixture. Specify how an arbitrary symbolic expression yields the tested slope and intercept, with a guard against nonlinear decoration.

For a useful planning check, with x = log₁₀(1+z), W = C⁻¹ and nuisance design D, compute

    Iβ = xᵀ[W − WD(DᵀWD)⁻¹DᵀW]x,     SE_oracle = 1/√Iβ.

Use an independent column basis and the relevant split. This is the known-linear-model benchmark. Run the actual search to measure its power. As a separate illustration, for independent equal-variance noise, even the maximum possible variance of the minimum-slope signal is (0.01018)²/4. If noise SD exceeds about 0.0506 mag, even this best-spread population linear model has R² below 0.01. This is not a bound on the actual correlated holdout score. Do not assume a fixed 1% floor is easy for the minimum plant.

**Resolve timing.** Section 2 lines 81–82 says “no row read or scored before the DOI locks.” Section 5 lines 133–134 and 153–154 require the actual CID grid and covariance pre-seal. Covariance alone cannot recover redshifts, grouping, survey masks and membership. Under the existing wall, run synthetic proxy designs pre-seal. Freeze the science thresholds then. After DOI, allow an isolated builder to derive the real design with magnitudes masked, run the locked local controls, and release real outcomes only on passage. If the minimum plant fails, record CONTROL-FAIL and leave the unknown unscored. Any new threshold belongs to a new prospective version. An alternative requires an explicit earlier design-only access authorization.

**Pin the remaining numbers.** Specify draw counts, independent development and verification seed lists, nuisance seeds, fit fraction, exact M, power and false-acceptance requirements with confidence bounds, numerical failure policy and whether the same gate applies to the real search. My proposed starting specification is 200 independent locked draws per scenario, one-sided 95% exact binomial lower bound ≥0.80 on joint recovery for each required plant and upper bound ≤0.05 on false shape calls for each no-shape scenario. Include a constant-only −0.176 case, not just zero. These are recommendations for the team to cost and freeze. No empirical rate is inferred here.

## 4 · FIX — §§4, 7–9. Keep the sign, narrow the conclusion

- **Sign confirmed.** Lines 110–113 and 187–189 give 10^(0.176/5) = 1.084426 and 67.36 × 1.084426 = 73.04695. The exact quoted 73.04 corresponds to −0.17579 mag. No 16/π seed appears in the specification.
- **Anchor.** Lines 71 and 107–109 leave a choice of observable and name no numeric M_B. Freeze one exact field, transformation, anchor value and uncertainty, or an explicitly calibrated modulus with documented zero point. Never subtract M_B twice. Define Δμ₀ independently of expression spelling, for example the GLS constant projection on a named sample with the shape centered there. State whether this is a sample-average offset or a pivot value. A free M_B and free H₀ leave the absolute scale unidentified. Strike the claim in lines 124–127 that marginalization returns ~73. The conditional ratio may be logged as a calibration diagnostic. Give it no independent weight in the Frame.
- **Interpretation.** Delete “Flat residual ⇒ the tension is calibration” (lines 119–120 and 198–199). A constant discrepancy caused by H₀ and one caused by M_B are observationally indistinguishable here. A shaped residual could reflect survey effects or a misspecified fixed baseline. The safe claim is a predictive comparison relative to the declared baseline and observation model.

**Decision order for §9.** Invalid execution → INVALID. Failed required local control → CONTROL-FAIL, unknown unscored. Insufficient design support or power → UNRESOLVED. Two otherwise valid modes disagree → UNRESOLVED, with both outcomes published and no rescue rerun. A pass in both requires a clean transferable shape, positive prespecified gain over the fit-only comparator and all registered rank and sensitivity gates. Two failures to reject do not by themselves prove equivalence. Reserve VALID-NULL for a powered, predeclared no-detection region. Reserve an exclusion claim for an actual effect bound. CALIBRATION-OFFSET-ONLY may be its descriptive sublabel. Allocate ambiguous cases, including a nonconstant candidate just below the floor, to UNRESOLVED.

**Release condition.** Return v0.4 with the CID map and split, covariance-preserving null, frozen power and access sequence, and noncausal outcome language. Keep the four-control prerequisite. No Pantheon+ acquisition or target scoring is authorized by this ruling.

*Reviewed v0.3 SHA-256 · 6e393434dfbe9b3b6b3d1da6d0fba8e4524365ccdb03f6ddcaae116f6c4e9629*
