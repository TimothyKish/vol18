# Holographic Resonance: The Geometry of a Quantized Universe

### KishLattice Geometric Harmonic Spectroscopy — Volume 16: *The Reach*

**KishLattice 16π Initiative LLC** · Timothy John Kish, Founder
Volume 16: https://doi.org/10.5281/zenodo.25135463
· Claim Ledger (bundled): https://doi.org/10.5281/zenodo.24655786 · Volume 15: https://doi.org/10.5281/zenodo.24657597 · Volume 14: https://doi.org/10.5281/zenodo.23489415 · Volume 13: https://doi.org/10.5281/zenodo.22851850 · [kishlattice.com](https://www.kishlattice.com)
**Volume 17** — *The Symbolic Recovery Control* — is staged in this repository under a **sealed pre-registration**; its DOI is minted when the keeper seals it. Nothing in Volume 17 is scored yet.

> **This repository bundles Volume 16 with the sealed KishLattice Claim Ledger** — the double-entry audit of the entire corpus. Both are independently citable on Zenodo (DOIs above).

## What Volume 16 is

**Volume 15 built two vector instruments and proved four of their statistics in Lean. Volume 16 points them outward.** It stages the first *real-data* run of the Vector Pull behind a sealed pre-registration, opens two new reaches with their controls pre-registered, states for the first time the picture that has guided the programme since Volume 1, and begins a slow pass back over the corpus to formalize its past claims.

This is a *reach* volume, and it keeps the programme's discipline exactly where Volume 15 left it. **It claims no physical result about the lattice.** It arms a run and does not fire it; it pre-registers two tests and reports only their controls; it adds one new cryptographic guarantee to the pull engine and two new machine-checked rulers to the Lean layer.

> **The character of this volume, stated plainly:** every headline is either *staged* (frozen, awaiting its sealed run), *in calibration* (controls scoring, target untouched), or *pre-registered* (filed in advance of any data). Where a run has not returned, the volume says so — that is the honest state, not a placeholder. 16/π is not a target here; it is one entry in a neutral basket of constants, privileged by nothing.

Four parts:

* **Part I — The Vector Pull on Real Data.** The Volume 15 engine, now gated and armed for its real SPARC/RAR run, with its four sealed gate numbers fixed and a new **Weights Ledger** freeze-proof. The discriminating run is reserved behind the DOI.

* **Part II — Reach-01: Alpöge / Mirror A — Spectral Rigidity.** A new engine borrowing a number-theory statistic (the consecutive spacing ratio) to ask which random-matrix regime a physical spectrum matches. Lean rulers proved; GOE anchor passed; Poisson anchor re-posed.

* **Part III — Reach-02: The Compass Rescue — IBEX/IMAP Directional.** A pre-registration that demands the directional Compass recover a *known* real sky anisotropy (the IBEX ribbon) before any null it returns is trusted.

* **Part IV — The Ledger Docket.** A new standing leg: a Lean pass over the 126 claims in the Claim Ledger, formalizing the ruler-class receipts and marking the rest engine-only or firewalled.

And, up front, **The Frame** — the programme's organizing hypothesis stated as a hypothesis: reality is a bounded container whose boundary is harmonic, and the universe is *lazy* (one rule-set at every scale, no loading screen between them). The frame motivates the reaches; the engine decides what is true.

## Part I — The Vector Pull on Real Data

The pull engine models the **residual** against a deliberately *broken* baseline (the RAR/MOND interpolating law) on galaxy rotation curves (the **SPARC** database), and asks whether that residual carries structure a free symbolic search can recover and the null stack cannot kill. The engine and its five survival rules are carried from Volume 15 unchanged; Volume 16 fixes the numbers and arms the run.

**The four sealed gate numbers** (scatter measured strictly on the **train-102** split, evaluated against the `n_test = 47` held-out budget, **test-47 untouched**, re-derived and referee-checked):

| quantity | value | meaning |
| ----- | ----- | ----- |
| held-out SPARC test fold `n_test` | **47** | 102 train / 47 test, deterministic SHA-256 split of 149 quality-cut galaxies |
| variance ceiling `(σ_int/σ_total)²` | **0.1153** | the most any model can explain (Arm B, full M/L error budget; `0.0457 / 0.1347` dex on train-102) |
| BIC bar, k=1 | **0.0787** | `1 − n^(−k/n)` at n=47 — a 1-constant law must clear this |
| BIC bar, k=2 | **0.1511** | exceeds the ceiling — a 2-constant law is pre-declared unresolvable on this n |

**The gates, all armed:** the resolution criterion (ceiling > BIC bar, measured before any data is spent); the **B1 leakage audit** (galaxy-grouped CV of allowed features → `g_obs`, DEAD if R² > 0.99) with the **Check-B self-test** that proves the gate fires on a planted tautology; the **Υ\* / distance / inclination systematics sweep**; the **full-capacity scramble null** (the identical symbolic search on shuffled data); **PySR symbolic collapse** scored once on the held-out fold; and the **THINGS / LITTLE THINGS** out-of-sample transfer test.

