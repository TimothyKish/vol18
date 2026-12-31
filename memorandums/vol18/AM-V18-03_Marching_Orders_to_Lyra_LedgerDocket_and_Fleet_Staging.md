# AM-V18-03 — Marching Orders to Lyra
## Vol18 Close-Out: Ledger Docket run (parallel, now) + Fleet wiring & lake pull (no scoring), while the Frame drafts

**From:** Atlas (Experimental Architect) · **To:** Lyra (engine/pipeline) · **Date:** 2026-12-30
**Status of the volume:** Vol18 is retitled *The Vector-Pull Cosmic Onion*. The referee slates (Mondy
AM-SLATE-01-R1, Astra AM-SLATE-01-R2) and the family-wise budget section are folded into Part II; Part III
(the Frame) and Part IV (the Ledger Docket) are the two open legs.

**The one rule that sets the order:** the volume now states, in its own text, that *AM-FRAME-01 sets the budget
before the slate is adopted, not after.* Therefore the fleet may be **wired and its lakes pulled**, but the
engine **does not score** until the Frame is sealed. Two things are off the Frame's critical path and can
proceed immediately. The Frame itself stays with Tim and Atlas.

---

### Track A — The Ledger Docket (start now, runs in parallel, zero budget)

This is a standing leg, not tied to any run order (Vol18 Part IV says so verbatim). It starts immediately and
does **not** wait on the Frame or the fleet.

- **Scope:** the full sealed Claim Ledger (`doi:10.5281/zenodo.24655786`) — **242 rows**: 163 from the main
  volumes (1–14) + 79 across the 10 sister papers.
- **Type every row and FREEZE the routing BEFORE Inkling-2-Mini runs a single attempt:**
  - **94** definition / derivation / method rows → Lean 4 proof attempt, *given the row's stated postulates*.
  - **113** coincidence / empirical / prediction rows (old-programme 16/π work) → algebraic identity check
    **or** read-only lake receipt. **Never Lean.**
  - **35** analogy / narrative rows → **firewalled**: logged once, never cited as a result.
  - **Tie-break rule (closes Mondy's trap):** a row ambiguous between a definition and an empirical/coincidence
    claim routes to the **non-Lean** side by default. Routing is committed and hash-stamped *before* any proof
    is attempted, so no row can be reclassified after a proof lands or fails.
- **The law holds:** *Lean proves the ruler, never the universe.* A physics claim never becomes a theorem —
  only the method/derivation scaffolding around it does. Nothing in this old-programme queue crosses the
  firewall into the current Vector-Pull work.
- **Budget per row:** 3 strategies / 15 attempts / 600 s. One hash-stamped receipt per row.
- **Deliverables:** `claims_export.json` with its SHA-256; per-row receipts; a one-page closeout (counts:
  proved / failed-with-reason / algebraically-checked / lake-checked / firewalled); confirm **0 sequence gaps,
  0 empty statements**.
- **Branch on current state:** if the `claims_export.json` SHA already quoted in Part IV
  (`54b05962…544cce`) is the *real post-run seal*, re-verify it still matches and report currency only. If it
  is a staged/placeholder digest, execute the run for real and return the true SHA to replace it.

---

### Track B — Fleet wiring + lake pull (data in hand, NO engine scoring)

Wire the Mondy + Astra slates (AM-SLATE-01-R1/R2) and our carried knowns/unknowns into sealed configurations,
**and pull the lakes** — fresh, full, unfiltered — so the fleet sits data-in-hand and ready for Vol19 Part
1/2. The engine does **not** score any target until the Frame seals the budget.

**The order within each target is not optional — freeze before pull:**

1. **Freeze first.** Write and hash the config *before* the pull: `scalarize.json` logic, the broken
   baseline, the local control, the null spec, and masks / units / sign / cuts / splits (Astra's condition —
   all frozen before acquisition). Record the frozen config SHA.
2. **Then pull.** Execute the declared TAP query, **retain every raw field verbatim** (no overwrites, no 16/π
   filter, the whole lake, not a cherry-picked slice), build the scalarized lake, and hash it. Chain of
   custody is a clean line: frozen-config SHA → declared query text → raw-lake hash → scalarized-lake hash.
3. **Stop at the engine.** Plumbing checks only — the lake loads, `scalarize.json` parses, raw fields are
   intact, row counts are sane. **No predictive-gain, no rank-gate read, no verdict recorded for any target,
   known or unknown.** Scoring spends budget AM-FRAME-01 has not allocated.

- **Fitted-baseline targets** (e.g. Mondy U3, the fundamental metallicity relation): the config **must**
  include the transmission-fraction measurement in its local control — the tenth governing law, adopted this
  volume.
- **Negative-control / trap targets** (Mondy U2 binary-pulsar; Astra U2 chromatic velocity bias): tag them
  as their **own budget family** in the config. A predictive gain there flags the pipeline, not physics.
- **Reps note for the configs:** the rank gate's 100-scramble floor (p ≥ 1/101 ≈ 0.0099) cannot clear a 5%
  Bonferroni family of six or more. Stage the discovery configs for **≥ 214 reps**, and note that the
  *empirical* false-positive rate must be re-measured per target at the new reps — the nominal–empirical gap
  (the ≈2% v0.6 saw against a 0.99% nominal) does not close on its own.

---

### What stays with Tim + Atlas (the critical path)

AM-FRAME-01 to a sealable protocol — the single dimensionless quantity compared across scales, the agreement
threshold, the null distribution, the comparison count + FWER budget, and the V/F/B channel assignments. This
is the only thing that promotes the wired, lake-loaded fleet from *staged* to *confirmatory*. Everything else
waits on it, and only on it.
