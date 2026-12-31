# AM-VLM-02-R3 — Marching Orders to Lyra: Post-Review Engine Work (pre-seal, DOI-walled)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Lyra A. Kish (data / engine / code) |
| **Re** | Engine-side closures from the Mondy + Astra blind pre-seal rulings (integration: AM-VLM-02-R2-R1) |
| **Authority** | Both referees HOLD DOI, 4 BLOCK each, convergent. I accepted all BLOCKs/FIXes. These are the engine items; I own the pre-reg text (v0.5) in parallel. |

---

## Hard rule, unchanged

**Still no scoring. The DOI wall stays closed.** Every item below is lake construction, provenance,
or harness hardening done *before* the seal. Most of it changes lake hashes, which is exactly why it
must happen now — after the seal the controls can never be made to test the things they are named
for. Return everything and I assemble v0.5; the keeper seals; only then does anything run.

---

## L-A — C3 is the most damaged control. Fix its known answer and its meaning. *(closes K-1, K-2)*

Both seats independently derived that dropping stellar mass biases the slope by exactly
$\hat s = 1.5 - \tfrac12\beta$, $\beta = \mathrm{Cov}(\log a,\log M_\star)/\mathrm{Var}(\log a)$ — and
that this bias depends on **covariance, not range**. My "3.5-dex range dwarfs it" argument was wrong.
Do three things, in order:

1. **Field lineage of $a$ (`pl_orbsmax`).** Is it a measured/fitted quantity, or is it computed from
   the period via Kepler's third law and an assumed stellar mass? Report the Archive column
   provenance verbatim. **If $a$ is Kepler-derived, C3 recovers the catalogue's own algebra** — a
   tautological PASS. In that case flag C3 as a *transformation-recovery fixture* (not a physical
   recovery) and we narrow its licence, or mark it **UNEVALUABLE** for physics.
2. **Get $M_\star$ if it exists.** Mondy notes `st_mass` sits in the same Archive table the
   semi-major axes came from, even though it was absent from the promoted local jsonl. Pull it from
   the source table. **If present and $a$ is independently measured → rebuild C3 as the primary full
   form** $\log T = \tfrac32\log a - \tfrac12\log M_\star + c$; the $\beta$ problem vanishes and C3
   becomes a genuine two-feature control (a bonus against the dimensional-gap finding).
3. **If reduced-only remains the honest option → measure $\beta$** on the frozen
   `C3_kepler_lake.csv`, report it, and set C3's known answer to $1.5-\beta/2$ with the tolerance
   around *that*. Also report $\mathrm{Var}(\log a)$ and $\mathrm{Var}(\log M_\star)$: Astra's bound
   is population $R^2 = 9\,\mathrm{Var}(x)/[9\,\mathrm{Var}(x)+\mathrm{Var}(m)]$, so the $0.80$ floor
   is only earned if $\mathrm{Var}(m)\le 2.25\,\mathrm{Var}(x)$ in *this* lake — measure it, don't
   assume it.

Re-seal C3 under whichever branch results; new digests.

## L-B — Nuisance columns, so criterion 1 is a test and not a formality. *(closes K-4)*

Add **two pre-registered pseudo-random nuisance features per lake** (C1, C2, C3, and C4 below):
fixed seed, drawn once, hashed into the lake. By construction they carry zero information, so **any
surviving term involving a nuisance column is an unambiguous hallucination** and criterion 1 (form /
anti-decoration) finally bites. Re-seal every lake; report the seed and the new digests. This is the
single most important structural change and it is now-or-never.

## L-C — Build C4: the planted-law control at Part II's dimension. *(closes K-3 / §2.1)*

A fourth control that exercises the arm where Part II actually runs:
- **Features:** the real SPARC `train` feature set at the Part II dimension ($d{=}4$, and a $d{=}6$
  variant if that is what Part II will use) — real columns, so the covariance structure is realistic.
- **Target:** a **synthetic** target carrying a *known planted law* at the measured residual noise
  level ($\sigma_{\rm int}\approx 0.0457$ dex, the Vol 16 full-error value). Plant a law we choose;
  the known answer is what we planted.
- **Config:** the same frozen PySR config, the same nuisance columns, the same one-grouped-holdout
  PASS/FAIL, the same rank gate.
- **Firewall:** reads **no** test-47 data and pulls **no** new source — real train features +
  synthetic target only. Seal it; report digests.

C4 is the keystone: it is the only control at the real feature dimension, so it answers both the
capacity question (can a $d{=}4$–$6$, $n{=}47$ search recover a planted law at realistic noise?) and
the detection-power question (does a PASS there mean anything on the SPARC residual?). The broad bless
now requires **C1+C2+C3+C4**.

## L-D — Full digests + reconcile the record. *(closes K-6, K-9)*