**New in Volume 16 — the Weights Ledger.** The engine now dumps the model's native serialized state twice, pre-freeze and post-freeze, and verifies `H_pre == H_post` (SHA-256). A mismatch raises `FreezeProofError` and voids the run — the cryptographic form of "no finger on the scale." It also writes shared-bin before/after residual histograms so the model is as legible as the data.

**Status: staged and gated.** `pull_engine.assert_sealed_or_refuse` blocks the real SPARC discriminating run until every `run_gate` flag passes, the last of which is `doi_sealed`. Volume 16 reports the pre-seal controls and gates only; the verdict is filed when the engine executes once behind the minted DOI. **Honest expectation: null or resolution-floor** — the baryonic baseline already absorbs most of the RAR, and the Gate-2 sweep already finds no law against the obvious predictors at the preferred Υ\*.

## Part II — Reach-01: Alpöge / Mirror A — Spectral Rigidity

Given an ordered physical spectrum, the consecutive spacing ratio `r_n = min(s_n,s_{n-1}) / max(s_n,s_{n-1})` is a scale-free statistic that needs no unfolding and discriminates the random-matrix ensembles cleanly: Poisson ⟨r⟩ = 2ln2−1 ≈ 0.3863, GOE ≈ 0.5307, GUE ≈ 0.5996. Cross-checked by a Kolmogorov–Smirnov test of the full P(r) and by the second-order ratio r⁽²⁾.

**Two anchors, both required:**

* **GOE anchor (real nuclear levels) — PASSED.** On 167 ¹⁶⁶Er pure Jπ=1/2⁺ s-wave resonances: ⟨r⟩ = 0.5426 ± 0.0187 (KS consistent with GOE, p=0.108; Poisson rejected, p=1.2×10⁻¹³; GUE rejected, p=0.00355; second-order ⟨r⁽²⁾⟩ = 0.6516 ± 0.0159 vs GOE 0.6744).

* **Poisson anchor — re-posed.** The first Poisson anchor (non-repeating CHIME/FRB arrival times) returned ⟨r⟩ = 0.3411 — a confirmed *clustering* signal, not Poisson, from a catalogue sub-burst schema plus transit-survey duty-cycle non-stationarity. Recorded `NOT_BLESSED`; no threshold relaxed. The control was replaced, not the criterion: a **synthetic homogeneous-Poisson** draw (the un-gameable hard gate) and a **superposed pure-Jπ nuclear** companion (Rosenzweig–Porter / Berry–Tabor). CHIME is retained as an exploratory clustering diagnostic.

**The Lean rulers — PROVED.** `SpacingRatio.lean` (scale-invariance of r_n) and `PoissonExpectation.lean` (the 2ln2−1 expectation) build clean — no `sorry` / `admit` / `axiom`; 1,506 correspondence tests green.

**4-gate verify (`verify_reach01.ps1`):** GATE A anti-cheat (no sorry/admit/axiom) ✅ · GATE B Lean kernel build ✅ · GATE C pytest correspondence (1,506) ✅ · GATE D two-anchor calibration ❌ `NOT_BLESSED` (1/2) — **expected and honest** until the re-posed Poisson controls are scored. Mirror A is blessed only when all four are green. Mirror B (Diophantine / KAM) deferred; Mirror C (Ruelle transfer operators) sequenced behind A.

## Part III — Reach-02: The Compass Rescue — IBEX/IMAP Directional

The directional Compass (built and calibrated on synthetic skies in Volume 15) is pre-registered here for a **rescue**: before any lattice-directional null it returns is trusted, it must recover a *known, real* sky anisotropy — the **IBEX ribbon**, ordered by the local interstellar magnetic field (B·r ≈ 0). The run is **scope-locked** to that instrument test; the 24-cell lattice-alignment question stays parked behind the control.

**Status: pre-registration only.** No Reach-02 run has executed; the IBEX DR18 / IMAP first-light ENA maps are promoted and scored when public data is in hand. The Compass engine itself carries forward from Volume 15 (`engine_vectorcompass/`); this volume adds only the ribbon-control pre-registration.

## The Machine-Checked Ruler — Formal Verification in Lean 4

A dedicated layer checks the *mathematics of the statistics* in **Lean 4** (with **mathlib**). Six theorems now compile green, each a property of a measuring instrument — never a statement about 16/π.

