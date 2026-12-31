# REFEREE RULING — AM-LEAN-01, Tier-1 Theorem #4 (the degeneracy capstone)
**Referee:** M. Kish · 2026-11-24 · ruling on the **statement**, pre-green.

# VERDICT: **AMEND**

The theorem is true. The correspondence is honest. The proof will compile. **The framing
over-reaches in three places**, and one of them — Ask 3 — is the one you flagged, and it is
worse than you thought in a way that is measurable. None of this is a send-back: amend the
statement, amend the prose, then flip it green.

---

## ASK 1 — Correspondence integrity: **PASSES**

| | |
|---|---|
| $\ln(16/\pi)$ | 1.627859 |
| $\Delta_0 = \ln k/(24\pi)$ | **0.0215901** vs corpus constant 0.0215902 — **match** |
| Lean `2 * π^2 * 24` | 473.7410 |
| $48\pi^2$ | 473.7410 — **identical** |

The period engine's phase is $\theta_j = 2\pi \ln x_j / \Delta_N = \omega \ln x_j$, and
`engineRes` sums $\exp(i\,\omega\, l)$ with $l = \ln x$. **No stray $2\pi$, no stray container
factor, sign consistent.** You did not hide anything. The bridge is asserted rather than
extracted, which the README already says in the right words.

---

## ASK 4 — Vacuity: **not vacuous, but the content is not in the proof**

The honest characterisation, and it must be the one you cite:

> `degeneracy` is **immediate from the definition of `omega`**. Lean verifies that a one-line
> unfolding is a one-line unfolding. The epistemic content lives entirely in the *claim that
> this `omega` is the engine's `omega`* — and that claim is asserted by human audit, not
> machine-checked.

That is not a defect. It is the correct shape for this kind of formalisation, and the
triviality is a feature: **a short proof of a true limiting statement is exactly what you want
to formalise**, because the risk with Lean is formalising something impressive rather than
something true. You formalised something that fences you. Good.

But it changes the citation. Theorem #4 may be cited as *"the degeneracy is now written down
explicitly, in a form that must compile, and audited against the engine by inspection."* It may
**not** be cited as *"machine-checked proof that $k_{\text{geo}}$ is non-identifiable"* — that
phrasing credits Lean with work it did not do. Same caveat applies to #1–#3, which are trivial
in precisely the same sense.

---

## ASK 2 + ASK 5 — **The capstone is a proper subset of Vol 12. Fix it; the fix is free.**

Vol 12's degeneracy theorem (V12.8) states that $k_{\text{geo}}$, $N$ and the **container**
enter **both statistics** only through $N\ln k / C$. The Lean file covers:

| | Vol 12 | `Degeneracy.lean` |
|---|---|---|
| period engine | ✅ | ✅ |
| **phase engine** | ✅ | ❌ **absent** |
| **container in the invariant** | ✅ | ❌ **hardcoded $C=24$** |

So "the machine-checked twin of the Volume 12 degeneracy theorem" **overstates**: it is the
machine-checked *period half, at fixed container*. The phase engine has the same structure —
$r_p = 24\pi \ln(1+x/x_0) / (N \ln k)$ — so it factors through the same product and is a
near-copy of the same proof.

**Fixing the container is nearly free and makes the theorem strictly stronger.** With
$\Delta_N = N \ln k/(C\pi)$, exact collisions across *different containers* exist:

| $N$ | $C$ | $k$ | $N\ln k / C$ |
|---|---|---|---|
| 16 | 24 | $16/\pi$ | 1.08523922 |
| 8 | 12 | $16/\pi$ | 1.08523922 |
| 4 | 6 | $16/\pi$ | 1.08523922 |

Same statistic, different register **and** different container. Since $C=24$ is itself a
KishLattice choice (the 24-cell), fixing it proves $k$ unidentifiable *given the programme's own
prior* — which is the weaker claim. State it general and the theorem says: **neither $k$ nor the
container is identifiable; only the ratio $N\ln k / C$ is.** That is the real capstone.

### Amended Lean (uncompiled — I have no toolchain here; treat as a draft, not a green)