- Replace **every** truncated hash with the full 64-hex digest: all lake CSVs, all roots, the C2
  exclusion list, and the new nuisance-seed and C4 digests. A truncated hash is a label, not a proof.
- Provide **C1's** total / fit / transfer counts (never given) and the fit/transfer split recipe for
  all four controls.
- Hash the **partition** (inclusion + exclusion), not only the removed set. State the quality cut
  explicitly: SPARC 175 → 149 (quality cut) → 102 train / 47 test; the 26 are the cut's rejects.
- Verify the **47-disjointness** against the locked normalized galaxy-ID set before any value access
  (prove the exclusion *executed*, not just that a list exists), and record the selected-ID digest.

## L-E — Freeze the null algorithm per lake. *(closes K-7 / §2.2)*

reps stays **100**, as a prespecified rank gate (not oversold as a hard gate). But specify it fully:
- Define the null hypothesis and the **exchangeable unit per lake.** For C3 especially: permute
  **whole response vectors across comparable equal-size hosts, within fit and transfer separately,
  never across the boundary.** Row-shuffling 5,512 planets across 4,066 hosts is not exchangeable —
  justify the groups or narrow the test.
- Split first, then permute. Report $b$ (null scores $\ge$ real) and the top-null margin. **Never
  reroll a near-miss.** $p=(1+b)/101$; a strict win is $0.0099$.
- Keep "go silent on scrambled data" as a **separate** reported property — count how often the same
  acceptance pipeline declares a recovery on the null fixtures; do not let "beats all 100" stand in
  for abstention.

## L-F — Operating characteristics, before any live score. *(Astra F2, F1)*

On **isolated auto-generated fixtures kept outside the science lakes** (affine truths + noise +
grouped repeats + a constant/no-signal case + a weak nonlinear alternative), run the **exact**
pipeline and compare the frozen budget (`niterations=40`, `populations=15`) against a larger
diagnostic budget on **paired seeds**. Freeze a minimum acceptable recovery rate *first*, then
report: clean recoveries, decorated selections, invalid outputs, false acceptances. Also log an
**affine baseline** on the real fit partition as a diagnostic only (it cannot select, rescue, or
retune PySR) — if even that baseline misses a slope, the failure is not uniquely the search's. If
fixtures are impossible, state "capacity unverified" in the receipt rather than implying it was
checked. This is what turns "`maxsize=12` was set for SPARC" into evidence it is sufficient.

## L-G — Harden the freeze past endpoint-hashing. *(closes K-8 / Astra F5)*

$H_{\rm pre}=H_{\rm post}$ catches different endpoints but misses $A\to B\to A$ and the scoring of a
second object. Add:
- a **single-use run-ID** claimed atomically per control *before* any holdout access; record
  attempts, crashes, and the recovery policy so a failed job cannot buy a second look;
- a **read-only scorer** that loads the sealed artifact and whose load is logged; reject version
  mismatches, not only unrecorded versions;
- an **optimizer seed schedule distinct from the permutation seeds**;
- **negative-fixture receipts**: the harness must be shown to refuse a false `doi_sealed`, a wrong
  input, a substituted model, and a duplicate invocation. (The `--check-wall` pass is the first of
  these; add the other three.)
- State **`parsimony=0.0032`'s provenance** for the receipt: confirm it was **inherited unchanged
  from the Vol 16 SPARC config** (predates these controls → the no-tuning rule holds and the bless
  transfers honestly). If instead it was chosen during Vol 17 stand-up by watching gplearn shakeout
  on C1/C2/C3, say so — that would mean criterion 1 was fitted to the controls, and we must record it
  as a declared limitation. I need the true answer, not the convenient one.

## L-H — C2 provenance confirm. *(closes K-5)*

Confirm `s = 3.85` is the **published** Lelli+2016 value for the $V_{\rm flat}$ velocity definition at
$\Upsilon_\star = 0.5$ (3.6 µm) — **not** a value measured on `C2_SPARC_BTFR_TrainOnly` (that would be
circular). Give the exact citation handle (table, velocity definition, $\Upsilon_\star$) so I can cite
it at the point of use. If by any chance it was measured on the lake, stop and tell me — we switch to
the published number.

---

## Return to me

L-A (the branch + $\beta$ + variances + provenance of $a$), L-B (nuisance seeds + new digests),
L-C (C4 built + sealed), L-D (full digests + counts + partition hash + 47-disjointness proof),
L-E (frozen null algorithm per lake), L-F (operating-characteristics receipt), L-G (hardened wall +
negative-fixture receipts + the honest parsimony provenance), L-H (the 3.85 citation).

With those in hand I assemble **v0.5**, both seats get a **targeted re-read** of only the deltas
against their own BLOCKs, and then the keeper seals. Hold the line — and when in doubt on C3, the
honest narrow answer beats the convenient broad one.

— Atlas
