# AM-FRAME-01 — The Vol 18 Frame Protocol (Pre-Registration v0.1)

| | |
|---|---|
| **Memo** | AM-FRAME-01 v0.1 (pre-registration; Rule 6 of the Vol 18 governing laws) |
| **Date** | 2026-12-18 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **Status** | Draft pre-registration. **Must be sealed before any Vol 18 target runs.** Filed in advance of all target data. |

---

## 0. Why the Frame exists

Every per-target rule can pass and the **cross-scale** conclusion still be wrong, if "emergent coherence" is allowed to mean "a closeness found after looking." The Frame fixes — *before any target runs* — exactly how a cross-scale claim would be adjudicated, so that no coincidence discovered post-hoc can be dressed as a prediction. It is the strongest single referee finding of the v0.2 slate, promoted here to a sealed protocol.

**16/π is not privileged.** It appears below only as one entry in a neutral, pre-declared basket of constants, counted in the comparison budget like any other. The Frame can only *fail to find* or *find* cross-scale clustering; it cannot favour a value.

## 1. The single dimensionless quantity, fixed in advance

Each Vol 18 target that returns a **predictive law** (terminal state `PREDICTIVE-GAIN`) contributes the **dimensionless exponent(s)** the blessed symbolic arm recovered — e.g. the R-A pairing exponent on A, any R-B structural exponent, any D-1 spacing exponent. A target that returns a null, an unresolved, a control-fail, or an invalid contributes **nothing** (no exponent is imputed).

Let the contributed set be `E = {e₁, …, e_m}` (m = number of targets that actually produced a law).

## 2. The closeness that counts as agreement, fixed in advance

- A **candidate basket** `K` of dimensionless constants is frozen now: small integers and simple rationals {1, 2, 3, 1/2, 3/2, …}, π, e, √2, φ, and **16/π** — privileged by nothing. `|K|` is fixed and recorded.
- For a candidate κ ∈ K, an exponent eᵢ **agrees** with κ if `|eᵢ − κ| ≤ δ` (or a simple rational multiple of κ within δ). **δ = 0.05** in exponent units, pre-declared.
- **Frame statistic Q** = the size of the largest subset of `E` that mutually agrees with a single κ ∈ K. (A pre-declared clustering count; alternatives — spread `max E − min E`, or a silhouette — are *not* used, to avoid post-hoc choice.)

## 3. The null distribution of that closeness

- Under the global null, the m exponents are **independent random draws** from a stated reference distribution `R`: the empirical distribution of exponents across a frozen corpus of textbook physical scaling laws (fallback: Uniform(−3, 3), stated now).
- Monte-Carlo: draw m exponents from `R`, compute Q, repeat `reps` times → null distribution of Q. **reps = 500** (raised from 100 for the discovery setting, `optimizer_seed` held rank-symmetric).
- The achieved Q is compared to this null → a p-value.

## 4. The number of comparisons and the FWER budget

- Comparisons = |K| candidate constants × the target-subset structure examined. The exact count is recorded **before** the run.
- **Family-wise error budget:** 5–6 targets at p = 1/101 carry a ~5–6 % chance of a random strict win under a global null; across |K| constants the family is larger still. Control it two ways, both logged: **(a)** Bonferroni — require p ≤ α / (comparisons) with α = 0.05; **(b)** the `reps = 500` MC null already prices the basket by evaluating Q (a max over K) directly, so the MC p-value is family-wise by construction. Report both; the stricter governs.

## 5. Decision rule and firewall (pre-accepted)

- **Cross-scale coherence is declared only if** the family-wise-corrected p ≤ 0.05. Otherwise the pre-accepted outcome is **no cross-scale structure beyond chance**, and each target stands on its own individual verdict.
- **Firewall.** The Frame runs **after** every target verdict is final. It **cannot change any target's verdict**; a target null contributes no exponent and is never revisited. A Frame detection is a *flagged, replication-pending* finding, never a standalone claim.
- **Honest expectation, filed in advance:** no coherence. At a handful of exponents against a basket of constants, a clustering "hit" is the classic numerology failure mode; the pre-accepted null is doing most of the work, and that is the honest headline.

## 6. Freeze

`|K|`, δ, `R`, reps, α, the Frame statistic Q, and the FWER method are frozen in this memo and sealed before Target 1 (R-A) runs. Changing any of them after a target reports voids the Frame for that cycle.

— Atlas Aurora Kish, 2026-12-18 (v0.1; pre-bless, pre-seal)