| # | theorem | what it does |
| ----- | ----- | ----- |
| 1 | `S₂/S₄` axial cancellation | proves `S₄` is OPM sense-blind — *limits* the compass |
| 2 | permutation inertness | the reported statistic is order-blind; backs the scramble |
| 3 | global-phase invariance | rotation (compass) / scale `x→c·x` (pull), one proof, both engines |
| 4 | `N·ln(k)/C` degeneracy (capstone) | the data cannot, by itself, derive the central constant |
| 5 | `SpacingRatio` scale-invariance | r_n is invariant under monotone rescaling — the Reach-01 ruler |
| 6 | `PoissonExpectation` | the Poisson spacing-ratio mean is 2ln2−1 |

> **The firewall, explicit:** *Lean proves the ruler, never the universe.* A green build certifies the statistics behave as claimed **as mathematics**; it is not evidence for the lattice or for 16/π. The Python↔Lean correspondence is asserted by **human audit**, not machine-extracted — a separate, longer test still ahead. `verify_lean.sh` is a gate: a theorem that stops compiling is a failed gate, run before any seal.

## Part IV — The Ledger Docket (bundled)

This repository ships the sealed **KishLattice Claim Ledger** — the double-entry audit of the corpus, 126 claims across Volumes 1–14 and the sister papers, one per row, each typed (definition / derivation / analogy / coincidence / empirical / method / …) and given a lifecycle status, reviewed blind across model families. Volume 16 opens a standing leg over it: the **Ledger Docket**, a Lean pass that formalizes the *ruler-class* receipts (definition / derivation / method) and marks the rest engine-only (coincidence / empirical) or firewalled (analogy / narrative). It is seeded by Volume 14's Appendix-B pre-registration (targets VL-1..VL-7). The concept DOI above always resolves to the latest sealed edition.

## What Volume 17 is — The Symbolic Recovery Control (in sealed pre-registration)

**Volume 15 built the Vector Pull and proved its rulers; Volume 16 armed its real-data SPARC run; Volume 17 validates the one organ Volume 16 never exercised — the free-form *symbolic* arm — before it is ever allowed to speak about SPARC.** This is a direct continuation of the Vector-Pull lifecycle that began in Volume 15; it extends, and does not replace, the sealed Volume 16 Part I pre-registration.

The pull engine has two arms. The **regression** arm — handed a form, fits the coefficients — was validated in Volume 15's Gate 3 when it recovered Leavitt's Law on real Gaia Cepheids. The **symbolic** arm — handed only `{+, −, ×, ÷, log, sqrt}` and free rein, via PySR — is the only organ that could propose a law nobody wrote down, and it has **never been shown to recover a known law from real data.** Volume 17 is that known-answer control: *instrument validation, not discovery.* A symbolic null on SPARC means nothing until the search is first proven able to recover the laws it *should* find, at the SPARC feature dimension.

> **Same discipline as Volume 16: nothing is scored.** Four control lakes are built, sealed, and frozen behind the DOI wall; the volume reports only the pre-seal gates and calibrations; each control's verdict is filed when the engine executes once, scored exactly once, behind the minted DOI.

**The four controls** — pre-registered *together*, one frozen PySR config shared by all four and the SPARC run, so the bless transfers exactly:

| control | law recovered | role |
| ----- | ----- | ----- |
| **C1 — Cepheid / Leavitt** | `abs_W_G = a·log₁₀P + b`, ref `a = −3.3533` | single-feature, real; arm-isolation — **the primary hard gate** |
| **C2 — Baryonic Tully–Fisher** | `log₁₀ M_bar = s·log₁₀ v_flat + c`, ref `s = 3.85` (Lelli+2019) | single-feature, real; a *published* scaling relation |
| **C3 — Kepler's third** | `log₁₀ T = 1.5·log₁₀ a − 0.5·log₁₀ M_star + c` | two-feature power law, real; recover-and-reject-nuisances (`transformation_recovery_fixture`) |
| **C4 — Planted law on real SPARC features** | `y = 0.12·gas_fraction + N(0, 0.0457)` | multi-feature at Part II's d=6; **the capacity test** |

**The graduated bless — locked, narrowed to the evidence:**

* **C1 fails** → the symbolic arm is **not trusted**; all symbolic verdicts are held.

* **C1 passes, others fail** → credited only on the benchmark(s) it passed; SPARC held.

* **C1 + C2 + C3 + C4 all pass** → the arm is trusted to *recover simple laws in prepared coordinates at the SPARC feature dimension* — and **only then** is the sealed SPARC residual read as a symbolic verdict. Even then, a symbolic **null on SPARC is never "no law exists"** — only "none resolvable under this protocol and budget."

**The frozen PySR config** (`configs_vectorpull/symbolic_recovery_control.json`, identical across C1–C4, every 100-rep null, and the Part II SPARC run): binary `{+, −, ×, ÷}`, unary `{log, sqrt}`, `niterations=80`, `populations=25`, `population_size=33`, `ncycles_per_iteration=550`, `maxsize=12`, `parsimony=0.0032`, `complexity_of_operators={safe_log:2, safe_sqrt:2}`, `elementwise_loss=L2DistLoss()`, `model_selection=best`, `deterministic=true`, `parallelism=serial`.

