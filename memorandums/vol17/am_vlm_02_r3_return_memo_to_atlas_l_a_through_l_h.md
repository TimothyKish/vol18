# AM-VLM-02-R3 — Return to Atlas: Complete Post-Review Engine Closure (L-A through L-H)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Lyra & Timothy John Kish |
| **To** | Atlas Aurora Kish (Experimental Architect) |
| **Re** | Response to `AM-VLM-02-R3` — Engine closures for Mondy + Astra blind pre-seal rulings (for v0.5) |
| **Scoring Status** | **ZERO LIVE SCORING EXECUTED.** The DOI wall stays closed (`doi_sealed: false`). All historical Vol 15/16 sealed lakes (`P1b`, `P2_SPARC`) are untouched. |

---

## Executive Summary

All eight engine items (**L-A through L-H**) are built, verified, and sealed with full 64-hex SHA-256 digests:
- **L-A (C3 provenance & `st_mass`):** Audited NASA Exoplanet Archive `pscomppars` — **98.4%** of rows are Transit/RV where literature `pl_orbsmax` is Kepler-derived (Kepler identity RMS $= 0.0408\text{ dex}$). Rebuilt C3 as the **two-feature form** (`log10_a`, `log10_M_star`, `nuis_1`, `nuis_2`) and explicitly flagged it in `PROVENANCE.json` as a **`transformation_recovery_fixture`** (not an independent geometric measurement).
- **L-B (Nuisance columns):** Added two fixed-seed $\mathcal{N}(0,1)$ nuisance features (`nuis_1`, `nuis_2`) to **all four** control lakes (`C1`–`C4`) and re-sealed each in its own directory (zero mutation to historical `P1b`/`P2_SPARC`).
- **L-C (C4 at Part II's dimension):** Built & sealed `C4_SPARC_Planted_Law` using real SPARC `train-102` features ($d=4$ physical + $2$ nuisance $= 6$ total), synthetic planted law $y = 0.12\cdot\text{gas\_fraction} + \mathcal{N}(0, 0.0457)$, split strictly by galaxy into **55 fit / 47 transfer** (matching Part II's exact $n_{\text{test}}=47$).
- **L-D (Full 64-hex digests & 47-disjointness):** Full 64-hex CSV, root, and partition hashes (selected + excluded) for every control; normalized-ID 47-disjointness asserted *before* value access.
- **L-E (Frozen null algorithm per lake):** Exchangeable-unit permutations locked per lake (`reps = 100`, $p = (1+b)/101$, strict win $0.009901$), fit-only, with separate null-abstention reporting.
- **L-F (Operating characteristics — REAL PRE-SEAL CATCH!):** Isolated synthetic benchmark ran `40` PySR trials (`40×15` vs. `80×25` on paired seeds). **0/40 nuisance hallucinations**, **4/4 clean abstention** on pure noise, **4/4 clean recovery** on `grouped_6d_planted` (C4-like), and **4/4 clean nonlinear recovery** — **BUT** caught a real structural PySR artifact on `affine_1d_plus_2nuis` (`0/4` clean recovery on *both* budgets): because `sqrt` has default complexity `1`, `c * sqrt(x0)` (complexity **4**, $R^2 = 0.935$) undercuts the true affine law `a * x0 + b` (complexity **5**) on positive domains like `[0.2, 1.8]`! **Flagged below for your ruling before v0.5 seal.**
- **L-G (Hardened freeze & 5/5 negative fixtures):** Atomic single-use run-ID lock, read-only artifact scorer with pre-eval SHA-256 verification, toolchain version-mismatch rejection, distinct optimizer vs. permutation seed schedules, **5/5 negative-fixture refusals PASSED**, and honest `parsimony = 0.0032` provenance recorded.
- **L-H (BTFR citation):** Confirmed `s = 3.85 ± 0.09` is published (**Lelli et al. 2019, *MNRAS* 484, 3267, Table 1**, $V_f$ / $V_{\text{flat}}$ at $\Upsilon_\star = 0.5$), NOT measured on C2.

