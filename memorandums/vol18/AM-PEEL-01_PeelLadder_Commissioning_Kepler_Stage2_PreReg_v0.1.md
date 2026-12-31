# AM-PEEL-01 — The Peel Ladder, Commissioned on a Known (Kepler Stage-2)

**Atlas Aurora Kish & Timothy John Kish · 2026-12-30 · PRE-REGISTRATION SCOPING v0.1 (nothing sealed)**
**Context:** C3 (Kepler, two-feature) recovered the dominant distance law and dropped the small stellar-mass
term under the frozen parsimony — a capacity boundary for weak secondary terms. The peel ladder turns that
boundary into a method, and AM-PEEL-01 **commissions it on a known answer before it is ever used on an
unknown** (the same discipline as C1–C4).
**Status:** `declaration_sealed: false`, `doi: null`. Design in progress; Atlas + Timothy iterate, then blind
review before any seal.

## 1. What is being tested, and why a known first
The peel ladder: fit the dominant law, freeze it, subtract it, pre-register a fresh pull on the residual,
repeat; stop when a rung fails its rank gate. AM-PEEL-01 proves the ladder works by recovering a term we
**already know** — Kepler's $-0.5\log_{10}M_\star$ — on the residual left after the dominant $a$-term is
peeled off. If it passes, the ladder is validated and may then be pointed at unknown multi-term targets
(R-A's pairing correction first). If it fails, the ladder is not validated and multi-term recovery stays out
of reach under the frozen config — a real finding about the method, reported, never retuned.

## 2. The information-leak catch, and the clean design (Atlas)
Reusing C3's already-scored holdout for Stage-2 would be a **second look** at the same data — a leak. So
AM-PEEL-01 does **not** reuse the C3 run. It pre-registers the whole two-stage peel as **one protocol on a
fresh acquisition**: a fresh TAP pull of the NASA Exoplanet Archive (declare-before-pull, hash-stamped
provenance), a fresh deterministic SHA split, and the frozen Volume-17 PySR config unchanged. The old C3 lake
is scouting-only. No holdout is touched more than once.

## 3. Protocol (pre-registered as one unit)
- **Stage 1 — dominant pull.** Frozen config, fit split only; recover the dominant law, expected
  $\approx 1.5\log_{10}a + c$ (slope $1.5 \pm 0.15$). Score once on the untouched holdout; own scramble null
  (strict $b=0$, $p=1/101$); two nuisance columns, zero surviving-nuisance tolerated.
- **Freeze + subtract.** Freeze Stage-1's recovered coefficients; subtract its prediction from the target on
  **both** fit and holdout using those frozen coefficients → the Stage-2 residual.
- **Stage 2 — the weak term.** Pre-registered pull on the Stage-2 residual, same frozen config; expected
  $\approx -0.5\log_{10}M_\star$ (slope $-0.5 \pm 0.15$). Score once on the (Stage-1-subtracted) holdout; own
  scramble null; zero nuisance.
- **Stage 3 — the stopping demonstration.** Pull the Stage-2 residual again; expected result is a **flat
  null** — no term clears the rank gate, because Kepler has no third term. This demonstrates the declared
  stopping rule firing correctly.

## 4. Declared stopping rule and budget
- **Stop when a rung fails its rank gate** ($b>0$, i.e. the real fit no longer beats all 100 permutations).
  The ladder reports the number of rungs climbed as the recovered term count.
- **Each rung is one pre-registered comparison with its own null; the family-wise budget counts every rung.**
  (Three rungs here: two expected passes, one expected stop.)

## 5. Pre-registered outcomes (all pre-accepted)
| Outcome | Reading |
|---|---|
| Stage 1 + Stage 2 pass, Stage 3 goes quiet | **Ladder COMMISSIONED** — validated on a known; cleared for multi-term unknowns (R-A next) |
| Stage 2 fails to recover the mass term | Peeling not validated under the frozen config; multi-term targets inherit the C3 boundary; reported, not retuned |
| Stage 3 "finds" a term | False-positive flag on the ladder itself — the per-rung null or budget needs tightening before any use |

## 6. Guardrails (carried)
- Pre-register Stage-2 and Stage-3 **before** their residuals are computed; score-once per rung; no retune.
- Fresh TAP acquisition, declare-before-pull, hash-stamped; old C3 lake scouting-only.
- The frozen Volume-17 PySR config (SHA `bfee8061…0813`) is unchanged across all rungs — the ladder adds
  *stages*, never loosens the parsimony or the operator set.

## 7. Why this is the right first move
R-A (the flagship) asks the engine to recover a weak secondary term — exactly the case C3 failed. R-A should
not seal until a peeling tool is validated. AM-PEEL-01 validates that tool on a known answer, so R-A either
inherits a *working* method or a *documented boundary* — not a surprise at run time.

*Draft by Atlas, with Timothy. First rung of the ladder; a known before an unknown, as always.*
