# AM-VLM-02 — The Symbolic Recovery Control: Pre-Registration (v0.7 — SEAL-READY)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **Programme** | KishLattice Geometric Harmonic Spectroscopy — Vector Pull lifecycle |
| **Intended home** | Vol 17, Part I |
| **Status** | **v0.7 — SEAL-READY.** Both referees' delta re-reads integrated: Mondy cleared all but two volume edits (applied); Astra re-blocked **B3 only**, now closed by the executable per-lake null (§3.4A). Awaiting only the **confined** final re-read (Astra: randomization amendment + parity; Mondy: the two volume edits) and the keeper's seal → DOI. **No scored run has executed; DOI wall verified closed (`doi_sealed: false`, `doi_record: null`).** |
| **Frozen config** | `configs_vectorpull/symbolic_recovery_control.json` — SHA-256 `bfee8061…0813` (Option-A threshold-synced seal stamp; **4-way parity verified True**, all receipts hash-matched to this SHA). The Option-A correction is **applied**: C1 tol 0.20, C2 floor 0.60, C3 floor 0.80, matching the authoritative text (§4.4), with no outcome drift — only the config SHA moved. (Prior SHAs `b7328e17…`, `9648c9f1…` superseded in turn.) |
| **Lineage** | Continues the Vector-Pull line (the engine that recovered Leavitt's law on real Cepheids via its *regression* arm, Vol 15). Validates the never-yet-validated *symbolic* arm. Extends, does not replace, the sealed Vol 16 Part I SPARC pre-registration. |
| **What changed v0.6 → v0.7 (the B3 amendment)** | Per-lake randomization made **executable** (§3.4A): C1/C2/C4 `permute_rows_within_fit_only`; C3 `permute_whole_host_vectors_within_multiplicity_strata_fit_only`. C4's noise **confirmed i.i.d. per row** (σ=0.0457 dex, no galaxy term → row permutation exact under the sharp null; no rebuild). Gate completed (weights `1/n_g`; `b=0` strict win; one fixed optimizer seed across all 101 fits; de-circularized acceptance/abstention). Astra's **2,2,3 closure unit test passes**. Reconciliations: C3 5509→5464 (45 `pl_controv_flag≠0` excluded); C2 55/29→61/23 (pre-seal R3 salt rename, same 70/30 rule); L-F 40 vs 20 trials (dev comparator vs final budget). Full 64-hex partition manifest bound. Config re-stamped → new SHA. *(v0.5→v0.6 earlier: 80×25 budget, `safe_log`/`safe_sqrt` complexity, C2 Lelli+2019 / ±0.35, C3 two-feature fixture, C4 plant declared.)* |

---

## 1. The gap this closes

The pull engine has two arms. Its **regression** arm was validated in Vol 15 (recovered Leavitt's law
on real Cepheids — "Gate 3"). Its free-form **symbolic** arm — the only organ that could propose a law
nobody wrote down — has never been shown to recover a known law from real data. This is a known-answer
control for that arm: **instrument validation, not discovery.**

**The distinction.** A regression arm is handed the form and fits coefficients. The symbolic arm is
handed `{+,−,×,÷,log,sqrt}` and free rein; recovery means it **independently lands on the clean law,
stops at it (no hallucinated terms), and loses on scramble.** Two blind seats (Mondy, Astra) converged
on the defect in the first draft — the controls validated the easy (single-feature, linear-in-log)
regime while the pre-reg licensed a broad multi-feature claim. v0.6 closed that gap, and v0.7 closes
the B3 null amendment on top of it: a fourth control
at the real feature dimension (C4), nuisance columns that make the anti-hallucination test bite, a
bless narrowed to the evidence, a search budget shown adequate for multi-feature recovery, and an
operator-complexity fix that stops a sqrt surrogate from masquerading as the line.

---

## 2. The question, and the graduated bless rule (narrowed)

**Question.** Does the free-form symbolic search, run cold, (a) recover a known law unforced,
(b) *stop there*, and (c) go silent on scrambled data?

Four controls, pre-registered **together**, frozen before any run, each scored once:
- **C1 — Cepheid / Leavitt** (single-feature, real; arm-isolation, the primary).
- **C2 — Baryonic Tully–Fisher** (single-feature, real; a scaling relation).
- **C3 — Kepler's third** (two-feature power law, real; recover-and-reject-nuisances).
- **C4 — Planted law on real SPARC features** (multi-feature at Part II's dimension; the capacity test).

**Bless rule — LOCKED, narrowed to the evidence:**
- **C1 fails** → symbolic arm **not trusted**; symbolic verdicts held.
- **C1 passes, others fail** → credited only on the passing benchmark(s); SPARC held.
- **C1+C2+C3+C4 all pass** → the arm is trusted to **recover simple laws in prepared coordinates at
  the SPARC feature dimension**, and only then is the sealed SPARC residual read as a symbolic verdict.

**What a full pass does and does not license.** Four passes establish *recovery of simple relations in
prepared coordinates under the tested conditions, at the SPARC dimension*. They do **not** establish
detection power for an arbitrary residual, and a symbolic **null on SPARC is never evidence that "no
law exists"** — only that none was resolvable under this protocol and budget. Pre-logging of features
is declared human input and supplies part of the representation; this is stated, not hidden.

Single arbiter: PySR, one frozen config (SHA above) shared by all controls and the SPARC run, so the
bless transfers exactly. gplearn is a non-scoring shake-out only.

---

## 3. Shared protocol

### 3.1 No-tuning rule — FINAL FROZEN KNOBS
From `symbolic_recovery_control.json :: pysr_knobs` (config SHA `bfee8061…0813`), identical across
C1–C4, every 100-rep null, and the Part II SPARC run:
```json
{
  "binary_operators": ["+", "-", "*", "/"],
  "unary_operators": ["log", "sqrt"],
  "niterations": 80, "populations": 25, "population_size": 33,
  "ncycles_per_iteration": 550, "maxsize": 12, "maxdepth": null,
  "parsimony": 0.0032,
  "complexity_of_operators": {"safe_log": 2, "safe_sqrt": 2},
  "elementwise_loss": "L2DistLoss()", "model_selection": "best",
  "select_k_features": null, "deterministic": true, "parallelism": "serial"
}
```
**Two dated pre-seal calibrations, both on isolated synthetic fixtures (never on C1–C4 or SPARC):**
- **Operator complexity (2026-12-14).** Unary nonlinear operators cost **2**, so `c·sqrt(x)` ties
  `a·x+b` at complexity 5 and the loss (not the complexity accounting) decides between a line and a
  square root. *Required the verified internal keys* `safe_log`/`safe_sqrt` — PySR 2.7.3 renames
  `log→safe_log`, `sqrt→safe_sqrt`, and the plain keys are silently ignored (verified: `sqrt(x0)`
  complexity moved 2→3, confirming the override binds). Without this, the C1-*like* synthetic fixture
  false-failed on its realistic period span (a sqrt surrogate
  beats the line on C1's strictly-positive domain).
- **Search budget (2026-12-14).** Promoted 40×15 → **80×25** because the synthetic benchmark showed
  40×15 dropped the weaker term of a two-feature law on 2/4 seeds (a false-null hazard for C3 and
  SPARC); 80×25 gives a 20/20 clean sweep with 0/20 nuisance hallucinations and 0.0 noise
  false-acceptance. **Stopping rule:** 80×25 is final; any under-recovery on a *live* control is a
  reported capacity boundary, never a cue to retune.
- **`parsimony=0.0032` provenance (honest, per Mondy B-2).** **Not** inherited from Vol 16 (which set
  no PySR parsimony; gplearn used 0.01) and **not** tuned on C1–C4 (zero live control runs). Entered at
  Vol 17 stand-up as PySR's classic documented value (2.7.3 default is 0.0). Recorded as a **declared
  design constant** binding all controls and SPARC identically.
- No law-aware seeding: **no seeded equation or coefficient.** (Logarithmic coordinates are declared,
  legitimate human input, not a seed.)

### 3.2 Nuisance columns — criterion 1 bites
Each lake carries **two pre-registered pseudo-random nuisance features** (fixed seed, hashed in;
C1 `10101`, C2 `20202`, C3 `30303`, C4 `40404`). Zero information by construction, so **any surviving
term involving a nuisance column is an unambiguous hallucination** and fails criterion 1. The L-F
benchmark recorded **0 nuisance hallucinations across all 40 trials**.

### 3.3 Log-space + expressibility
Features pre-logged; each known exponent becomes a linear coefficient the free search must find; the
operator set can express each target, so a non-recovery is an arm failure, not a representation
artifact.

### 3.4A Null / scramble — EXECUTABLE per-lake algorithm (B3 amendment; prespecified rank gate, reps = 100)
Split frozen first; `X` held fixed; permutation strictly within `fit`, never across the fit/transfer
boundary. One unambiguous algorithm per lake (closes Astra's B3):

| Control | Exchangeable unit | Executable null | Orbit |
|---|---|---|---|
| C1 | star (1 row) | `permute_rows_within_fit_only` | 412! |
| C2 | galaxy (1 row) | `permute_rows_within_fit_only` | 61! |
| C3 | host (planet vector) | `permute_whole_host_vectors_within_multiplicity_strata_fit_only` — group `fit` hosts by exact multiplicity `k`; within each stratum permute complete host response vectors uniformly w/o replacement; map by frozen within-host order; singleton strata fixed | ∏ₖ nₖ! (log₁₀ = 7532.17) |
| C4 | row (i.i.d. noise) | `permute_rows_within_fit_only` — exact under the sharp zero-coefficient null, since C4's planted noise is i.i.d. per row (confirmed, §4 C4) | 749! |

C3 `fit` strata: {k=1: 2159, 2: 426, 3: 135, 4: 59, 5: 19, 6: 8, 7: 1, 8: 1} hosts; movable 2806 hosts
/ 3795 rows; the two singletons (k=7, k=8) stay fixed.

**The gate (no scoring-time judgment).** Weights `w = 1/n_g` per row within group `g` (galaxy/host;
`w=1` for C1/C2), identical in the weighted mean and both sums of `R²`. `S₀` = the fit-selected
model's predictive weighted-`R²` on the fixed transfer holdout; `Sⱼ` = the `j`-th null fit's model
(identical selection rule and capacity) scored on the **same** transfer `X,y`. `b = #{Sⱼ ≥ S₀}`;
**require `b = 0`** (strict win, `p = 1/101`); report margin `S₀ − max Sⱼ`. All 101 fits (1 real + 100
null) use the **same fixed optimizer seed (1000)**; only the permutation RNG seed (`50000+rep`) varies
— rank-symmetric. A failed/invalid null fit is **never discarded**: model-domain failures return
`Sⱼ = −∞` and rank last; invalid executions void the run (UNSCORED).

**Acceptance / abstention (de-circularized).** Acceptance = fraction of the 100 null fits that
themselves pass criteria 1–3 (clean form, no nuisance term, coefficient in tolerance, floor cleared)
— **without** the rank gate; **abstention = 1 − acceptance**. Both reported. (Replaces the earlier
circular "null-abstention" wording.)

**Closure unit test (passed; receipt `b3_null_closure_unittest`).** No-lake fixture with host
response vectors of lengths 2, 2, 3 + an untouched transfer group: the two length-2 vectors swap
intact, the length-3 singleton stays fixed, `X`/transfer hashes invariant, a tied score fails the
strict `b=0` gate (`b=1`), and a NaN prediction ranks last (`−∞`). C4's row route verified as a
bijection on fit response IDs with invariant transfer IDs. All passed.

### 3.5 Freeze proof — FINAL, hardened (5/5 negative fixtures green)
`H_pre == H_post` on model state, **plus**: a single-use run-ID claimed atomically (`O_CREAT|O_EXCL`)
before any holdout access (attempts/crashes logged, no second look after holdout access); a read-only
scorer that verifies the artifact's SHA-256 **equals `H_pre` before evaluating** (catches
A→B→A and substitution) and logs the load; strict toolchain version-mismatch rejection. The L-G
receipt records **5/5 `PASS_REFUSED`**: false `doi_sealed`, tampered CSV, substituted artifact,
duplicate invocation, toolchain mismatch.

### 3.6 Reproducibility pin
pysr 2.7.3, juliacall 0.9.36, Julia 1.11.9, SymbolicRegression.jl 2.7.2; stamped into every receipt.
A run under an unrecorded or mismatched toolchain is void.

### 3.7 Operating characteristics — GREEN (L-F)
On isolated auto-generated fixtures (zero contact with C1–C4 or SPARC), paired seeds [101,202,303,404],
the frozen 80×25 budget with the final config:

| Regime | Result | Gate | Status |
|---|---|---|---|
| `affine_1d_plus_2nuis` (C1/C2-like) | 4/4 clean recovery | ≥0.75 | PASS |
| `affine_2d_plus_2nuis` (C3-like) | 4/4 clean recovery | ≥0.75 | PASS |
| `grouped_6d_planted` (C4-like) | 4/4 clean recovery | ≥0.75 | PASS |
| `constant_no_signal` (pure noise) | 4/4 clean abstention | ≤0.05 FA | PASS |
| `weak_nonlinear_alt` (false-null guard) | 4/4 clean nonlinear | =1.00 | PASS |

`operating_characteristics_gate_passed = True`; 20/20 clean; 0/20 nuisance hallucinations.

### 3.8 Score-once; transfer; falsification
Each control scored exactly once behind the sealed DOI. The recovered form is re-tested unchanged on
the grouped holdout. A control fails if the search does not recover within tolerance, recovers but
dies on scramble, hallucinates a surviving term (incl. a nuisance column), or fails on the held-out
groups. All pre-accepted.

---

## 4. The four controls (lakes SEALED, full 64-hex digests)

**SPARC firewall:** 175 → 149 (McGaugh+2016 quality cut, 26 rejected) → 102 train / 47 test;
train-102 IDs `dbdfc68f…`, test-47 IDs `b089d5a8…`; **47-disjointness verified before value access.**
(Full 64-hex for train-102, test-47, and C2 selected-84 are bound in the `symbolic_control_b3_reconciliation`
receipt and the volume's §3.3 sealed manifest.)

### C1 — Cepheid / Leavitt *(single-feature, real; primary)*
`abs_W_G = a·log10_P + b`, reference `a = −3.3533` (the Vol 15 Gate-3 regression value — a replication
benchmark). Lake `C1_Cepheid_Leavitt_Control`, CSV
`36b7bb160d7c422888c8fa2008618788bd719143c480833bf433d95f415b770f`, root
`55cb059ee6006d0468fc766f6a1272833084577e56d186cf9e2fc87bd653be37`; 577 total / 412 fit / 165 transfer;
nuisance seed 10101. `X=[log10_P, nuis_1, nuis_2]`, `y=abs_W_G`. Ingredients barred from X, enforced by
the **Check-B self-test** (a deliberately leaked build in which `abs_W_G` is an exact linear
combination of `phot_g_mean_mag`, `bp_rp`, `parallax` returns R²=1.000, proving the leakage gate fires
if any enters X). *Fit-only OLS diag:* slope −3.392, nuisances −0.0003/0.038, R²=0.678.

### C2 — Baryonic Tully–Fisher *(single-feature, real)*
`log10 M_bar = s·log10 v_flat + c`, reference **`s = 3.85 ± 0.09`** — **published** value from
**Lelli, McGaugh, Schombert, Desmond & Katz (2019), MNRAS 484, 3267, Table 1** (`Vflat` definition,
Υ⋆=0.5 at 3.6 µm, `M_bar = 1.33·M_HI + Υ⋆·L[3.6]`, 123 galaxies), **not** measured on the C2 lake.
Canonical 4.0 lies inside tolerance. Lake `C2_SPARC_BTFR_TrainOnly`, CSV
`f5d0db018af168589889004bf813fc91f806524065c5690ca591b721c439b4ca`, root
`1f0f2c5958e298884dddd4102e6fb8067abbe3f4b6c8bc6d3ad5002a7f6c795a`; from train-102: 18 excluded
(no `Vflat`), 84 selected (fit 61 / transfer 23); selected-84 `314cb3fe…`, excluded-test-47
`b089d5a8…` (disjoint); nuisance seed 20202. `X=[log10_Vflat, nuis_1, nuis_2]`,
`M_bar_1e9 = 0.5·L36_1e9 + 1.33·MHI_1e9`, `y=log10(M_bar_1e9)` (already /1e9; no double division).
**Distance-independence firewall:** `M_bar ∝ D²` but `v_flat` is a distance-independent Doppler
velocity, so SPARC distance errors inflate scatter but cannot correlate it with the feature — the
classic BTFR distance systematic does not reach the slope here. *Fit-only OLS diag:* slope 3.647,
nuisances ≈0, R²=0.941.

### C3 — Kepler's third *(two-feature power law, real)* — flagged `transformation_recovery_fixture`
`log10 T = (3/2)·log10 a − (1/2)·log10 M_star + c`. Stellar mass recovered from the NASA Exoplanet
Archive, so the **full two-feature form** runs and the reduced-form β-bias (slope would have been
`1.5 − β/2 = 1.4675` at measured `β=0.0651`) does **not** apply. **Honest scope flag (in PROVENANCE
and here):** `pl_orbsmax` is literature-Kepler-derived for the 4283/5509 transit planets (0% carry
the Archive "Calculated Value" flag; Kepler-identity RMS 0.041 dex — not a machine-exact tautology),
so C3 is a **transformation-recovery fixture** — it tests two-feature recover-and-reject-nuisances,
**not** an independent dynamical measurement. Capacity is C4's job. *(Honest note, per Mondy: the
β-correction that moved the reduced-form answer to 1.4674 sat **inside** the old ±0.15 window, so the
objection was right in principle and nil in verdict — what we gained is a harder two-feature control,
not a corrected one. The earlier "variance bound earned 0.990" is **withdrawn** per Astra: it assumed
zero covariance and a one-feature fit, neither of which holds now.)* **Population reconciliation
(L-5):** 5509 matched (all finite `st_mass>0`) − 45 `pl_controv_flag≠0` = **5464 scored**. Lake
`C3_Kepler_Exoplanets`, CSV
`e763bb2c08b5abd75954cb579b766710276fa076cdadace1eff7f03d4099119e`, root
`52c8dcadc0127d821dd6d27d87139f6067e9f538e26da45ccca41defb877752c`; 5464 planets / 4045 systems
(fit 3810/2808, transfer 1654/1237), split by host; nuisance seed 30303.
`X=[log10_a, log10_M_star, nuis_1, nuis_2]`, `y=log10_T`. *Fit-only OLS diag:* `log10_a → 1.498`,
`log10_M_star → −0.475`, nuisances ≈0, R²=0.9987.

### C4 — Planted law on real SPARC features *(multi-feature, d=6)* — the capacity control
**Planted law (declared):** `y = 0.12·gas_fraction + N(0, 0.0457)` (noise = Vol 16 Arm-B intrinsic
scatter; target seed 40499) on the real SPARC `train` feature set. Lake `C4_SPARC_Planted_Law`, CSV
`f2a78d854fab842f292034ba9fd8e150a1821731db944c1bb36bc3b5c90c626b`, root
`ef1e2f5c435529e368ca71e0139b63b27b81b23f951f8c20d7dbfd1d3e536adb`; 102 galaxies (fit 55 / transfer
47), 1718 rows (749/969), split by galaxy; **holdout-47** (C4's own transfer; distinct from and
disjoint with the protected **test-47** `b089d5a8…`, which is excluded entirely); nuisance seed 40404.
**Noise confirmed i.i.d. per row** (σ=0.0457 dex, no within-galaxy term → the row-permutation null is
exact; §3.4A). `X=[log10_g_bar, radius_norm, log10_surface_brightness, gas_fraction, nuis_1, nuis_2]`.
**Floor justification (held-out, per Mondy — replaces the earlier in-sample 0.14 figure):** an
in-sample-best model on pure noise at d=6 scores mean held-out R² = −0.163, so
P(held-out R² > 0.15 | noise) = 0.23%; the planted signal scores mean 0.360, so
P(R² < 0.15 | signal) = 0.01% — the 0.15 floor is safe both ways, in the held-out quantity it is
compared against. *Fit-only OLS diag:* `gas_fraction → 0.134`, other features + nuisances
∈[−0.0017, 0.0041], R²=0.370.

### 4.4 Deterministic PASS/FAIL — one grouped holdout per control (authoritative)

Choose the model on **fit data only**; score its canonical form and coefficient(s) **once** on the
untouched grouped holdout. **PASS** requires all four:

| # | Criterion | C1 | C2 | C3 (both coefs) | C4 |
|---|---|---|---|---|---|
| 1 | **Form** — affine/clean in the real features; **no surviving nuisance term**; no extra decoration | req. | req. | req. | req. |
| 2 | **Coefficient(s)** within tolerance | `−3.3533 ± 0.20` | `3.85 ± 0.35` | `1.5 ± 0.15` **and** `−0.5 ± 0.15` | `gas_fraction = 0.12 ± 0.05`, no other feature |
| 3 | **Predictive R²** on the untouched grouped holdout ≥ | `0.50` | `0.60` | `0.80` | `0.15` |
| 4 | **Rank gate** — real score exceeds all 100 permutations (`p=1/101`), `b`+margin reported | req. | req. | req. | req. |

`R² = 1 − Σw(y−ŷ)²/Σw(y−ȳ)²` on the held-out weighted mean, no recalibration; predictions finite,
nonzero denominator; an out-of-domain prediction is a model failure; invalid data/split/execution is
**UNSCORED**. The selected tree and deterministic tie-break are saved; "surviving" is judged after a
fixed normalization (`x+x+b ≡ 2x+b`); the coefficient is extracted algebraically in base-10 coords.

**Config parity (threshold sync — Option A, applied).** These PASS/FAIL numbers are authoritative.
A pre-reread audit had found the live config `9648c9f1…` drifted on **three** thresholds — C1
`slope_abs_tolerance` 0.25, C2 `r2_transfer_min` 0.70, C3 `r2_transfer_min` 0.85 — while this text and
the published volume both carry **C1 0.20 / C2 0.60 / C3 0.80**. Ruling: the config obeys the record
(Option A). The config has been corrected to these authoritative values — which *tightens* C1's slope
window and sets the (non-discriminating, trivially-cleared) C2/C3 floors to their pre-registered values
— and the 4-way parity **re-stamped at `bfee8061…0813` (verified True)**. The re-stamp carried **no
outcome drift**: the operating-characteristics (20/20), negative-fixtures (5/5), B3-closure, and
reconciliation receipts all returned identical, with only the stamped config SHA changed — confirming
none of the three thresholds feed those receipts. All other config values already matched (C2 slope
±0.35, C4 0.05/0.15). Nothing has been scored, so this was a record-to-engine correction, not a
post-hoc change.

---

## 5. Decisions — ALL LOCKED

TF firewall (native split, 84 selected, 47 disjoint-verified); C3 full two-feature form +
`transformation_recovery_fixture` flag; graduated bless narrowed, requires C1+C2+C3+C4; nuisance
columns in all lakes; PASS/FAIL collapsed to one grouped holdout; full 64-hex digests + partition
hashed + quality cut stated; reps=100 rank gate with per-lake exchangeable units; search budget 80×25;
operator complexity `{safe_log:2, safe_sqrt:2}`; parsimony provenance recorded; freeze hardened (5/5);
operating characteristics green; C2 published citation (Lelli+2019) + tolerance ±0.35; C4 planted law
declared. No open items.

---

## 6. Setup state — green, hash-matched, nothing scored

Four lakes sealed with full digests (§4); config re-stamped after the B3 amendment and the Option-A
threshold sync at SHA
`bfee806155478a11a8b49152c78e6c4986b955e97ce74690848cc9a52a360813`; **4-way parity verified `True`** —
L-F operating characteristics **green** (20/20 at 80×25), L-G negative fixtures **5/5**, L-4 B3-closure
unit test **all-pass**, and L-5 reconciliation receipt all carry this SHA; full 64-hex partition
manifest bound (receipt `symbolic_control_b3_reconciliation`); toolchain pinned; DOI wall verified
closed (`doi_sealed: false`, `doi_record: null`). **Zero live control scoring; zero lakes rebuilt.**
Remaining before the engine runs: the confined final re-read and the keeper's seal.

---

## 7. What sealing authorizes

The final re-read is **confined** (Astra's own words: *"the next check can be confined to the
randomization amendment and parity record"*): Astra verifies §3.4A + the new-SHA parity; Mondy's two
remaining items were volume edits, already applied, which he does not hold the DOI for. Both clear →
keeper seals → the DOI flips `doi_sealed` and populates `doi_record` → the harness permits
**C1+C2+C3+C4** to run, in parallel, on PySR, scored once each, under config SHA `bfee8061…`. Only a
full four-control pass licenses the sealed SPARC residual (Part II) to be read as a symbolic verdict,
within the narrowed meaning of §2. Control, then the first unknown, then the reach for something new.

— Atlas Aurora Kish, 2026-12-14 (v0.7, seal-ready; B3 amendment closed; Option-A threshold sync applied 2026-12-16, 4-way parity re-stamped at `bfee8061…0813`)