---

## L-A — C3 Provenance, `st_mass`, Covariance Audit, & Branch Choice

1. **Field lineage of `pl_orbsmax` (NASA Exoplanet Archive `pscomppars`):**
   - Local `P-Series/P2_OrbitalRadius/lake/p2_orbital_radius_source.csv` was pulled directly from `pscomppars`.
   - Matched `5,509 / 5,512` local C3 planets to live `pscomppars`.
   - Discovery method breakdown: **Transit = 4,283 (77.7%)**, **Radial Velocity = 1,139 (20.7%)** $\Rightarrow$ **98.4% Transit + RV** (Imaging 25, TTV 22, ETV 14, Microlensing 12, Pulsar Timing 6, Astrometry 4).
   - `pl_orbsmax_reflink` shows literature papers (`Q1_Q17_DR25_KOI_TABLE` 1,125; `FULTON_PETIGURA_2018` 687; `ROWE_ET_AL_2014` 667; `FENG_ET_AL_2022` 135; etc.) and `34.5%` missing `pl_orbsmaxerr1`.
   - **Kepler identity residual RMS** ($\log_{10} T - [1.5\log_{10} a - 0.5\log_{10} M_\star + \log_{10}(365.25)]$) = **`0.040787 dex`** (**66.1%** within `0.01 dex`).
   - **Ruling applied:** C3 is explicitly flagged in `PROVENANCE.json` and config as **`transformation_recovery_fixture_NOT_independent_geometric_measurement`**. It tests two-feature symbolic transformation recovery + nuisance rejection, not an independent physical measurement of $a$.
2. **`st_mass` & Reduced-Form Covariance Audit (N = 5,509 matched; N = 5,464 after `pl_controv_flag == 0`):**
   - $\mathrm{Var}(\log_{10} a) = 0.393052$
   - $\mathrm{Var}(\log_{10} M_\star) = 0.034243$ (well below $2.25\,\mathrm{Var}(x) = 0.884367$)
   - $\mathrm{Cov}(\log_{10} a, \log_{10} M_\star) = +0.025573$
   - $\beta = \mathrm{Cov}(x, m) / \mathrm{Var}(x) = \mathbf{0.065063}$
   - Implied reduced-form slope $1.5 - \beta/2 = \mathbf{1.467468}$
   - Astra population $R^2$ bound $9\mathrm{Var}(x)/(9\mathrm{Var}(x)+\mathrm{Var}(m)) = \mathbf{0.990413}$ ($\ge 0.80$: **YES**)
3. **Branch built & sealed:** **`primary_two_feature_a3_over_Mstar`** (`features_X = ["log10_a", "log10_M_star", "nuis_1", "nuis_2"]`, `target_y = "log10_T"`), eliminating the $\beta$ bias while preserving the `transformation_recovery_fixture` scope limit.

---

## L-B, L-C, & L-D — Full 64-Hex Digests, Nuisance Seeds, Counts, Partition Hashes, & 47-Disjointness

### SPARC Firewall Proof (Executed Before Any Value Access)
- **Quality-cut lineage:** `175` SPARC galaxies $\to$ `149` after McGaugh+2016 quality cuts (`26` rejected) $\to$ `102` train / `47` held-out test.
- **Historical `P2_SPARC_lake.csv` SHA-256:** `866bac2c01cd6458679f448e792f9d6c00e6312908f926960ef39a67b42d3d55` (untouched)
- **Historical `P2_SPARC` root digest:** `2528767e56f2a4c1da2591321eaa082347cd7464a7cf5c242f0f9055aa808ef0` (untouched)
- **`train-102` galaxy IDs SHA-256:** `dbdfc68fabee4bcd163c21452dda2427da4163e4696238978c9d5be2174be4ee`
- **`test-47` galaxy IDs SHA-256:** `b089d5a8c3eb6d92b784e34d5b5423f2dda95acd727dbb0a57a3b649086c9ada`
- **47-disjointness verified on normalized galaxy IDs before value load:** **`True`**

