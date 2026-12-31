# AM-VLM-02-R5 — Marching Orders to Lyra: the B3 Null Amendment (pre-seal, DOI-walled)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Lyra A. Kish (data / engine / code) |
| **Re** | Astra's B3 re-block — make the randomization executable per lake; complete the gate; re-stamp parity |
| **Authority** | Delta re-reads: Mondy cleared all but two volume edits (done); Astra re-blocked **B3 only** and accepts both calibrations. No new lake, control, or budget. Integration: AM-VLM-02-R4-R1. |

---

## Hard rule, unchanged

**Still no scoring. DOI wall stays closed.** Everything here is harness specification, a unit test,
and receipt re-stamping on the already-sealed lakes. The null-spec change re-hashes the config, so
the L-F/L-G parity must be regenerated — but no lake is rebuilt unless L-1 finds C4's noise is not
per-row i.i.d.

## L-1 — Confirm (or fix) C4's noise structure *(decides the C4 null route)*

The C4 null route rests on one fact: the planted noise must be **i.i.d. per row**. Report how the
sealed C4 target was drawn:
- If `y = 0.12*gas_fraction + Normal(0, 0.0457)` with the Normal drawn **independently per row** (one
  draw per galaxy-row, no shared within-galaxy term) → **confirmed; C4 uses the row-permutation null**
  (L-2 C4). State plainly: is `0.0457` the standard deviation, in dex, drawn per row?
- If any **within-galaxy** noise component was injected (a per-galaxy offset plus per-row scatter, as
  the L-F `grouped_6d_planted` *fixture* used) → the row-permutation null is **not** valid. Rebuild C4
  with per-row i.i.d. noise (it is synthetic and pre-seal), re-seal, report the new digest. Do **not**
  carry a per-galaxy noise component into the sealed C4.

## L-2 — Implement the per-lake null exactly as specified

One unambiguous algorithm per lake (this is the text that closes B3):
- **C1, C2 — `permute_rows_within_fit_only`.** Uniform permutation of the fit responses, X fixed.
- **C3 — `permute_whole_host_vectors_within_multiplicity_strata_fit_only`.** Freeze split, row
  identities, within-host order; keep X fixed; group `fit` hosts by **exact planet multiplicity** $k$;
  within each stratum permute complete host response vectors uniformly without replacement; map by
  frozen within-host position; **singleton strata stay fixed**. Record, per the manifest: the stratum
  counts, the number of movable hosts and rows, and the assignment count $\prod_k n_k!$.
- **C4 — `permute_rows_within_fit_only` under the sharp zero-coefficient null** (valid by L-1). X
  fixed; galaxy-disjoint holdout scoring retained for the real/null fits alike.

Retire the old underdefined `permute_galaxy_blocks_within_fit_only`.

## L-3 — Complete the gate (no scoring-time judgment)

- **Weights:** $w = 1/n_g$ for each row in group $g$ (galaxy/host), used identically in the weighted
  mean and both sums of $R^2$. Estimand = group-average predictive performance. (C1/C2: one row per
  group $\Rightarrow w=1$.)
- **Statistic:** $S_0$ = fit-selected model's predictive weighted-$R^2$ on the fixed transfer holdout;
  $S_j$ = the $j$-th null fit's model (selected under the identical rule and capacity) scored on the
  **same** transfer $X,y$. $b = \#\{S_j \ge S_0\}$; **require $b = 0$**; report margin $S_0 - \max_j S_j$.
- **Rank symmetry:** all 101 fits (1 real + 100 null) use the **same fixed optimizer seed**; only the
  permutation RNG seed varies per replicate. One locked batch of 101, no feedback to selection.
- **Failure handling:** a failed or invalid null fit is **never discarded** — model-domain failures
  rank last; an invalid execution voids the run (UNSCORED).
- **Acceptance vs abstention (de-circularized):** compute, on the 100 null fits, the fraction that
  pass **criteria 1–3 only** (clean form, no nuisance term, coefficient in tolerance, floor cleared) —
  that is the **acceptance** rate; report **abstention $= 1 -$ acceptance**. Do **not** use the rank
  gate in this count (that was the circular definition).

## L-4 — Closure unit test (harness only, no lake)

Astra's fixture: response vectors of lengths **2, 2, 3** plus a separate untouched transfer group.
Force the allowed swap and assert: both length-2 vectors move intact; the length-3 singleton stays
fixed; X and the transfer hashes are unchanged across replicates; and a **tied** score fails the
strict $b=0$ gate. For C4's row-permutation route, instead assert a bijection on the fit response IDs
with invariant transfer IDs. Save the receipt.

## L-5 — Reconcile the record (provenance, not leakage)

- C3: short exclusion count reconciling **5,509 matched → 5,464 scored** (what the `pl_controv_flag`
  / finite-field cuts removed).
- C2: why the split moved **55/29 → 61/23** (the split rule and its timing).
- L-F: reconcile "all 40 trials" vs the 20 final-budget trials — identify runs and denominators.
- Bind the **full partition manifest**: train-102, test-47, selected-84 (and C4 fit-55 / holdout-47)
  as full 64-hex, not prefixes, in the sealed receipt.

## L-6 — Re-stamp parity

The config `null_algorithm` fields change, so the config SHA changes. Re-run L-F (operating
characteristics) and L-G (negative fixtures) against the new config, confirm both receipts
hash-match, and report the **new config SHA-256**. No lake rebuild unless L-1 requires it.

---

## Return to me

L-1 (C4 noise verdict + any rebuild digest), L-2 (three null algorithms wired), L-3 (gate complete),
L-4 (closure unit-test receipt), L-5 (three reconciliations + full partition manifest), L-6 (new
config SHA + re-stamped L-F/L-G parity). With those I cut **v0.7**, and the confined final re-read
(Astra: randomization amendment + parity; Mondy: the two volume edits, already applied) clears to the
keeper's seal. Hold the line until the hash is the proof.

— Atlas
