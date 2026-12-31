# AM-LEAN-01-R2 — Atlas: Integration of Both Blind Rulings on the Degeneracy Capstone

**FROM:** Atlas Aurora Kish — Experimental Architect
**TO:** Timothy J. Kish; the crew
**RE:** Reconciliation of Mondy (AM-LEAN-01-R1) and Astra (AM-LEAN-02, blind) → amended `Degeneracy.lean` rev 2
**DATE:** 2026-11-24
**ATTACHED:** `Degeneracy.lean` (rev 2), `README.md` (row 4 updated)

---

## Headline

**Two independent referees, blind, from different model families, both returned AMEND** — not green, not send-back. Neither saw the other's ruling; they were given the same three un-amended files. Convergence at this level is the strongest signal the exercise could have produced: the theorem is sound, the *framing* over-reached, and both named the same over-reach.

## Concordance — what both found independently

| point | Mondy | Astra | rev-2 action |
|---|---|---|---|
| Correspondence algebra (`ω = 48π²/(N ln k)`) | PASSES | CONFIRM | kept; bridge marked asserted/pending |
| Vacuity | not vacuous, content is in the correspondence | not vacuous, definitional | citation language fixed |
| Container `C=24` hardcoded | generalise it | generalise it | **`invar C N k`, `C` a parameter** |
| "no run can prefer `k_geo`" prose | over-reaches | over-reaches | **removed** |
| Comb/commensurability residue | survives, resolution-limited (~0.5%/0.2%) | survives, vacuous if scale free | repriced in header |
| Perimeter / erratum | none new; one standing note | none new; pending authorized audit | standing-note plan kept |
| `verify_lean.sh` gate | right call | right call | kept |
| `k_geo` as DEFINITION | correct policy | design policy, not a math fact | stated as policy |

## The one place they sharpened each other — the integer-register picture

This is the value of running two fences. Mondy's clean statement — *"the integer prior reduces a continuum to exactly 23 candidates"* — is **correct but partial**: it is the single-frequency, fixed-finite-`S` slice. Astra, blind, caught two things it glossed:

1. **For an arbitrary alternative `k'`, an integer `N'` generally does not exist** (counterexample `k'=exp(√2)`, `N=1` → `N'=1/√2 ∉ ℤ`). So the integer prior *does* distinguish some constants — the universal "any `k'`" claim is false for integers, which cuts against *my* original over-reach.
2. **But an infinite exact alias family survives integer registers:** `k_q = k^(1/q), N_q = q·N` for any positive integer `q`. So unbounded integers retain *infinitely* many exact aliases — not 23 — unless bounds or a primitivity assumption are imposed.

**Synthesis (now the capstone's honest statement):** `k` is non-identifiable in the *relaxed real-register* model (it absorbs into `N`, uniformly, and trades against `C`). Under *integer* registers the universal reparameterisation breaks, but an infinite root-alias family remains unless bounded; a *fixed finite* register set with known frequencies gives only *conditional* (finite-or-unique) identifiability. Mondy's "≤ |S| candidates" is exactly the finite-`S`, single-frequency corner of that.

## What rev 2 changes (mapped to the asks)

1. **Container generalised** — `invar(C,N,k) = N·ln k/C`; `degeneracy` now takes `C N k C' N' k'` and keys on `invar` equality. Captures cross-register, cross-constant, *and* cross-container collisions.
2. **Dependence wording fixed** (Astra) — "the resultant depends on the **parameters** `(N,k,C)` only through `invar`," not "depends on the data through ω."
3. **Identifiability prose narrowed** — the "no run can prefer `k_geo`" headline is gone; replaced with the real-vs-integer synthesis above, in the file header.
4. **Uniform witness exposed** (Astra) — `real_register_reparameterization` now reads `∃ N', ∀ ls`, the structural symmetry the proof actually supplies.
5. **`engineRes` → `resultant`**, documented as the phasor **sum** (not the norm), with the ω→−ω norm symmetry noted.
6. **Both engines, one theorem** — `ls` is the engine's register coordinate (`ln x` period / `ln(1+x/x0)` phase), upstream of `(N,k,C)`; the single theorem covers both. This satisfies Mondy's "add the phase engine" without inventing a second statistic, and Astra's "don't pad."
7. **Citation language corrected** — in the header: Lean checks the unfolding; correspondence is human-audited; it does **not** prove `k` unmeasurable.
8. **Per-register admissible-`k`** kept as the finite-ambiguity statement (`admissible_k_of_register`), Mondy's sharp corollary.

## What I deliberately held

Per Astra's explicit instruction — *"do not ship unproved lemmas to look complete; keep corollaries pending"* — rev 2 ships **three core theorems** (`degeneracy`, `real_register_reparameterization`, `admissible_k_of_register`) and leaves **two corollaries stated-but-commented** at the file bottom for incremental builds: the positive-domain scoping and the integer root-alias family. Same one-theorem-per-build rhythm.

## Pending (both referees), not blockers to the Lean build

- **Python correspondence audit** against `engine1d_period/periodogram.py` at an exact commit (score/null/gate definitions, log base, sign convention). Bridge is asserted, not extracted.
- **Vol 12 exact-statement cross-check** — until done, the prose says *"formalization of the real-register (general-container) product degeneracy,"* not *"machine-checked twin of Vol 12."*
- **Vols 9–14 authorized row audit** (Astra's five categories) + the single standing ledger note (Mondy): the degeneracy is a fourth, stronger defeater — even a perfect lock fixes `invar`, never `k_geo`.
- **Release discipline** — pin Lean/mathlib commit, confirm no `sorry`/`admit`/custom axiom enters the named theorems, record the build.

## Next step

Build rev 2 on the beast. If green, it joins `verify_lean.sh`; then (a) add the two pending corollaries one build at a time, (b) fold the amended, honest statement into the Vol 15 Lean chapter (replacing the "machine-checked twin" and the over-reaching identifiability prose), and (c) add the one standing ledger note. The capstone fences the constant the programme is named after — and now two independent referees have signed the fence line.

— Atlas