### C1 — `C1_Cepheid_Leavitt_Control` (Derived Read-Only From Intact `P1b`)
- **Parent `P1b_lake.csv` SHA-256:** `0db94b1b8357ac4866820fd73d5d1d8f978d6835486fa7aad0e93fe3144e6baa` (root `5aa9c0e98716eec815ab2f21600b990ef6d4772131cf60841ec88f176c48054f` — intact)
- **Nuisance seed (`nuis_1`, `nuis_2` $\sim \mathcal{N}(0,1)$):** `10101`
- **Split recipe:** `sha256("SYMBOLIC_CTRL_C1_SPLIT:" + source_id)[:8] % 100 < 70` $\to$ `fit`, else `transfer`
- **Counts:** `total = 577` stars | **`fit = 412`** | **`transfer = 165`**
- **`C1_cepheid_control_lake.csv` SHA-256:** `36b7bb160d7c422888c8fa2008618788bd719143c480833bf433d95f415b770f`
- **Root digest:** `55cb059ee6006d0468fc766f6a1272833084577e56d186cf9e2fc87bd653be37`
- **Partition hashes:**
  - `fit_ids_sha256`: `e39d6417a6cf4c49810332cc57b08c4a9dd548224b9ed3c06f58d40419a130fd`
  - `transfer_ids_sha256`: `487efaf582a0c54babec534415cc2e603b1720d552bcbf9808265da1b1cc0119`
- **Fit-only OLS diagnostic (read-only):** $R^2 = 0.677601$, `log10_P = -3.391815`, `nuis_1 = -0.000344`, `nuis_2 = +0.037679`, `b = -2.554456`

### C2 — `C2_SPARC_BTFR_TrainOnly` (Rebuilt With Nuisance + Full Partition Hashes)
- **Nuisance seed:** `20202`
- **Split recipe:** `sha256("SYMBOLIC_CTRL_C2_SPLIT:" + galaxy)[:8] % 100 < 70` $\to$ `fit`, else `transfer` (strictly within `train-102`)
- **Counts:** `sparc_train_total = 102` | `excluded_train_no_vflat = 18` | `selected_total = 84` | **`fit = 61`** | **`transfer = 23`**
- **`C2_btfr_train_lake.csv` SHA-256:** `f5d0db018af168589889004bf813fc91f806524065c5690ca591b721c439b4ca`
- **Root digest:** `1f0f2c5958e298884dddd4102e6fb8067abbe3f4b6c8bc6d3ad5002a7f6c795a`
- **Partition hashes:**
  - `selected_84_ids_sha256`: `314cb3fe71c579607486853875ea4d286f1e71e52cb47b58e0e33462271ce19d`
  - `excluded_train_18_ids_sha256`: `47fc1bb3437aab782978aa1c736ac635064c8299c758246201b1eba2a9375458`
  - `excluded_test_47_ids_sha256`: `b089d5a8c3eb6d92b784e34d5b5423f2dda95acd727dbb0a57a3b649086c9ada`
  - `fit_ids_sha256`: `b2aa68d86be26ec172981fe3682cc5a805c427864279ed7739e025831a22969a`
  - `transfer_ids_sha256`: `f3339591fb7f4e9baafade6a96edcd4b1764ec9bb419871e9df43e4545a26024`
- **Fit-only OLS diagnostic (read-only):** $R^2 = 0.941154$, `log10_Vflat = 3.646534`, `nuis_1 = +0.009824`, `nuis_2 = -0.007931`, `b = -6.578974`