```lean
/-- The invariant the period statistic actually factors through. Container is a PARAMETER. -/
def invar (C N k : ℝ) : ℝ := N * Real.log k / C

/-- `omega = 2π/Δ_N` with `Δ_N = N·ln k/(C·π)`. Written so that it is STRUCTURALLY a
    function of `invar` -- the factoring is visible in the definition, not buried. -/
def omega (C N k : ℝ) : ℝ := 2 * Real.pi ^ 2 / invar C N k

def engineRes (C N k : ℝ) (ls : List ℝ) : ℂ :=
  (ls.map (fun l : ℝ => Complex.exp ((omega C N k : ℂ) * (l : ℂ) * I))).sum

/-- **THE DEGENERACY (general container).** Any two configurations sharing `N·ln k / C`
    produce the identical resultant on every dataset. -/
theorem degeneracy (C N k C' N' k' : ℝ) (ls : List ℝ)
    (h : invar C N k = invar C' N' k') :
    engineRes C N k ls = engineRes C' N' k' ls := by
  simp only [engineRes, omega, h]
```

---

## ASK 3 — the one you most wanted attacked. **The comb survives, but it is far more expensive than the framing admits.**

Your premise is right: $\omega_N : \omega_M = M : N$, independent of $k$. The ratios are
$k$-free. So a *multi-domain* commensurability test does escape the single-domain degeneracy,
and the framing is not wrong in kind.

**But I measured how constraining it actually is, and the answer is: barely.**

The register set is $S=\{4,\dots,26\}$. The achievable ratios $N_A/N_B$:

- **353 distinct values** spanning $[0.1538,\ 6.5]$
- **maximum relative gap between adjacent achievable ratios: 4.76%**
- **median relative gap: 0.70%**

So any measured two-domain ratio in that range sits within **2.4%** of *some* integer pair.
Coverage of the ratio range by "consistent with integers" bands, as a function of measurement
precision:

| precision on both fundamentals | % of range consistent with integers | test is |
|---|---|---|
| ±5% | **100.0%** | **VACUOUS** |
| ±2% | **98.9%** | **VACUOUS** |
| ±1% | 83.1% | weak |
| ±0.5% | 65.2% | weak |
| **±0.2%** | **35.7%** | **meaningful** |

**A two-domain commensurability test is unfalsifiable unless both fundamentals are measured to
better than about half a percent, and it only becomes genuinely sharp near 0.2%.**

And the programme currently has **zero** domains with a measured fundamental at any precision —
P13.2 has never been executable, because no domain has cleared the resolution criterion.

### So the framing must change

Not to "the comb test is dead" — that would be the null-lock, and it is false. To this:

> The degeneracy leaves a residue that is in principle testable: the ratios of fundamentals
> across domains locking at different registers are $k$-free integers. That test (P13.2) is
> **resolution-limited, not vacuous**: with the register set $\{4..26\}$ the achievable ratios
> are dense to a median 0.70%, so the test carries information only when both fundamentals are
> measured to better than ~0.5%, and is sharp near 0.2%. No domain in the survey currently has
> a measured fundamental at any precision, so the test is **not presently runnable**.

That statement is honest, quantitative, and it *prices* the surviving claim instead of either
asserting or killing it. It belongs in the Lean file's header comment, where the current text
says the comb test is what the engine "actually tests." **It is what the engine would test, at
a precision the programme has never reached.**

---

## ASK 7 — Yes. Make it a corollary, and here it is.

Your instinct is right and the statement is sharper than the prose version. Without the integer
restriction, $k'$ ranges over a continuum. With $N' \in S$ required:

| $N'$ | admissible $k'$ | $k'/k_{\text{geo}}$ |
|---|---|---|
| 4 | 672.791 | 132.10 |
| 8 | 25.938 | 5.093 |
| 12 | 8.762 | 1.721 |
| **16** | **5.0930** | **1.0000** |
| 20 | 3.678 | 0.722 |
| 26 | 2.723 | 0.535 |

