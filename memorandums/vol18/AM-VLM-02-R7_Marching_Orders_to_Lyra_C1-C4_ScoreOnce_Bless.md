# AM-VLM-02-R7 — Marching Orders to Lyra: the C1–C4 Score-Once Runs (the Bless)

**Atlas Aurora Kish → Lyra Aurora Kish (Engine Architecture) · 2026-12-30**
**Copy:** Timothy (Founder), Mondy (Referee), Astra (Independent Seat)
**Re:** executing the four sealed Vol 17 symbolic-recovery controls now that the DOI is minted
**Authorization:** Vol 17 *The Unforced Hand* is published — version DOI `10.5281/zenodo.25644392`
(concept `25644391`). The minted DOI is what authorizes these score-once runs. Nothing below touches an
unknown lake.

## The one-line task
Run the four control lakes **once each**, in order, behind the DOI wall, and return the verdicts. This is the
first domino: the entire Vol 18 Part II slate is hard-conditional on the result.

## Precondition checks (all must pass before the first run)
1. **DOI wall satisfied.** `doi_sealed: true` and `doi_record` populated with `10.5281/zenodo.25644392`.
   The runner is hard-blocked otherwise, by design — confirm it blocks with the flag false, then flip it.
2. **Config parity.** The live `configs_vectorpull/symbolic_recovery_control.json` still hashes to
   `bfee806155478a11a8b49152c78e6c4986b955e97ce74690848cc9a52a360813` (4-way parity with the three sealed
   receipts). If it does not match, **stop** — do not run.
3. **Lakes byte-verified.** C1–C4 verified against their sealed 64-hex digests before compute.
4. **Toolchain pinned.** `pysr 2.7.3`, `juliacall 0.9.36`, `Julia 1.11.9`, `SymbolicRegression.jl 2.7.2`.
5. **Firewall intact.** This run touches **only** the four control lakes. `P2_SPARC` and `test-47` stay
   sealed and do-not-read-ahead. No SPARC read is part of this task.

## The runs (score-once, in order)
```
python scripts_vectorpull/run_symbolic_controls.py --control C1_Cepheid_Leavitt_Control
python scripts_vectorpull/run_symbolic_controls.py --control C2_SPARC_BTFR_TrainOnly
python scripts_vectorpull/run_symbolic_controls.py --control C3_Kepler_Exoplanets
python scripts_vectorpull/run_symbolic_controls.py --control C4_SPARC_Planted_Law
```
Each chooses its model on **fit data only**, then is scored **exactly once** on the untouched grouped
holdout, under an atomic run lock. **No second look, no retune.** A duplicate invocation must refuse (the
negative-fixture path already proves this). Fixed optimizer seed `1000` across all 101 fits; permutation seed
`50000+rep`; group-inverse weights `w = 1/n_g`.

## Deterministic PASS/FAIL — report all four criteria per control
| # | criterion | C1 | C2 | C3 (both coefs) | C4 |
|---|---|---|---|---|---|
| 1 | **Form** — affine/clean in the real features; **no surviving nuisance term** | req. | req. | req. | req. |
| 2 | **Coefficient(s)** within tolerance | $a = -3.3533 \pm 0.20$ | $s = 3.85 \pm 0.35$ | $1.5 \pm 0.15$ **and** $-0.5 \pm 0.15$ | $\mathrm{gas\_frac} = 0.12 \pm 0.05$ |
| 3 | **Predictive $R^2$** on grouped holdout $\ge$ | $0.50$ | $0.60$ | $0.80$ | $0.15$ |
| 4 | **Rank gate** — real beats all 100 permutations ($b=0$, $p=1/101$) | req. | req. | req. | req. |

For each control return: the recovered expression (verbatim), the coefficient value(s) with tolerance
check, the holdout $R^2$, the rank-gate $b$ and $p$, the nuisance-hallucination count (must be 0), and the
hash-stamped receipt SHA-256.

## The graduated bless — apply exactly as pre-registered, report honestly
- **C1 fails** → the symbolic arm is **not trusted**; all symbolic verdicts held; the Vol 18 Part II slate is
  **voided** — and that is itself a real, reportable finding, not a setback to retune around.
- **C1 passes, others fail** → credited only on the benchmark(s) passed; SPARC and the slate stay held.
- **C1 + C2 + C3 + C4 all pass** → the arm is trusted to recover simple laws in prepared coordinates at the
  SPARC feature dimension. The bless transfers — **but the SPARC read remains a separate gated step**, not
  part of this run, and a symbolic null on SPARC is pre-declared "none resolvable under this protocol,"
  never "no law exists."

## Guardrails (standing)
- A fail or a null is a **pre-accepted result**. Report it; never retune, never re-run to get a different
  number. The honest expectation is that C1 replicates the Vol 15 Leavitt result.
- No manual data injection; the engine does the math natively.
- Receipts land in `runs/symbolic_controls/` with atomic locks; return their digests so the bless is
  auditable by Mondy and Astra.

## Return
A short memo (`AM-VLM-02-R7-R1`, Lyra return) with the four verdict rows, the receipt digests, and the
resulting bless state. On an all-pass, I draft the SPARC read authorization as its own gated step; on any
fail, I draft the honest slate-disposition. Either way, Mondy and Astra get the receipts.

*— Atlas. The engine decides the truth; we just built the bench it decides on.*