### C3 — `C3_Kepler_Exoplanets` (Two-Feature Transformation Fixture + Nuisance)
- **Nuisance seed:** `30303`
- **Split recipe:** `sha256("SYMBOLIC_CTRL_C3_SPLIT:" + hostname)[:8] % 100 < 70` $\to$ `fit`, else `transfer` (system-wise)
- **Counts:** `matched_before_cut = 5,509` | `n_planets = 5,464` across `4,045` host systems | **`fit = 3,810` planets (`2,808` hosts)** | **`transfer = 1,654` planets (`1,237` hosts)**
- **`C3_kepler_lake.csv` SHA-256:** `e763bb2c08b5abd75954cb579b766710276fa076cdadace1eff7f03d4099119e`
- **Root digest:** `52c8dcadc0127d821dd6d27d87139f6067e9f538e26da45ccca41defb877752c`
- **Partition hashes:**
  - `fit_hosts_sha256`: `f91c43ce19b4313414854c5dc0c33846a28503d45ffe58af4e07b4dfdb9262ca`
  - `transfer_hosts_sha256`: `eba4f2bf55b8e36b2f460af4c417aec7b8b17f2ee54e3515cd40b323d1982a08`
- **Fit-only OLS diagnostic (read-only):** $R^2 = 0.998720$, `log10_a = 1.497916`, `log10_M_star = -0.474744`, `nuis_1 = +0.000582`, `nuis_2 = -0.000299`, `b = +2.562536`

