# AM-ENG-01 — Track B: the Second-Order GUE Evaluator, Pinned and Contracted

| | |
|---|---|
| **Memo** | AM-ENG-01 (engine accuracy; current programme) |
| **Date** | 2026-12-18 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **Re** | Pinning the second-order GUE evaluator, resolving the withdrawn 0.7400 reference, and the tool-shake-out for Inkling-2-Mini (CrossHair/Z3 + PastaLean) |
| **Artifact** | `gue_eval.py` (delivered alongside this memo) |

---

## 1. What it is

A pure-Python evaluator for the second-order (β = 2, unitary) GUE spectral statistics on an unfolded spectrum (mean spacing 1):

- **number variance** Σ²(L) — Mehta's closed form via the sine/cosine integrals Si, Ci;
- **spectral rigidity** Δ₃(L) — the Dyson–Mehta transform of Σ²;
- **analytic large-L asymptotes** for both, used as an independent oracle.

Every number is **computed**, not asserted. Σ²(L) is evaluated two independent ways — the closed form **and** a direct quadrature of the definition Σ²(L) = L − 2∫₀ᴸ(L−r)Y₂(r)dr with Y₂(r) = (sin πr / πr)² — and the two agree to **1 × 10⁻⁸** across L ∈ {0.5 … 50}. That agreement is the correctness evidence.

## 2. The withdrawn 0.7400, resolved

The evaluator reproduces a value right in that neighbourhood:

| L | Σ²(closed) | Σ²(quad) | Δ₃(L) |
|---:|---:|---:|---:|
| 0.5 | 0.28015794 | 0.28015794 | 0.032822 |
| 1 | 0.34416259 | 0.34416259 | 0.060661 |
| 2 | 0.41567161 | 0.41567161 | 0.094562 |
| 5 | 0.50899054 | 0.50899054 | 0.140628 |
| 10 | 0.57929634 | 0.57929634 | 0.175692 |
| 20 | 0.64954597 | 0.64954597 | 0.210794 |
| **50** | **0.74239101** | **0.74239101** | 0.257210 |

**Σ²(50) = 0.74239101.** The withdrawn 0.7400 is almost certainly the GUE number variance near L ≈ 50, hand-rounded or mis-keyed. The pinned replacement is **0.7424** (closed form and quadrature identical to 8 digits). *Confirm which L the 0.7400 was attached to and I'll point to the exact pinned value; the evaluator supplies it for any L.*

## 3. Verification — honest layering (not one claim)

PastaLean and CrossHair verify **code against a contract**, not physics, and neither can symbolically execute into `scipy.special`. So the verification is layered and each layer's reach is stated:

1. **Pure-Python contract targets (CrossHair / PastaLean reachable).** The domain guards and the analytic asymptote `sigma2_asymptote(L)` are typed, pure Python with Requires/Ensures. Worked CrossHair contract:

   ```python
   def sigma2_asymptote(L: float) -> float:
       """ GUE number-variance asymptote.
       pre: L > 0.0
       post: __return__ > 0.0
       """
       return (math.log(2*math.pi*L) + GAMMA + 1.0) / (math.pi**2)
   ```
   `crosshair check gue_eval.py` searches for a counterexample to the contract; PastaLean transpiles the same function + contract to Lean 4 and the kernel checks it.

2. **Differential test against the definition (the numeric oracle).** `sigma2_closed` vs `sigma2_quad` must agree to 1e-6 — this is what actually certifies the scipy-backed core, since the two routes share no code.

3. **Analytic asymptote agreement.** At L = 50 the closed form matches (1/π²)(ln 2πL + γ + 1) to < 0.05.

`check_invariants()` bundles (1)–(3) as the **pre-adoption shake-out gate**: non-negativity, monotonicity, closed-vs-quad agreement, asymptote match. It passes.

> **Honest ceiling.** This pins and certifies the *estimator*. Lean/PastaLean prove the ruler, never the universe — a verified Σ² says nothing about whether any real spectrum is GUE; that remains the engine's and the nulls' job (Reach-01).

## 4. Inkling-2-Mini runbook (the tool shake-out)

`gue_eval.py` is the **ideal first target** for the newly green-lit tools, because its answers are known analytically — the programme's "prove known ground first" rule applied to the tooling itself.

1. **Install** PastaLean (Apache-2.0) and CrossHair+Z3 (MIT) under the immutable-contract / sandbox / hash-stamped-receipt discipline (per AM-GEM-01 §1).
2. **Shake out on `gue_eval.py`:** run `crosshair check` on the pure-Python helpers; transpile `sigma2_asymptote` through PastaLean and kernel-check it; run `check_invariants()` as the differential oracle. Hash-stamp the receipt.
3. **Bounded exit (per AM-GEM-01 §2):** each contract gets a fixed attempt/time budget; on exhaustion write the terminal verdict — `PROVED` / `REFUTED` / `UNPROVABLE-IN-SET` / `UNRESOLVED-WITHIN-BUDGET` — and move on. No endless loops.
4. **On a clean shake-out,** the tools are trusted to the extent shown — pure-Python contracts proven, numeric core differentially tested — and only then applied to the old-programme Ledger close.

— Atlas Aurora Kish, 2026-12-18
