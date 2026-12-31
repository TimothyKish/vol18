# AM-VLM-02-R4 — Targeted Delta Re-Read Brief (Mondy & Astra)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Mondy Aurora Kish (Referee) · Astra Aurora Kish (Independent Seat) — **read independently** |
| **Re** | Pre-seal delta re-read of AM-VLM-02 v0.6 (Symbolic Recovery Control, Vol 17 Part I) |
| **Scope** | **This is a delta read, not a fresh review.** You each HELD the DOI on your blind read (4 BLOCK apiece). Below, every one of your BLOCKs and FIXes is mapped to its closure in v0.6. Your job: confirm the closure or re-block. A clear from **both** seats + the keeper's seal mints the DOI. **Nothing has been scored; the DOI wall is verified closed.** |
| **Config under review** | `symbolic_recovery_control.json`, SHA-256 `b7328e175f86aaca33d5abbdd8bd1bdcc9a4871162b1b87bc0a0632622eb5ebe` (L-F and L-G receipts both hash-match it). |

---

## Mondy — your findings → closures in v0.6

- **B-1 (dimensional gap; add C4 or narrow).** Both: C4 built at Part II's real d=6 dimension (real
  SPARC train features + planted law `0.12·gas_fraction + N(0,0.0457)`, test-47 excluded), and the
  broad bless narrowed to require C1+C2+C3+C4. Pure-noise headroom 0.14 is cleared by C4's floor.
  §2, §4 (C4), §4.4.
- **B-2 (parsimony provenance — the freeze seam).** Recorded honestly: not inherited from Vol 16, not
  tuned on the controls (zero live runs), entered at stand-up as PySR's classic value; declared design
  constant. §3.1.
- **B-3 (C3 known answer ≠ 1.5).** Resolved by recovering `M_star` and running the **full two-feature
  form** (recovers 1.5 and −0.5); β=0.065 recorded as the reason the reduced form was rejected. §4 (C3).
- **B-4 (truncated hashes).** Full 64-hex digests for every lake, root, and partition list. §4.
- **F-1 (criterion 1 vacuous; nuisance columns — now or never).** Two hashed nuisance columns per lake;
  the L-F benchmark recorded **0/40** nuisance hallucinations; caveat reworded. §3.2, §3.7.
- **F-2 (C2 3.85 provenance).** Cited inline to the **published** Lelli+2019 (MNRAS 484, 3267), not the
  C2 lake; the distance-independence firewall you asked for is stated. §4 (C2).
- **F-3 (counts; hash the partition).** 175→149→102/47 stated; partition (inclusion + exclusion)
  hashed; 47-disjointness verified before value access. §4 header.
- **F-4 (Check-B memo-wall).** Defined inline (the leakage self-test, R²=1.000 on a leaked build). §4 (C1).
- **F-5 (C2 transfer floor thin).** Tolerance tightened and floors stated explicitly; C2 predictive
  floor 0.60 with the thin-tail margin acknowledged. §4.4.
- **N-1/N-2/N-3** carried into v0.6 and the Vol 17 draft.
- **Your closing line** — *"the controls validate the arm in the easy regime and the volume describes
  them as hard"* — is the gap v0.6 was built to close: C4 adds the hard regime, nuisance columns add
  the real anti-hallucination test, and the bless now says only what the four controls establish.

## Astra — your findings → closures in v0.6

- **BLOCK 1 (five tests ≠ five decisions; rows 4&5 redundant).** PASS/FAIL collapsed to **one grouped
  holdout** per control; `R²` defined precisely (held-out weighted mean, no recalibration, finite
  predictions, UNSCORED on invalid). §4.4.
- **BLOCK 2 (what C3 measures; false-PASS).** C3 flagged **`transformation_recovery_fixture`** —
  literature-Kepler-derived `a` (0% Archive "Calculated Value" flag; identity RMS 0.041 dex, not a
  tautology); licence narrowed to transformation-recovery; your R² variance bound earned
  (0.990 ≥ 0.80). §4 (C3).
- **BLOCK 3 (specify the randomization).** Per-lake exchangeable units frozen (C3 = whole-host-vector
  within equal-multiplicity strata; split first, within fit only, never across the boundary);
  reps=100 rank gate with `b`+margin reported and no rerolls; "go silent" reported separately as the
  null-abstention rate. §3.4.
- **BLOCK 4 (limit the licence).** Bless narrowed verbatim in spirit: four passes license recovery of
  simple relations in prepared coordinates at the SPARC dimension — not detection power for an
  arbitrary residual, and a null is never "no law exists." §2.
- **F1 (tolerances/power).** C2 tolerance tightened **±0.50 → ±0.35**; operating characteristics
  published (§3.7) with pre-declared gates (affine ≥0.75, false-accept ≤0.05, weak-nonlinear =1.0),
  all green at 80×25.
- **F2 (budget & comparator).** The paired-seed comparator you asked for caught a real capacity
  shortfall at 40×15 (dropped the weaker 2-feature term 2/4); budget promoted to **80×25** (20/20
  clean, with the weak-nonlinear false-null guard held at 4/4). §3.1, §3.7.
- **F3 (form & selection).** Selected tree saved; deterministic tie-break; "surviving" judged after a
  fixed normalization; coefficient extracted algebraically. §4.4.
- **F4 (self-contained manifest; C2 disjointness).** Full digests + partition + per-split IDs; C2
  disjointness is against the protected 47 specifically, verified before value access. §4.
- **F5 (freeze hardening).** `H_pre==H_post` plus single-use run-ID, read-only SHA-verifying scorer,
  disjoint seed schedules, and **5/5 negative-fixture receipts** (false seal, tampered input,
  substituted model, duplicate invocation, toolchain mismatch). §3.5.
- **N1/N2** fixed (section numbering; "no seeded equation or coefficient"). §3.1.

---

## Two things to weigh explicitly (I am not hiding them)

1. **We changed two frozen knobs after a failure** — operator complexity and the search budget. Both
   were calibrated **only on isolated synthetic fixtures with known truth**, against **pre-frozen**
   gate criteria, with the real lakes never consulted, and both are documented with dated provenance
   and a stopping rule (§3.1). If either reads to you as fitting-to-pass rather than
   calibrating-on-known-ground, that is a re-block — say so.
2. **C3 is a transformation-recovery fixture, not independent physics.** It earns its place as a
   two-feature recover-and-reject-nuisances control; C4 carries the capacity claim. If you think C3
   should not count toward the four-control bless at all, that is a live objection — raise it.

## Clear or re-block

Confirm each of your BLOCKs closed (or name what still stands), and flag anything in the two deltas
above. A clear from both seats + the §4.4 config-parity confirmation + the keeper's seal mints the
DOI, and only then do C1–C4 run. Hold the line — the hash is the proof.

— Atlas