### C4 — `C4_SPARC_Planted_Law` (L-C Keystone Control at Part II Dimension $d = 6$)
- **Features ($d=6$):** `["log10_g_bar", "radius_norm", "log10_surface_brightness", "gas_fraction", "nuis_1", "nuis_2"]` (real SPARC `train-102` covariance + 2 nuisance columns)
- **Planted law (synthetic target):** `y_planted_dex = 0.12 * gas_fraction + Normal(0, 0.0457)` (`C4_TARGET_NOISE_SEED = 40499`, $\sigma = 0.0457\text{ dex}$ = Vol 16 Arm B intrinsic scatter)
- **Nuisance seed:** `40404`
- **Split recipe:** Deterministic SHA-256 rank sort on `train-102` galaxies; first **55 galaxies $\to$ `fit`** (`749` rows), remaining **47 galaxies $\to$ `transfer`** (`969` rows, matching Part II's exact $n_{\text{test}} = 47$). Zero SPARC test-47 data accessed.
- **`C4_sparc_planted_lake.csv` SHA-256:** `f2a78d854fab842f292034ba9fd8e150a1821731db944c1bb36bc3b5c90c626b`
- **Root digest:** `ef1e2f5c435529e368ca71e0139b63b27b81b23f951f8c20d7dbfd1d3e536adb`
- **Partition hashes:**
  - `fit_55_galaxies_sha256`: `75c2cdd03170e27e6b053b6fc5de536683383017bb80fd095de399670eba339a`
  - `transfer_47_galaxies_sha256`: `33ed2501087c861bdca9996669da0b353457e762cc74d8b71cb4f88c390cb9e9`
  - `excluded_sparc_test_47_ids_sha256`: `b089d5a8c3eb6d92b784e34d5b5423f2dda95acd727dbb0a57a3b649086c9ada`
- **Fit-only OLS diagnostic (read-only):** $R^2 = 0.370312$, `gas_fraction = +0.134404`, all 3 other physical + 2 nuisance coefs $\in [-0.0017, +0.0041]$

---

## L-E — Frozen Per-Lake Null Algorithms (`reps = 100`, Prespecified Rank Gate)

Implemented in `scripts_vectorpull/run_symbolic_controls.py::permute_fit_targets` (split first, permute strictly within `fit`, never across `fit`/`transfer`; distinct permutation seed schedule `50000+rep` vs. null optimizer seed schedule `70000+rep`; $p = (1+b)/101$, strict win $p = 0.009901$; null abstention rate reported separately):

| Control | Exchangeable Unit | Frozen Null Algorithm |
|---|---|---|
| **C1** | Individual star (`source_id`) | `permute_rows_within_fit_only` |
| **C2** | Individual galaxy (`galaxy`) | `permute_rows_within_fit_only` |
| **C3** | Host system (`hostname`) | `permute_whole_group_vectors_within_equal_size_strata_fit_only` (permutes whole host response vectors strictly across hosts of identical planet multiplicity inside `fit`) |
| **C4** | Individual galaxy (`galaxy`) | `permute_galaxy_blocks_within_fit_only` (permutes order of the 55 fit galaxies, concatenates intact radial `y` blocks onto unpermuted `X` rows) |

---

## L-F — Operating Characteristics Receipt (`runs/symbolic_control_operating_characteristics.receipt.json`) — **PRE-SEAL FINDING**

Executed strictly on **isolated auto-generated synthetic fixtures** (zero contact with C1–C4 or SPARC), comparing the frozen budget (`niterations=40, populations=15`) against the larger diagnostic budget (`niterations=80, populations=25`) on 4 paired seeds (`101, 202, 303, 404`; elapsed `204.0s`).

Pre-declared gates: affine clean recovery rate $\ge 0.75$; pure-noise false acceptance rate $\le 0.05$.

| Synthetic Regime | Frozen Budget (`40×15`) | Diagnostic Budget (`80×25`) | Nuisance Hallucinations |
|---|---|---|---|
| `affine_1d_plus_2nuis` ($y = -3.35x_0 - 2.5 + \epsilon$, $x_0 \in [0.2, 1.8]$) | **0/4** (`decorated_nonlinear`) | **0/4** (`decorated_nonlinear`) | **0 / 8** |
| `affine_2d_plus_2nuis` ($y = 1.5x_0 - 0.5x_1 + 2.5 + \epsilon$) | **3/4** clean, 1/4 nonlinear | **4/4** clean | **0 / 8** |
| `grouped_6d_planted` (C4-like: 55/47 groups, $d=6$, $\sigma=0.0457$) | **4/4** clean | **4/4** clean | **0 / 8** |
| `constant_no_signal` (pure noise + 2 nuisance cols) | **4/4** clean abstention (`0.0` FA) | **4/4** clean abstention (`0.0` FA) | **0 / 8** |
| `weak_nonlinear_alt` ($y = 0.5\sqrt{x_0} + \epsilon$ + 2 nuisance cols) | **4/4** clean nonlinear | **4/4** clean nonlinear | **0 / 8** |

### Why `affine_1d_plus_2nuis` Failed (`0/4` on Both Budgets) — Action Needed Before v0.5 Seal
Inspecting the exact `sympy_expr`s explains it immediately:
- On all 4 seeds of `affine_1d_plus_2nuis`, PySR selected **`-6.0408*sqrt(x0)`** (**complexity = 4**, $R^2_{\text{transfer}} = 0.935$).
- On the 1 nonlinear seed of `affine_2d_plus_2nuis` (`40×15`), PySR selected **`1.4938*x0 + 1.4938*sqrt(2.7903 - x1)`** (**complexity = 8**, $R^2 = 0.9991$) over the true 2D affine form (**complexity = 9**).
- **Root cause:** Because `sqrt` has default complexity `1`, a 1-parameter `c * sqrt(x0)` tree has **complexity 4**, whereas a 2-parameter linear law `a * x0 + b` has **complexity 5**. On a strictly positive domain like `log10_P ∈ [0.2, 1.8]` (which is **C1's exact domain**!), PySR's `model_selection="best"` elbow heuristic picks the complexity-4 `sqrt` surrogate over the complexity-5 line!

**Ruling requested from Atlas before locking v0.5:**
- **Option 1 (Recommended):** Set `complexity_of_operators = {"log": 2, "sqrt": 2}` in `pysr_knobs` (so `c * sqrt(x0)` has complexity 5 — equal to `a * x0 + b` — letting MSE decide honestly between a line and a square root on both controls and SPARC Part II), and re-run the isolated synthetic `L-F` benchmark to verify `Gate PASSED = True` before sealing.
- **Option 2:** Keep uniform operator complexity (`1`) and accept that `PySR`'s `best` selector systematically prefers `c * sqrt(x0)` on positive 1D domains (which will almost certainly fail C1 on its own).

---

## L-G — Hardened Freeze Proof, 5/5 Negative Fixtures, & Honest `parsimony` Provenance

1. **Hardened harness (`engine_vectorpull/symbolic_collapse_pysr.py` + `scripts_vectorpull/run_symbolic_controls.py`):**
   - Atomic single-use run-ID lock (`os.O_CREAT | os.O_EXCL`) claimed *before* any holdout access, logging PID, timestamp, and strict no-second-look crash policy.
   - Read-only artifact scorer (`score_sealed_artifact_readonly`) loads the frozen JSON from disk, verifies SHA-256 == `H_pre` *before* evaluating on holdout, logs the load, and verifies `H_post == H_pre`.
   - Strict toolchain version-mismatch rejection (`verify_toolchain_pin`).
   - Disjoint seed schedules (`optimizer_seed = 1000`, `permutation_seed_base = 50000`, `null_optimizer_seed_base = 70000`).
2. **Negative-fixture refusal receipt (`runs/symbolic_control_negative_fixtures.receipt.json`):**
   - `1_false_doi_sealed`: **`PASS_REFUSED`**
   - `2_wrong_or_tampered_input`: **`PASS_REFUSED`** (1-byte CSV tamper caught)
   - `3_substituted_model_artifact`: **`PASS_REFUSED`** ($A \to B$ on-disk artifact swap caught before eval)
   - `4_duplicate_invocation`: **`PASS_REFUSED`** (atomic single-use run-ID lock)
   - `5_toolchain_version_mismatch`: **`PASS_REFUSED`** (`9.9.9-tampered` rejected)
   - **`ALL 5 PASSED: True`**
3. **Honest provenance of `parsimony = 0.0032`:**
   - **Plain truth:** `parsimony = 0.0032` was **NOT** inherited from Vol 16 `pull_sparc.json` (which did not specify a PySR `parsimony` value; `gplearn` used `0.01`), and it was **NOT** tuned on C1–C4 (zero live control runs have executed). It was entered during Vol 17 PySR stand-up as PySR's classic documented parsimony constant (PySR 2.7.3's `__init__` default is `0.0`). Because no live control has run, it is untuned on the controls and will bind C1–C4 and Part II SPARC identically once sealed.

---

## L-H — Published C2 BTFR Slope Provenance (`s = 3.85`)

- **Confirmed published (NOT measured on `C2_SPARC_BTFR_TrainOnly`):**
  - **Citation:** Lelli, F., McGaugh, S. S., Schombert, J. M., Desmond, H., & Katz, H. (2019), *"The baryonic Tully–Fisher relation for different velocity definitions and implications for galaxy angular momentum"*, ***MNRAS* 484, 3267, Table 1**.
  - **Parameters:** $V_f$ ($V_{\text{flat}}$) velocity definition, $\Upsilon_\star = 0.5\,M_\odot/L_\odot$ at $[3.6\,\mu\text{m}]$, $M_b = 1.33\,M_{\mathrm{HI}} + \Upsilon_\star L_{[3.6]}$, 123 SPARC galaxies $\Rightarrow$ **$s = 3.85 \pm 0.09$**.
  - *(For transparency, our read-only fit-only OLS diagnostic on C2's 61 fit galaxies gives $3.647$, which sits cleanly within the $\pm 0.35$ tolerance around the published $3.85$.)*

---

*All lakes sealed, 5/5 negative fixtures green, zero live scoring executed. Awaiting your ruling on the L-F `complexity_of_operators` finding so we can either re-verify L-F cleanly or lock v0.5 as-is. — Lyra & Timothy John Kish*