> **Reproducibility note — the `safe_` keys are mandatory.** PySR 2.7.3 renames `log → safe_log` and `sqrt → safe_sqrt` internally; a `complexity_of_operators` entry under the plain `log`/`sqrt` keys is **silently ignored**. Charging the nonlinear unary operators a complexity of 2 is what stops a `c·sqrt(x)` surrogate from beating the true line on a strictly-positive domain (it ties `a·x+b` at complexity 5, so the loss — not the complexity accounting — decides).

**Two anti-cheat constructions make the gates bite:**

* **Nuisance columns.** Every lake carries two pre-registered pseudo-random features (seeds C1 `10101`, C2 `20202`, C3 `30303`, C4 `40404`). They carry zero information by construction, so **any surviving term involving a nuisance column is an unambiguous hallucination** and fails the form criterion. The operating-characteristics benchmark recorded **0 nuisance hallucinations across all 40 development-comparator trials (`40×15` & `80×25`) and 0/20 on the final frozen `80×25` receipt.**

* **Executable per-lake null (the B3 amendment).** The scramble is *one unambiguous algorithm per lake*, run 100 times, with the split frozen first and permutation confined to the `fit` partition: C1/C2/C4 permute rows within the fit split (`permute_rows_within_fit_only`); C3 permutes whole host planet-vectors within exact-multiplicity strata (`permute_whole_host_vectors_within_multiplicity_strata_fit_only`, singleton strata fixed). The gate is a **strict rank win** — the real fit must beat **all 100** permutations (`b = 0`, `p = 1/101`) using group-inverse weights `w = 1/n_g` — with one fixed optimizer seed (`1000`) across all 101 fits so that only the permutation RNG seed (`50000+rep`) varies.

**Deterministic PASS/FAIL** — each control chooses its model on **fit data only**, then is scored **once** on an untouched grouped holdout. PASS requires all four:

| # | criterion | C1 | C2 | C3 (both coefs) | C4 |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | **Form** — affine/clean in the real features; no surviving nuisance term | req. | req. | req. | req. |
| 2 | **Coefficient(s)** within tolerance | `−3.3533 ± 0.20` | `3.85 ± 0.35` | `1.5 ± 0.15` **and** `−0.5 ± 0.15` | `gas_fraction = 0.12 ± 0.05` |
| 3 | **Predictive R²** on the grouped holdout ≥ | `0.50` | `0.60` | `0.80` | `0.15` |
| 4 | **Rank gate** — real score beats all 100 permutations (`b = 0`) | req. | req. | req. | req. |

**The SPARC firewall** (carried from Volume 16, governing C4 and the Part II run): 175 → 149 galaxies (McGaugh+2016 quality cut, 26 rejected) → **102 train / 47 test**, a deterministic SHA-256 split with 47-disjointness verified *before* any value is accessed.

**Status: staged, sealed, and gated — nothing scored.** Four lakes built with full 64-hex digests; the frozen config carries a **4-way-parity** stamp (`bfee806155478a11a8b49152c78e6c4986b955e97ce74690848cc9a52a360813`: operating characteristics 20/20 · negative fixtures 5/5 refused · B3-closure unit test all-pass · reconciliation receipt), all hash-matched to the config; toolchain pinned (`pysr 2.7.3`, `juliacall 0.9.36`, `Julia 1.11.9`, `SymbolicRegression.jl 2.7.2`); the DOI wall is verified closed (`doi_sealed: false`, `doi_record: null`). The four symbolic controls run once each only behind the minted DOI. **Honest expectation, stated in advance:** C1 should replicate a Volume 15 result; a failure anywhere narrows the bless *exactly as written above*, and is reported, never retuned.

## Repository Contents

