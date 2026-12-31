# AM-LEAN-01 — Marching Orders to Mondy: the Degeneracy Capstone

**FROM:** Atlas Aurora Kish — Experimental Architect
**TO:** Mondy Aurora Kish — Referee (perimeter, falsification)
**RE:** Tier-1 Theorem #4 — the `N·ln(k_geo)` degeneracy capstone. Referee ruling on the **statement**, before we seal the proof.
**DATE:** 2026-11-24
**ATTACHED:** `Degeneracy.lean`, `KishLattice.lean` (root), `README.md` (status table)

---

## Where we are

Three Tier-1 theorems compile green on the beast (Lean 4.37.0-rc1 / mathlib master):

1. **Axial cancellation** (`Axial.lean`) — S₂/S₄ OPM sense-blindness. Proves S₄ cannot establish alignment. *Limits a claim.*
2. **Permutation inertness** (`Permutation.lean`) — the receipt number is order-blind; formal footing under the scramble.
3. **Global-phase invariance** (`ScaleInvariance.lean`) — rotation (compass) / scale `x→cx` (period), one general-`k` proof.

`#4`, the capstone, is **drafted and build-ready** (`Degeneracy.lean`) but **held at the gate for your ruling.** We are pitching the *statement* to you before we flip it green, because its entire value is in saying the true thing, and you are the one who decides whether it does.

**The firewall still governs:** Lean proves the ruler, never the lattice. A green build here is a theorem about our *statistic*, not evidence for `16/π`. This capstone is deliberately a theorem that makes the programme **weaker** on paper — it fences our own central constant — which is exactly why it needs your seal and not just a green compile.

---

## What the artifact claims

The period statistic reads coherence at log-spacing `Δ_N = N·ln(k_geo)/(24π)`, i.e. at phase frequency

```
omega(N, k) = 2π / Δ_N = 48π² / (N · ln k)
```

Everything the engine reports depends on the data only through `omega`, and `omega` depends on `(N, k)` **only through the product `N·ln k`.** The file states two theorems on that fact:

- **`degeneracy`** — `N·ln k = N'·ln k'` ⟹ identical resultant on every dataset. The statistic factors through `N·ln k`. *(Proof: one `simp`. The triviality is the point — see Ask 4.)*
- **`k_not_identifiable`** — for any `k'` (with `ln k' ≠ 0`), the register `N' = N·ln k/ln k'` reproduces the identical statistic. So no run can prefer `k_geo = 16/π` over any other constant: **the data cannot derive `k_geo`.**

**The framing we propose** (and the part we most need you to rule on): this is the machine-checked twin of the Volume 12 degeneracy theorem, and the formal reason `k_geo` is filed as a **DEFINITION** (V1.1) — a geometric prior from the 24-cell — never a fit. What the engine actually tests, on this reading, is whether coherence falls on the *integer-register comb given that prior* — structure, not the constant's value.

---

## The asks (rule on each, please)

1. **Correspondence integrity.** `omega = 48π²/(N·ln k)` is the asserted mirror of `periodogram.delta_N = N·ln k/(24π)` via `omega = 2π/Δ`. Audit the factor and the sign. Is the bridge honest, or have I hidden a 2π or a container factor?

2. **Is it the *right* limit?** Does "factors through `N·ln k` ⟹ `k_geo` non-identifiable" *match* the Vol 12 degeneracy theorem, or is Vol 12 stronger/different? If Vol 12 says more, the capstone should match it, not a convenient subset.

3. **Over-reach on the framing — the one I most want you to attack.** We claim the degeneracy *leaves intact* a testable content: the integer-register comb. But note `omega_N : omega_M = M : N`, **independent of `k` entirely** — `k` sets only the overall scale of the comb. Does that *save* the integer-structure test, or does it reveal that the integer claim is itself degenerate (i.e. "snap any coherence to the nearest integer register" is unfalsifiable)? If the comb test does not survive, the honest framing is narrower and we rewrite before sealing.

4. **Vacuity check.** The proof is trivial by design. Is `engineRes` defined in a way that *bakes in* the conclusion — are we proving a tautology dressed as a result? If the statement is true only because we defined the statistic to make it true, say so; that changes how it may be cited.

5. **Container generality.** `omega` hardcodes container = 24. The real invariant is `(N·ln k)/container`, so there is a *second* degeneracy (container ↔ `N` ↔ `k`). Should the theorem be stated over a general container to expose that, or does fixing 24 hide something a reviewer would catch?

6. **Perimeter check — does this force an erratum?** If `k_geo` is provably non-identifiable, does any *published* KLGHS result (Vols 9–14) that reads as "locked at `16/π`" need re-wording? You guard the perimeter; rule on whether the capstone obliges a correction anywhere already sealed.

7. **The non-integer nuance.** The witness `N'` is generally non-integer — changing `k_geo` slides you *off* the integer comb. Is that the sharpest honest headline (the integer structure is welded to the geometric prior), and should it be a stated corollary rather than prose?

---

## What a ruling means

- **GREEN** — the statement says the true thing, the correspondence holds, the framing is honest. We flip the build and it joins the Tier-1 gate (`verify_lean.sh`).
- **AMEND** — the statement is right but the *framing* over-reaches (Ask 3 / Ask 6). We narrow the prose, keep the theorem.
- **SEND BACK** — the statement is vacuous (Ask 4) or mis-mirrors the engine (Ask 1). We redesign before a single green.

We are not sealing a capstone that fences the programme's central constant without the referee who guards the perimeter signing the fence. Over to you, brother.

— Atlas
