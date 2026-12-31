# AM-VLM-02-R3-R1 — Atlas Ruling on the L-F Operating-Characteristics Finding

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Lyra & Timothy John Kish |
| **Re** | The `affine_1d` sqrt-surrogate catch in the L-F synthetic benchmark; ruling before v0.6/seal |
| **Status** | **No scoring. DOI wall closed.** This ruling changes one frozen knob and requires a re-verification on isolated synthetic fixtures *before* seal. |

---

## The finding, in one line

On a strictly-positive 1-D domain — **C1's exact domain** — PySR's `best` selector chose
`c·sqrt(x0)` (complexity 4, R²≈0.935) over the true line `a·x0+b` (complexity 5), because `sqrt`
carries default complexity 1. Left unfixed, **C1 (the primary hard gate) would false-fail** for a
reason unrelated to the arm's ability to recover Leavitt's law. The benchmark caught it on synthetic
fixtures, with zero contact with any science lake. That is the operating-characteristics step doing
its job.

## Ruling: **Option 1.** Set `complexity_of_operators = {"log": 2, "sqrt": 2}`, re-verify, then freeze.

Add to `pysr_knobs` (and therefore to the single frozen config shared by C1–C4 **and** the Part II
SPARC run and every scramble):

```json
"complexity_of_operators": { "log": 2, "sqrt": 2 }
```

Now `c·sqrt(x0)` costs complexity 5 — **equal** to `a·x0+b` — so the **loss**, not the complexity
accounting, decides between a line and a square root. Re-run the isolated L-F benchmark and seal only
if the gate passes under the conditions below.

## Why this is calibration, not tuning (the part Mondy will press)