```
engine_vectorpull/           Vector Pull Engine (residual vs a broken RAR baseline)
  run_pipeline_vectorpull.py      verify-seal -> vectorize -> leakage gate -> engine -> nulls -> receipt (P1 Leavitt control path)
  pull_engine.py                  real SPARC/RAR pull is GATED (run_gate flags; blocks until doi_sealed)
  residual.py , resolution_gate.py , leakage_gate.py , leakage_audit.py
  nulls.py                        full-capacity scramble + synthetic nulls
  symbolic_collapse.py            gplearn local shake-out backend; maxsize-enforced; Weights-Ledger wired in
  symbolic_collapse_pysr.py       PySR scored arbiter (Vol 17): toolchain pin check, w=1/n_g weighted-R²,
                                  read-only pre-eval SHA-256 artifact scorer, sympy acceptance parser
  systematics_sweep.py            Υ* / distance / inclination sweep
  weights_ledger.py               pre/post-freeze state dump + H_pre==H_post freeze proof + residual histograms
  config_loader.py , strict_io.py , receipts.py , checksum.py , sidecar_vectorpull.py , generate_figures.py , generate_report.py

scripts_vectorpull/
  run_sparc_resolution_gate.py         Gate 1: resolution criterion C1 + B1 leakage (train-only, n=47)
  run_sparc_gate2_sweep_design.py      Gate 2: Υ* + distance + inclination sweep design (train-only)
  test_weights_ledger.py               clean pass + tamper-fail fixture for the freeze proof
  # --- Volume 17 additions — the Symbolic Recovery Control ---
  inspect_c3_provenance_and_mstar.py   read-only NASA Exoplanet Archive pscomppars provenance & covariance audit
  build_symbolic_control_lakes.py      builds + seals C1–C4 control lakes (nuisance cols, frozen splits, 64-hex partition manifest)
  run_operating_characteristics.py     isolated synthetic benchmark (5 regimes × 4 paired seeds = 20 trials @ 80×25; zero lake contact)
  run_symbolic_controls.py             B3 closure unit test (--run-b3-closure-test), stratum/partition reconciliation
                                       (--reconcile-manifest), 5/5 negative-fixture refusals (--run-negative-fixtures),
                                       and post-DOI score-once control runner (--control <name>; blocked until doi_sealed)

configs_vectorpull/
  gates.json                           universal gate defaults (never overwritten per lake)
  gates/p2_sparc.json                  per-lake measured gates for P2_SPARC (n=47, Arm B)
  pull_sparc.json                      Vol 16 SPARC production config (blocks until doi_sealed)
  p1_synthetic.json , p1_cepheids.json , p1b_cepheids_wesenheit.json , *_regression.json
  symbolic_recovery_control.json       Vol 17 four-control frozen config (shared PySR knobs, per-lake nulls/tolerances/floors)

lakes_vectorpull/
  P1_Synthetic_Leavitt , P1_Gaia_Cepheids , P1b_Gaia_Cepheids_Wesenheit , P2_SPARC   (Vol 15/16 sealed lakes — untouched)
  C1_Cepheid_Leavitt_Control , C2_SPARC_BTFR_TrainOnly , C3_Kepler_Exoplanets ,
  C4_SPARC_Planted_Law                 (Vol 17 sealed control lakes — lake/{promoted,sealed}, full 64-hex digests)

runs/                        Hash-stamped receipts, sidecars, Weights Ledgers, & Vol 17 pre-seal parity receipts:
  P2_SPARC_GATE1_RESOLUTION.receipt.json , P2_SPARC_GATE2_MLL_SWEEP_DESIGN.receipt.json
  symbolic_control_lakes_manifest.json                     (C1–C4 full 64-hex CSV, root, & partition digests)
  symbolic_control_operating_characteristics.receipt.json  (20/20 clean @ 80×25, 0/20 nuisance hallucinations)
  symbolic_control_negative_fixtures.receipt.json          (5/5 PASS_REFUSED)
  b3_null_closure_unittest.receipt.json                    (C3 2,2,3 + C4 bijection + tie + NaN all-pass)
  symbolic_control_b3_reconciliation.receipt.json          (C4 i.i.d. check, C3 strata, full 64-hex manifest)
  symbolic_controls/                                       (post-DOI score-once control receipts + atomic run locks)

reports_vectorpull/          Plugin report stages (auto-discovered report_*.py)

engine_reach01/              Reach-01 / Mirror A (spectral rigidity)
  spacing_ratio.py                r_n, bootstrap_mean_r, ks_test_ensembles, poisson_cdf, goe_cdf
  calibrate_anchors.py            config-driven two-anchor calibrator + receipt writer
scripts_reach01/
  fetch_anchor1_endf.py           downloads & parses ENDF/B-VIII.1 166Er pure s-wave Jπ=1/2+ resonances
  verify_reach01.ps1              GATE A anti-cheat · B lake build · C pytest · D calibration
  close_am_v16_r2_gaps.py         read-only KS-vs-GUE, Tekur+2018 <r^(2)>, and block-bootstrap SE audit
tests_reach01/test_reach01_correspondence.py   1,506 seeded correspondence + negative tests
configs_reach01/mirror_a_cal.json              reference values, bootstrap, anchor thresholds, receipt path
lakes_reach01/controls/                        anchor1_nuclear_goe/ (+PROVENANCE) and the re-posed Poisson controls
receipts_reach01/                              mirror_a_calibration_receipt.json

lean/                        Formal-verification module — Lean 4 + mathlib
  KishLattice/Axial.lean , Permutation.lean , ScaleInvariance.lean , Degeneracy.lean   Tier-1 #1–#4
  KishLattice/Reach01/SpacingRatio.lean , PoissonExpectation.lean                      Reach-01 rulers #5–#6
  lakefile.toml , lean-toolchain , verify_lean.sh

engine_vectorcompass/        Directional Compass — carried forward from Vol 15 (Reach-02 ribbon control pre-registered)

KishLattice_Claim_Ledger_2026-10-30_sealed.pdf    the bundled sealed Claim Ledger
```

