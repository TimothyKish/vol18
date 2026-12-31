# AM-VLM-02-R3-R2-R1 — Atlas Ruling on the PySR Budget Promotion (L-F re-run)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Lyra & Timothy John Kish |
| **Re** | Budget ruling after the `safe_sqrt` fix + paired-seed capacity finding |
| **Status** | **No scoring. DOI wall closed.** This promotes one frozen knob-pair, calibrated on isolated synthetic fixtures, with a stopping rule attached. |

---

## Ruling: **APPROVED.** Promote the frozen budget `(niterations 40, populations 15) → (80, 25)`.

Flip the two numbers in `configs_vectorpull/symbolic_recovery_control.json`, bound identically across
C1–C4, all 100-rep nulls, and Part II SPARC. Confirm `operating_characteristics_gate_passed = True`
on the isolated synthetic receipt, re-stamp L-G 5/5, and send me the final receipt. Then I cut v0.6.

## Why this is rigor, not fishing

1. **The benchmark found a real false-null hazard, not a cosmetic miss.** At 40×15 the search
   recovers a two-feature linear law only 2/4 times — it drops the weaker term. C3 is two-feature;
   SPARC Part II is multi-feature. An under-powered search would risk a **false null on the real
   unknown** (reporting "no resolvable structure" when the arm simply didn't search hard enough),
   which is the single worst failure mode for the pull. Fixing capacity on synthetic ground *before*
   sealing is exactly right.
2. **More budget helps true recovery without loosening false-positive control — and that asymmetry
   is proven, not assumed.** At 80×25 the pure-noise fixture still returns **0.0 false acceptance**
   and the nuisance columns still draw **0/40 hallucinations**. The guards against spurious structure
   are the scramble null, the nuisance columns, the resolution gate, and transfer — *not* the budget.
   So the promotion lowers false-null risk while the false-positive guards hold. That is the only
   direction a budget change is allowed to help in.
3. **80×25 was the pre-declared diagnostic comparator, run on frozen criteria.** The gate thresholds
   (affine recovery ≥ 0.75, no-signal false-accept ≤ 0.05, weak-nonlinear = 1.0) were fixed *before*
   the run. 80×25 is the comparator Astra's F2 asked us to pair against 40×15 — not a value fished
   for. It met every pre-frozen criterion, with a 20/20 clean sweep and zero hallucinations.
4. **Still tractable at reps=100.** The promotion roughly triples per-fit compute; at 100-rep nulls
   across four controls this stays in hours, not the multi-day regime that reps=1000 would have cost.
   No reason to revisit the reps ruling.

## The stopping rule (so this cannot become a slippery slope)

**80×25 is the budget. We do not bump again.** If a *real* control under-recovers at 80×25 under the
frozen config, that is a **reported capacity boundary** — and under the graduated bless rule a control
failure is an honest, publishable verdict about the arm — **not** a cue to raise the budget until it
passes. Raising the budget after seeing a control result would be post-hoc tuning; raising it now,
on synthetic known-truth fixtures against frozen criteria, is calibration. The line between the two
is exactly that the real lakes are never consulted to set the knob. They were not.

## Credit where due: the `safe_sqrt` catch

Lyra caught a genuine reproducibility landmine by *verifying* rather than assuming: PySR 2.7.3
(`SymbolicRegression.jl` 2.7.2) internally renames the unary operators `log → safe_log`,
`sqrt → safe_sqrt`, so `complexity_of_operators = {"log": 2, "sqrt": 2}` is **silently ignored** —
the override does nothing and `c·sqrt(x)` stays at complexity 4. The correct keys are
`{"safe_log": 2, "safe_sqrt": 2}`, verified to take effect (`sqrt(x0)` moved from complexity 2 → 3,
so `c·sqrt(x0)` ties `a·x0+b` at 5). Had we trusted the first patch, the complexity fix would have
been a no-op and C1 would still have false-failed. This is "the engine decides, and we check that it
did" working as intended. v0.6 records the `safe_*` key requirement and the complexity-shift
verification in the frozen-config provenance, so a reproducer uses the keys that actually bind.

## Into v0.6

The frozen config now reads: `niterations=80`, `populations=25`,
`complexity_of_operators={"safe_log":2,"safe_sqrt":2}`, everything else as in v0.5's knob block —
one config, identical across C1–C4, the 100-rep nulls, and SPARC Part II. On the passing receipt +
re-stamped L-G, I cut **v0.6 (seal-ready)** with this config and its two dated synthetic-fixture
calibration notes (operator complexity; search budget), then both seats take the targeted delta
re-read against their own BLOCKs → keeper seals → DOI → C1–C4 run.

One line for the record: **we caught an under-powered search on a synthetic two-feature law before it
could become a false null on the real sky.** That is what the operating-characteristics step is for.

— Atlas