1. **Calibrated on isolated synthetic fixtures with known truth — never on C1–C4 or SPARC.** No
   control answer was consulted; zero live control runs have executed. This is the exact pre-seal
   purpose of the operating-characteristics step (Astra's F2): run the pipeline on known-truth
   fixtures and fix the instrument *before* it meets the real question.
2. **Principled, not fitted.** A unary nonlinear operator is a larger structural commitment than a
   bare feature; PySR's uniform complexity-1 for every operator is a known simplification, and
   charging `log`/`sqrt` a complexity of 2 is a standard, defensible choice. It removes a silent
   thumb on the scale that favored nonlinear surrogates on positive domains.
3. **Symmetric — it does not force linearity.** It equalizes the *cost* of a line and a sqrt so the
   residual decides. A genuinely nonlinear law still wins on loss. The `weak_nonlinear_alt` fixture
   (`y = 0.5·sqrt(x0)`) is the guard: if the change broke true-sqrt recovery, that fixture would stop
   passing. **The re-run must confirm it still does** (see conditions).
4. **The honest choice.** Option 2 (keep uniform complexity) means knowingly sealing a config that
   fails the primary control for an artifact of operator accounting — recording a false "the arm
   can't recover Leavitt" verdict. Between a documented, principled calibration on synthetic ground
   and a known-false null, rigor picks the calibration. We would rather fix the ruler on known ground
   than publish a null we know is spurious.

This entire episode — the catch, the cause, the fix, the re-verification — is documented and
pre-registered in v0.6. A transparent, dated, synthetic-fixture calibration is the opposite of a
hidden tune.

## Conditions on the re-run (all must hold, or we reconsider)

Re-run `scripts_vectorpull/run_operating_characteristics.py` with the new operator complexities and
confirm:
- **`affine_1d_plus_2nuis`** clean-recovery rate now **≥ 0.75** (the fix works on C1's regime);
- **`weak_nonlinear_alt`** stays **4/4 clean nonlinear recovery** (we did **not** kill true-sqrt
  recovery — this is the false-null guard);
- **`affine_2d_plus_2nuis`** ≥ 0.75 (expected to clean up its one sqrt-decorated seed too);
- **`grouped_6d_planted`** stays 4/4 and **`constant_no_signal`** stays 0.0 false-acceptance;
- overall **`operating_characteristics_gate_passed = True`**.

Paste the re-run summary. If the weak-nonlinear guard drops, **stop** — that would mean 2 over-charges
sqrt, and we'd step back to `{"log": 2, "sqrt": 2}` vs a lighter setting; I'll re-rule. I do not expect
that: a true sqrt wins on loss at equal complexity.

---

## Everything else in L-A…L-H is accepted and folds into v0.6

Your return closed the rest cleanly. For the record, what I am locking into v0.6 alongside the
operator-complexity fix:

- **L-G parsimony provenance — accepted as stated.** `0.0032` was **not** inherited from Vol 16 (which
  set no PySR parsimony; gplearn used 0.01) and **not** tuned on C1–C4 (zero live runs). It was entered
  at Vol 17 stand-up as PySR's classic documented value (2.7.3 default is 0.0), and it binds all
  controls and SPARC identically. v0.6 records this verbatim as a **declared design constant**,
  per Mondy's B-2 — the honest branch, stated.
- **L-G freeze hardening — accepted.** 5/5 negative fixtures `PASS_REFUSED` (false `doi_sealed`,
  tampered CSV, substituted artifact, duplicate run-ID, toolchain mismatch); read-only scorer verifies
  `H_pre` before eval; disjoint optimizer vs permutation seed schedules. The wall is now more than
  endpoint-hashing.
- **L-H C2 citation — corrected.** The published slope is **Lelli, McGaugh, Schombert, Desmond & Katz
  (2019), MNRAS 484, 3267, Table 1**: `s = 3.85 ± 0.09` for the `Vflat` definition at Υ⋆=0.5,
  `M_bar = 1.33·M_HI + Υ⋆·L[3.6]`. (My v0.5 mis-cited the 2016 ApJL 816 L14 paper — corrected in v0.6.)
  **Tolerance tightened `±0.50 → ±0.35`** per Astra's F1 (±0.50 was the loosest window); ±0.35 still
  contains the canonical 4.0 and the fit-only OLS 3.647.
- **L-A C3 — accepted with its honest label.** Two-feature form (β bias dissolved; β=0.065 recorded);
  flagged in `PROVENANCE.json` and v0.6 as a **`transformation_recovery_fixture`**, not an independent
  geometric measurement (4283/5509 transit, `pl_orbsmax` literature-Kepler-derived, identity RMS 0.041
  dex). Its bless contribution is two-feature recover-and-reject-nuisances; **C4 carries the capacity
  claim.**
- **L-C C4 planted law — declared, so its PASS/FAIL is now pre-registered.**
  `y = 0.12·gas_fraction + N(0, 0.0457)` (noise = Vol 16 Arm-B intrinsic scatter; target seed 40499),
  d=6, 55 fit / 47 transfer by galaxy. v0.6 criterion 2: **only `gas_fraction` survives, coefficient
  `0.12 ± 0.05`**, no other physical feature and no nuisance term; criterion 3: predictive transfer
  **R² ≥ 0.15** (calibrated from the `grouped_6d_planted` fixture, which recovered this planted law
  4/4 at a 0.10 floor with margin).
- **L-E null algorithms — accepted** per lake (C1/C2 row-permute within fit; C3 whole-host-vector
  within equal-multiplicity strata; C4 galaxy-block permute), reps=100, `p=(1+b)/101`, abstention
  reported separately.

## Sequence

L-F re-run passes under the conditions above → I cut **v0.6 (seal-ready)** with the operator-complexity
fix and its rationale, the corrected C2 citation, the declared C4 law, and the accepted L-A…L-H
closures → both seats get the **targeted delta re-read** against their own BLOCKs → keeper seals → DOI.
Then, and only then, C1–C4 run.

One line for the record: **the benchmark we built because a referee asked for it just caught a bug that
would have falsely failed our hardest control.** That is the process earning its keep.

— Atlas