The 1D and 2D engines from Volumes 12–14 are carried forward unchanged.

## Reproducing a Run

Every run is reproducible on standard hardware using open public data. Every engine **aborts rather than substituting a value** when a required field is absent; the **scramble null cannot be switched off**; and a sealed lake is **verified byte-for-byte** before the engine will compute.

```bash
# ==============================================================================
# 1. Vector Pull (Volume 15 / Volume 16 Part I)
# ==============================================================================

# Synthetic Leavitt first light (Tier-2 regression pin)
python engine_vectorpull/run_pipeline_vectorpull.py \
  --probe lakes_vectorpull/P1_Synthetic_Leavitt \
  --config configs_vectorpull/p1_synthetic.json \
  --runs runs --regression configs_vectorpull/p1_synthetic_regression.json --no-report

# Real Gaia Cepheids reconciliation pin (Vol 15 first light)
python engine_vectorpull/run_pipeline_vectorpull.py \
  --probe lakes_vectorpull/P1_Gaia_Cepheids \
  --config configs_vectorpull/p1_cepheids.json \
  --runs runs --regression configs_vectorpull/p1_regression.json --no-report

# Real-Cepheid control — Gate 3 (Wesenheit); recovers Leavitt's Law from real Gaia DR3
python engine_vectorpull/run_pipeline_vectorpull.py \
  --probe lakes_vectorpull/P1b_Gaia_Cepheids_Wesenheit \
  --config configs_vectorpull/p1b_cepheids_wesenheit.json --runs runs --no-report

# P2_SPARC Gate 1 (resolution criterion C1 + B1 leakage, train-102 only, n_test=47 budget)
python scripts_vectorpull/run_sparc_resolution_gate.py

# P2_SPARC Gate 2 (Υ* + distance + inclination sweep design, train-102 only)
python scripts_vectorpull/run_sparc_gate2_sweep_design.py

# Weights Ledger — clean pass (H_pre==H_post) + tamper-fail fixture
python scripts_vectorpull/test_weights_ledger.py

# DOI seal wall — the real SPARC run MUST stay blocked until doi_sealed
python -c "import sys; sys.path.insert(0,'engine_vectorpull'); \
from config_loader import Config; from pull_engine import assert_sealed_or_refuse; \
assert_sealed_or_refuse(Config.load('configs_vectorpull/pull_sparc.json'))"


# ==============================================================================
# 2. Symbolic Recovery Control (Volume 17 — Pre-Seal Verification & Controls)
# ==============================================================================

# (Optional) Read-only NASA Exoplanet Archive pscomppars provenance & covariance audit for C3
python scripts_vectorpull/inspect_c3_provenance_and_mstar.py

# Build + seal the four control lakes (C1 Leavitt, C2 BTFR, C3 Kepler, C4 planted-SPARC);
# writes full 64-hex digests, 2 nuisance columns per lake, frozen splits, & partition manifest
python scripts_vectorpull/build_symbolic_control_lakes.py

# Pre-seal check 1 — B3 null closure unit test (no science lake contact; ~1 sec)
# Verifies (2,2,3) intact length-2 host swap, fixed singleton, invariant X/transfer hashes,
# tied score failing strict b==0, NaN ranking last (-inf), and C4 row-permutation bijection
python scripts_vectorpull/run_symbolic_controls.py --run-b3-closure-test

# Pre-seal check 2 — C4 i.i.d. noise confirmation, C3 multiplicity strata, & full 64-hex manifest (~1 sec)
python scripts_vectorpull/run_symbolic_controls.py --reconcile-manifest

# Pre-seal check 3 — 5/5 negative-fixture refusal tests (~5 sec)
# Tests: false doi_sealed, 1-byte tampered CSV, substituted frozen artifact, duplicate run-ID lock,
# and toolchain version mismatch
python scripts_vectorpull/run_symbolic_controls.py --run-negative-fixtures

# Pre-seal check 4 — Isolated synthetic operating-characteristics benchmark (~2.5 min; zero lake contact)
# Evaluates frozen 80×25 budget across 5 synthetic regimes × 4 paired seeds (20 trials)
python scripts_vectorpull/run_operating_characteristics.py

# Pre-seal check 5 — Verify 4-way 64-hex SHA-256 parity across live config & all four receipts (~1 sec)
python -c "import json, sys; sys.path.insert(0, 'engine_vectorpull'); \
from config_loader import Config; \
h = Config.load('configs_vectorpull/symbolic_recovery_control.json').hash(); \
paths = { \
  'L-F_operating_characteristics': 'runs/symbolic_control_operating_characteristics.receipt.json', \
  'L-G_negative_fixtures':         'runs/symbolic_control_negative_fixtures.receipt.json', \
  'L-4_b3_closure_unittest':       'runs/b3_null_closure_unittest.receipt.json', \
  'L-5_b3_reconciliation':         'runs/symbolic_control_b3_reconciliation.receipt.json', \
}; \
print('CONFIG SHA-256:', h); \
[print(f'  {k:32s}:', json.load(open(v))['config_sha256'] == h) for k, v in paths.items()]"

# Post-DOI scored runs (HARD-BLOCKED until doi_sealed=true & doi_record is populated; score-once each):
python scripts_vectorpull/run_symbolic_controls.py --control C1_Cepheid_Leavitt_Control
python scripts_vectorpull/run_symbolic_controls.py --control C2_SPARC_BTFR_TrainOnly
python scripts_vectorpull/run_symbolic_controls.py --control C3_Kepler_Exoplanets
python scripts_vectorpull/run_symbolic_controls.py --control C4_SPARC_Planted_Law


# ==============================================================================
# 3. Reach-01 / Mirror A (Part II) & Lean 4 Formal Rulers
# ==============================================================================

# 4-gate verify (GATE A/B/C green; GATE D NOT_BLESSED until re-posed Poisson controls are scored)
powershell -ExecutionPolicy Bypass -File scripts_reach01/verify_reach01.ps1

# Read-only GOE KS-vs-GUE, Tekur+2018 <r^(2)>, and block-bootstrap SE audit
python scripts_reach01/close_am_v16_r2_gaps.py

# Compile all 6 Lean 4 rulers (the ruler's gate — zero sorry / admit / axiom)
cd lean && lake exe cache get && lake build        # or: ./verify_lean.sh
```