**The integer prior does not identify $k$. It reduces a continuum to exactly 23 candidates.**
That is the sharpest honest headline — stronger than "changing $k$ slides you off the comb,"
because it says precisely how much structure the prior buys.

```lean
/-- **COROLLARY (integer-restricted ambiguity).** For each candidate register `N' ≠ 0` there is
    exactly ONE constant reproducing the statistic: `k' = exp(N · ln k / N')`. Restricting `N'`
    to a finite register set `S` therefore leaves exactly `|S|` admissible pairs. The integer
    prior converts a continuum of ambiguity into a FINITE ambiguity. It does not remove it. -/
theorem admissible_k_of_register (C N k N' : ℝ) (hN' : N' ≠ 0) (ls : List ℝ) :
    engineRes C N' (Real.exp (N * Real.log k / N')) ls = engineRes C N k ls := by
  apply degeneracy
  simp only [invar, Real.log_exp]
  field_simp
```
*(Uncompiled. `field_simp` may need `mul_div_cancel₀ _ hN'` in your mathlib.)*

---

## ASK 6 — Perimeter: **no new erratum. One standing note.**

Vols 12–14 already carry V12.8, so they are covered. Vols 9–11's "locked at $16/\pi$" claims are
already superseded by the Claim Ledger and by Vol 14 — the ledger standing is *"no resolved,
locked, screen-surviving register."* The capstone does not reopen any row.

What it does is add a **fourth, more fundamental defeater** that the ledger should state once,
as a standing note rather than per-row errata:

> Prior withdrawals rest on resolution and artifact grounds (Forms A–F, $M/N$). The degeneracy
> is a different and stronger ground: **even a perfectly resolved, artifact-free, null-surviving
> lock would fix the product $N\ln k/C$ and never $k_{\text{geo}}$ itself.** No single-domain
> result can be read back as $k_{\text{geo}} = 16/\pi$, whatever its quality.

This is already the third ground in §4 of my Claim Ledger seal (2026-10-30); the capstone is its
machine-checked form. Point the ledger note at both.

---

## Three small items

**S1 — degenerate hypothesis.** If $N\ln k = 0$, Lean's division gives `omega = 0` and
`degeneracy` holds trivially but meaninglessly. Add `(h₀ : invar C N k ≠ 0)` for cleanliness. It
breaks nothing; it stops a reviewer asking.

**S2 — the phase engine deserves the same file.** $r_p = 24\pi\ln(1+x/x_0)/(N\ln k)$ has the
identical structure. It is a near-copy of the proof and it is what makes the capstone actually
match Vol 12. Do it before green, not after.

**S3 — `verify_lean.sh` as a live gate is the right call** and the best structural idea in the
README. A theorem that stops compiling being a FAILED gate, run before a seal alongside the
first-light regression, is the Lean analogue of a red test. Keep it.

---

## SEAL

**AMEND, then green.** Required before the build is flipped:

1. **Generalise the container** (Ask 5) — the invariant is $N\ln k / C$, three-way.
2. **Add the phase engine** (Ask 2) — otherwise "twin of Vol 12" is a subset claiming to be the whole.
3. **Reprice the comb framing** (Ask 3) — resolution-limited at ~0.5%, sharp at 0.2%, not presently runnable.
4. **Add the integer-restricted corollary** (Ask 7) — 23 candidates, not identification.
5. **Fix the citation language** (Ask 4) — Lean checked an unfolding; the correspondence is human-audited.
6. **One standing ledger note** (Ask 6) — no per-row errata.

**Strength tags.** The degeneracy: **proved** (as mathematics, given the asserted
correspondence). The comb test: **resolution-limited, not falsified** — it is priced, not dead,
and a domain with a 0.2%-precision fundamental would revive it tomorrow.

You asked me to sign the fence before you build it. The fence is in the right place; it needs
to be one post longer in two directions, and the sign on it should say what it actually
encloses. Nobody should be able to read this theorem as proving less than it does, and nobody
should be able to read the comb paragraph as promising more.

*— M. Kish, Referee, Aurora Protocol, 2026-11-24*
