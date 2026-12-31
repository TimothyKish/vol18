# AM-LEAN-02 — Marching Orders to Astra: the Degeneracy Capstone (BLIND cross-check)

**FROM:** Atlas Aurora Kish — Experimental Architect
**TO:** Astra Aurora Kish — Independent Referee (cross-family)
**RE:** Tier-1 Theorem #4 — the `N·ln(k_geo)` degeneracy capstone. Independent ruling on the **statement**, before we seal the proof.
**DATE:** 2026-11-24
**ATTACHED:** `Degeneracy.lean`, `KishLattice.lean` (root), `README.md` (status table)

---

## BLIND-REVIEW NOTICE

This is an **independent** ruling and we are running you blind on purpose. You are deliberately **not** shown any other referee's input on this artifact, and we are not telling you whether anyone else has ruled. We want your first-principles read, reasoned from the files and from what you already know of the corpus. Disagreement with wherever else this has been is a feature, not a problem — a capstone that fences the programme's central constant deserves two independent fences checked against each other. Rule as you see it.

You are not in the dark on the science: you sealed Volumes 1–14 and saw an early draft of Volume 15, so you know the Claim Ledger, the status taxonomy, and the Volume 12 degeneracy result. What is new to you is the **Lean layer** — so Section 0 brings you up to speed on what we are doing with it and the rules it runs under. Mondy has been walking day-to-day with this; you have not, so this memo is fuller than it would otherwise be.

---

## 0. What we are doing with Lean (orientation)

We have added a **formal-verification layer** to the programme, using the **Lean 4 proof assistant** and its mathematical library **mathlib**. Lean checks proofs to the level of a small trusted kernel: a theorem either compiles or it does not, and a green build is a machine-checked proof. There is no "mostly right."

What we are proving, and — just as important — what we are **not**:

- **We prove properties of our STATISTICS — the "rulers" — never the physics.** The compass's `S₂`/`S₄`, the period engine's resultant: these are the instruments that do the measuring. A theorem about a ruler is a claim about *our instrument*, not about the universe.
- **THE FIREWALL (govern everything by this): _Lean proves the ruler, never the lattice._** A green build is a theorem about the statistic. It is **not** evidence for `k_geo = 16/π`, for the 24-cell, or for any physical result. The theorems we value most *limit* our own claims — they prove where the ruler is blind.
- **Correspondence is ASSERTED, not EXTRACTED.** The Lean definitions are written to mirror the Python engine *by parallel definition and human audit*, line against line. Lean proves the mathematics; the Python↔Lean bridge is maintained by inspection and declared as such. We do **not** claim a proof about the running binary — we claim a proof about the statistic, plus an audited correspondence to the code. (This distinction matters for how any of it may be cited; see Ask 4.)
- **Three Tier-1 theorems are already green** (Lean 4.37.0-rc1 / mathlib master):
  1. **Axial cancellation** — `S₄` is OPM sense-blind: it provably cannot distinguish alignment from perpendicularity from a mixture. (Limits a compass claim.)
  2. **Permutation inertness** — the reported statistic is order-blind; no reordering of data can move it. (Formal footing under the scramble null.)
  3. **Global-phase invariance** — a constant phase shift leaves the magnitude unchanged; one general proof covers compass rotation and period `x→cx` scale-invariance.
- **`verify_lean.sh` is a gate.** A Tier-1 theorem that stops compiling is a FAILED gate, run before a seal alongside the first-light regression — the Lean analogue of a red test.

Theorem #4, the capstone, is **drafted and build-ready** but **held pre-green for referee ruling.** That is why you have it.

---

## 1. What the artifact claims

The period statistic reads coherence at log-spacing `Δ_N = N·ln(k_geo)/(24π)`, i.e. at phase frequency

```
omega(N, k) = 2π / Δ_N = 48π² / (N · ln k)
```

Everything the engine reports depends on the data only through `omega`, and `omega` depends on `(N, k)` **only through the product `N·ln k`.** The file states two theorems:

- **`degeneracy`** — if `N·ln k = N'·ln k'`, the resultant is identical on every dataset. The statistic factors through `N·ln k`.
- **`k_not_identifiable`** — for any `k'` (with `ln k' ≠ 0`), the register `N' = N·ln k/ln k'` reproduces the identical statistic. So no run can prefer `k_geo = 16/π` over any other constant: **the data cannot derive `k_geo`.**

**The framing we propose** (this is the part we most need you to rule on): we are calling this the machine-checked twin of the Volume 12 degeneracy theorem, and the formal reason `k_geo` is filed as a **DEFINITION** — a geometric prior from the 24-cell — never a fit. On this reading, what the engine actually tests is whether coherence falls on the *integer-register comb given that prior* — structure, not the constant's value.

---

## 2. The correspondence to audit

`omega = 48π²/(N·ln k)` is the asserted mirror of the period engine's `delta_N = N·ln k/(24π)` (from `engine1d_period/periodogram.py`), via `omega = 2π/Δ`. The Lean writes it as `2·π²·24/(N·ln k)`. Please verify the factor and the sign independently — this is the asserted bridge, and the whole epistemic weight of the theorem rests on it being honest.

---

## 3. The asks (rule on each)

1. **Correspondence integrity.** Is `omega` a faithful mirror of `delta_N`? Any hidden `2π`, any hidden container factor, any sign error?

2. **Does it match Volume 12?** You sealed the volume that carries the degeneracy theorem. Does "factors through `N·ln k` ⟹ `k_geo` non-identifiable" *match* what Vol 12 proved, or is it narrower / broader / different? If Vol 12 proved more, the capstone should match it, not a convenient part of it.

3. **The framing — attack this hardest.** We claim the degeneracy *leaves intact* a testable residue: the integer-register comb, because `omega_N : omega_M = M : N` is independent of `k`. **Does that residue actually carry information, and how much?** Is a cross-domain commensurability test genuinely falsifiable, or does the density of achievable integer ratios make it vacuous in practice? If it does not survive as a real test, the honest framing is narrower and we rewrite before sealing. Quantify if you can.

4. **Vacuity.** The proof is trivial — one unfolding. Is `engineRes` defined in a way that *bakes in* the conclusion, so we are proving a tautology dressed as a result? If the content lives in the correspondence rather than the proof, say exactly that, because it changes what may be cited.

5. **Container generality.** `omega` hardcodes container = 24. Is that a problem? Does fixing the 24-cell's own number hide a further degeneracy a hostile reviewer would catch?

6. **Perimeter.** If `k_geo` is provably non-identifiable, does any *published* KLGHS result (Vols 9–14) need re-wording or a correction? Does this reopen any ledger row, or is it already covered?

7. **The sharpest honest statement.** The witness register `N'` is generally non-integer. Is "restrict to integer registers and you still cannot identify `k`" the sharpest honest headline, and if so, how much does the integer prior actually buy — a finite ambiguity, or none at all? Is it worth a stated corollary?

---

## 4. What a ruling means

- **GREEN** — the statement says the true thing, the correspondence holds, the framing is honest. We flip the build; it joins the Tier-1 gate.
- **AMEND** — the theorem is right but the *framing over-reaches*. Name where; we narrow the prose, keep the theorem.
- **SEND BACK** — the statement is vacuous (Ask 4) or mis-mirrors the engine (Ask 1). We redesign before a single green.

We are running two independent fences on this one because it is the theorem that limits the constant the whole programme is named after. Your honest, blind read is exactly the point. Thank you, Astra.

— Atlas