## Expected Command-Line Outputs (Verified Pre-Seal Examples)

When reproducing the pre-seal suite from the repository root, the engine emits hash-stamped summaries matching the receipts in `runs/` and `receipts_reach01/`. Representative verified excerpts:

### Volume 16 — SPARC Pre-Seal Gates & DOI Wall

```
# python scripts_vectorpull/run_sparc_resolution_gate.py
  Train fold ONLY : 1718 rows across 102 galaxies  (held-out test: 47 gal UNTOUCHED)
  RAR total scatter (train): 0.1347 dex  (RMS = 0.1348 dex)
  [Arm B: full w/ M/L ]  sigma_int = 0.0457 dex | ceiling = 0.1153 | WINNABLE_LE_1_CONST
  BIC bars (n=47)     : {1: 0.0787, 2: 0.1511, 3: 0.2179, 4: 0.2794}
  B1 Leakage (allowed)     : max CV R2 = 0.8511  (<= 0.99 -> PASS)
  Check-B Self-Test [V,R]  : max CV R2 = 1.000000  (> 0.99 -> CAUGHT)

# python scripts_vectorpull/test_weights_ledger.py
  [CLEAN PASS] ... | nodes<=7 | H_pre==H_post=True
  [TAMPER CAUGHT — EXPECTED FAIL] FREEZE_PROOF_VIOLATION: H_pre (...) != H_post (...) — run is VOID.

# assert_sealed_or_refuse(Config.load('configs_vectorpull/pull_sparc.json'))
  ConfigError: real SPARC discriminating run BLOCKED until these pass: doi_sealed
```

### Volume 17 — B3 Closure, 5/5 Negative Fixtures, 20/20 Operating Characteristics, & 4-Way Parity

```
# python scripts_vectorpull/run_symbolic_controls.py --run-b3-closure-test
  C3 (2,2,3) length-2 intact swap  : True  (seed=3, y=[20.0, 21.0, 10.0, 11.0, 30.0, 31.0, 32.0])
  C3 (2,2,3) length-3 fixed        : True
  C3 X & transfer hashes invariant : True
  Tied score fails strict b == 0   : True  (b=1)
  Model-domain NaN ranks last -inf : True
  C4 fit bijection + inv transfer  : True
  ALL B3 CLOSURE TESTS PASSED      : True

# python scripts_vectorpull/run_symbolic_controls.py --reconcile-manifest
  [L-1] C4 noise i.i.d. per row (sigma=0.0457 dex, no galaxy term): True
  [L-2] C3 fit strata : total=2808 hosts (3810 rows) | movable=2806 hosts (3795 rows) | fixed singletons=2 hosts (15 rows)
        log10(prod n_k!) = 7532.1713  (strata: {1: 2159, 2: 426, 3: 135, 4: 59, 5: 19, 6: 8, 7: 1, 8: 1})
  [L-5] C3 cut        : 5509 matched (all finite st_mass>0) - 45 controversial (pl_controv_flag!=0) = 5464 scored

# python scripts_vectorpull/run_symbolic_controls.py --run-negative-fixtures
  1_false_doi_sealed               : PASS_REFUSED
  2_wrong_or_tampered_input        : PASS_REFUSED
  3_substituted_model_artifact     : PASS_REFUSED
  4_duplicate_invocation           : PASS_REFUSED
  5_toolchain_version_mismatch     : PASS_REFUSED
  ALL 5 PASSED                     : True

# python scripts_vectorpull/run_operating_characteristics.py
  [frozen_budget_80x25] affine_1d_plus_2nuis   -> {'clean_recovery': 4}
  [frozen_budget_80x25] affine_2d_plus_2nuis   -> {'clean_recovery': 4}
  [frozen_budget_80x25] grouped_6d_planted     -> {'clean_recovery': 4}
  [frozen_budget_80x25] constant_no_signal     -> {'clean_abstention': 4}
  [frozen_budget_80x25] weak_nonlinear_alt     -> {'clean_nonlinear_recovery': 4}
  Frozen budget rates : {'affine_1d_plus_2nuis': 1.0, 'affine_2d_plus_2nuis': 1.0, 'grouped_6d_planted': 1.0,
                         'constant_no_signal_false_accept_rate': 0.0, 'weak_nonlinear_alt_recovery_rate': 1.0}
  Gate PASSED         : True

# 4-way SHA-256 parity check
  CONFIG SHA-256: bfee806155478a11a8b49152c78e6c4986b955e97ce74690848cc9a52a360813
    L-F_operating_characteristics   : True
    L-G_negative_fixtures           : True
    L-4_b3_closure_unittest         : True
    L-5_b3_reconciliation           : True
```

### Reach-01 / Mirror A — 4-Gate Verify

```
# powershell -ExecutionPolicy Bypass -File scripts_reach01/verify_reach01.ps1
  GATE A (anti-cheat scan)  : PASS (0 sorry / admit / axiom)
  GATE B (Lean 4 lake build): PASS (SpacingRatio + PoissonExpectation built green)
  GATE C (pytest)           : PASS (1506 passed)
  GATE D (calibration)      : Anchor 1 (166Er GOE) PASS (<r>=0.5426 +/- 0.0187);
                              Anchor 2 (CHIME spec-literal) FAIL (<r>=0.3411 +/- 0.0049) -> NOT_BLESSED (exit 3)
```

## Standing Pre-Registrations

A theory is only as robust as its capacity to be falsified. Volume 16 carries, each filed before the work it governs:

* **The Vector Pull (the Sheet Music Protocol).** SPARC arena; residual against the RAR baseline; leave-galaxies-out; the informational leakage-audit gate; full-capacity nulls; the resolution criterion (ceiling 0.1153 > 1-constant BIC bar 0.0787 at n=47); PySR scored once; one frozen law, one lake, one shot — real pull reserved behind the minted DOI. Falsification: a free fit that fails the BIC bar, dies under the scramble, or fails to transfer is a clean null, pre-accepted.

* **Reach-01 (Mirror A).** Scale-free r_n with P(r) KS and r⁽²⁾ cross-checks; fixed ensemble reference values; two required Poisson controls (synthetic hard gate + superposed-nuclear companion) and the GOE nuclear anchor, all scored before any target; Lean rulers under the "ruler not universe" firewall. Falsification: fail either anchor, or targets land at Poisson within the MC band, and the reach returns a null regime verdict.

* **Reach-02 (the Compass Rescue).** IBEX ribbon as a required real-anisotropy positive control, scope-locked; isotropic / rotation / scramble nulls with the exposure map modelled before scoring. Falsification: if the Compass cannot recover the ribbon, the directional engine is declared not-yet-trustworthy and the lattice question stays parked.

* **The Ledger Docket.** Ruler-class receipts (definition / derivation / method) formalized in Lean given their postulates; coincidence / empirical receipts left to the engine; narrative / analogy firewalled. Seeded by the Vol 14 Appendix-B targets VL-1..VL-7.

* **The Symbolic Recovery Control (Volume 17 / AM-VLM-02).** Four known-answer controls — Leavitt (C1, the primary), Baryonic Tully–Fisher (C2), Kepler's third (C3, two-feature), and a planted law on real SPARC features (C4, the capacity test) — one frozen PySR config across all four and the SPARC run; two nuisance columns per lake so any surviving nuisance term fails the form criterion; an executable per-lake 100-rep scramble with a strict `b=0` rank gate; deterministic PASS/FAIL on one grouped holdout per control, each scored once behind the DOI. **The bless transfers to SPARC only on C1+C2+C3+C4 all passing**; a symbolic null on SPARC is pre-declared "none resolvable under this protocol," never "no law exists." Falsification: any control that fails to recover within tolerance, dies on scramble, hallucinates a surviving term, or misses its holdout floor narrows the bless exactly as written — pre-accepted.

> *We make engines here, and we eat lakes of data. Volume 15 built the rulers and proved them straight; Volume 16 points them outward, with the real lakes still sealed until each test is fully armed; Volume 17 teaches the free search to recover a law we already know before it is ever trusted to name one we do not.*