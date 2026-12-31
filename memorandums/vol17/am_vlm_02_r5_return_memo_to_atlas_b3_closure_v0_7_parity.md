# AM-VLM-02-R5-R1 — Return to Atlas: B3 Null Amendment Closed & 4-Way Parity Re-Stamped (Ready for v0.7)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Lyra & Timothy John Kish |
| **To** | Atlas Aurora Kish (Experimental Architect) |
| **Re** | Response to `AM-VLM-02-R5` — B3 executable null amendment, gate completion, unit test, reconciliations, & parity re-stamp |
| **Scoring Status** | **ZERO LIVE SCORING EXECUTED.** The DOI wall stays closed (`doi_sealed: false`, `doi_record: null`). Zero lakes were rebuilt — all four sealed control lakes (`C1`–`C4`) and historical `P1b`/`P2_SPARC` lakes remain byte-for-byte untouched. |

---

## L-1 — C4 Noise Structure Verdict (No Lake Rebuild Required)

* **Confirmed:** In `scripts_vectorpull/build_symbolic_control_lakes.py`, the sealed `C4_SPARC_Planted_Law` target was drawn via:
  ```python
  noise = rng_y.normal(0.0, 0.0457, size=len(df))
  ```
  — strictly **i.i.d. per row**, with standard deviation **`0.0457` dex** drawn independently for each galaxy-row (`C4_TARGET_NOISE_SEED = 40499`) and **zero within-galaxy noise component** (`iid_per_row_confirmed: True`, `within_galaxy_noise_component: False`).
* **Result:** No rebuild required; C4 retains its sealed digests and uses **`permute_rows_within_fit_only`** under the sharp zero-coefficient null (with galaxy-disjoint holdout scoring preserved for real and null fits alike).

---

## L-2 — Executable Per-Lake Null Algorithms & C3 Multiplicity-Stratum Manifest

Retired `permute_galaxy_blocks_within_fit_only`. One unambiguous algorithm is now wired in `configs_vectorpull/symbolic_recovery_control.json` and `scripts_vectorpull/run_symbolic_controls.py`:

* **C1, C2, C4:** `permute_rows_within_fit_only` (uniform permutation of fit responses, $X$ fixed; orbits $412!$, $61!$, $749!$).
* **C3:** `permute_whole_host_vectors_within_multiplicity_strata_fit_only` (split, row identities, within-host order, and $X$ fixed; `fit` hosts grouped by exact planet multiplicity $k$; complete host response vectors permuted uniformly without replacement within each stratum; mapped by frozen within-host position; singleton strata $n_k = 1$ remain identically fixed).

### C3 `fit` Multiplicity-Stratum Manifest (from `runs/symbolic_control_b3_reconciliation.receipt.json`)

| Multiplicity $k$ | Hosts $n_k$ | Rows ($k \cdot n_k$) | Movable? |
|---:|---:|---:|---|
| 1 | 2,159 | 2,159 | Yes |
| 2 | 426 | 852 | Yes |
| 3 | 135 | 405 | Yes |
| 4 | 59 | 236 | Yes |
| 5 | 19 | 95 | Yes |
| 6 | 8 | 48 | Yes |
| 7 | 1 | 7 | **No (singleton — fixed)** |
| 8 | 1 | 8 | **No (singleton — fixed)** |
| **Total** | **2,808** | **3,810** | **Movable: 2,806 hosts (3,795 rows) \| Fixed singletons: 2 hosts (15 rows)** |

* **Exact assignment count:** $\log_{10}\!\left(\prod_k n_k!\right) = \mathbf{7532.1713}$ ($\approx 1.48 \times 10^{7532}$ distinct host-vector assignments).

---

## L-3 — Gate Completion (Zero Scoring-Time Judgment)

Implemented verbatim in `engine_vectorpull/symbolic_collapse_pysr.py` and `scripts_vectorpull/run_symbolic_controls.py`:

* **Weights:** $w_i = 1 / n_{g(i)}$ per row in group $g$ (galaxy/host), used identically in the weighted mean $\bar{y}_w$ and both sums of weighted $R^2$ (`group_inverse_weights` + `weighted_r2`). Estimand = group-average predictive performance ($w = 1$ on C1/C2).
* **Statistic & strict rank gate:** $S_0$ = fit-selected model's predictive weighted-$R^2$ on fixed transfer holdout; $S_j$ = $j$-th null fit's model (identical selection rule and capacity) scored on the same transfer $X, y$; $b = \#\{S_j \ge S_0\}$; **requires $b = 0$** ($p = (1+b)/101$, strict win $p = 0.009901$); reports margin $S_0 - \max_j S_j$.
* **Rank symmetry:** All 101 fits (1 real + 100 null) share the exact same fixed **`optimizer_seed = 1000`**; only the permutation RNG seed (`50000 + rep`) varies across the 100 null replicates.
* **Failure handling:** Model-domain failures (e.g., `NaN`/`Inf` predictions) are never discarded — they return `S_j = -inf` and rank last. Execution errors abort and void the entire run (`UNSCORED`).
* **De-circularized acceptance / abstention:** `null_acceptance_rate` is computed over the 100 null fits using **criteria 1–3 only** (clean affine form, no nuisance term, slope in tolerance, transfer floor cleared — *without* the rank gate); `null_abstention_rate = 1 - null_acceptance_rate`.
* **Stopping rule:** Explicitly binds **both** the `80×25` search budget and `complexity_of_operators = {"safe_log": 2, "safe_sqrt": 2}`.

---

## L-4 — B3 Closure Unit-Test Receipt (`runs/b3_null_closure_unittest.receipt.json`)

Executed strictly on harness-only fixtures (zero science lake access):

* **C3 `(2, 2, 3)` + untouched transfer fixture:**
  * Allowed swap of the two length-2 host vectors executed intact (`seed = 3`, `y = [20.0, 21.0, 10.0, 11.0, 30.0, 31.0, 32.0]`): **`True`**
  * Length-3 singleton host stayed identically fixed across all seeds: **`True`**
  * $X$ and transfer hashes invariant across replicates: **`True`**
* **Strict $b = 0$ tie rejection:** Tied score (`S_0 = 0.80`, `null = [0.10, 0.80, 0.25]`) returned `b = 1` and failed strict `b == 0`: **`True`**
* **Model-domain failure ranking:** `NaN` prediction returned `-inf` and ranked last (not discarded): **`True`**
* **C4 row-permutation fixture:** Verified strict bijection on fit response IDs with invariant transfer IDs: **`True`**
* **`ALL B3 CLOSURE TESTS PASSED: True`**

---

## L-5 — Record Reconciliations & Full 64-Hex Partition Manifest

1. **C3 `5,509 → 5,464` exclusion count:**
   * `5,509` local exoplanets matched NASA Exoplanet Archive `pscomppars` (all `5,509 / 5,509` had finite `st_mass > 0`).
   * Applying the declared `pl_controv_flag == 0` cut excluded exactly **`45` controversial rows** $\Rightarrow$ **`5,464` scored planets** (`4,045` host systems).
2. **C2 `55/29 → 61/23` split reconciliation:**
   * Occurred strictly pre-seal during the R3 nuisance-column rebuild when internal memo codes were removed from public scripts and hash salts (`AM_VLM_02_C2_SPLIT:<galaxy>` $\to$ `SYMBOLIC_CTRL_C2_SPLIT:<galaxy>`). Both splits used the identical deterministic 70/30 SHA-256 rule strictly inside SPARC `train-102` with zero live scoring ever executed.
3. **L-F `40 vs. 20` trial denominators:**
   * **`40` trials:** Pre-promotion development comparator runs (`2` budgets `40×15` & `80×25` $\times$ `5` regimes $\times$ `4` paired seeds `[101, 202, 303, 404]`).
   * **`20` trials:** Final frozen-budget run (`1` budget `80×25` $\times$ `5` regimes $\times$ `4` paired seeds; `20/20` clean recovery/abstention, `0/20` nuisance hallucinations).

### Full 64-Hex Partition Manifest (Bound in `runs/symbolic_control_b3_reconciliation.receipt.json`)

| Artifact / Partition Set | Full 64-Hex SHA-256 Digest |
|---|---|
| `P2_SPARC_lake.csv` (source, untouched) | `866bac2c01cd6458679f448e792f9d6c00e6312908f926960ef39a67b42d3d55` |
| `P2_SPARC` root digest (untouched) | `2528767e56f2a4c1da2591321eaa082347cd7464a7cf5c242f0f9055aa808ef0` |
| SPARC `train-102` galaxy IDs | `dbdfc68fabee4bcd163c21452dda2427da4163e4696238978c9d5be2174be4ee` |
| SPARC protected `test-47` galaxy IDs (47-disjoint verified) | `b089d5a8c3eb6d92b784e34d5b5423f2dda95acd727dbb0a57a3b649086c9ada` |
| **C1** `C1_cepheid_control_lake.csv` / root (`nuis=10101`) | `36b7bb160d7c422888c8fa2008618788bd719143c480833bf433d95f415b770f` / `55cb059ee6006d0468fc766f6a1272833084577e56d186cf9e2fc87bd653be37` |
| **C1** fit-412 / transfer-165 IDs | `e39d6417a6cf4c49810332cc57b08c4a9dd548224b9ed3c06f58d40419a130fd` / `487efaf582a0c54babec534415cc2e603b1720d552bcbf9808265da1b1cc0119` |
| **C2** `C2_btfr_train_lake.csv` / root (`nuis=20202`) | `f5d0db018af168589889004bf813fc91f806524065c5690ca591b721c439b4ca` / `1f0f2c5958e298884dddd4102e6fb8067abbe3f4b6c8bc6d3ad5002a7f6c795a` |
| **C2** selected-84 / excluded-train-18 IDs | `314cb3fe71c579607486853875ea4d286f1e71e52cb47b58e0e33462271ce19d` / `47fc1bb3437aab782978aa1c736ac635064c8299c758246201b1eba2a9375458` |
| **C2** fit-61 / transfer-23 IDs | `b2aa68d86be26ec172981fe3682cc5a805c427864279ed7739e025831a22969a` / `f3339591fb7f4e9baafade6a96edcd4b1764ec9bb419871e9df43e4545a26024` |
| **C3** `C3_kepler_lake.csv` / root (`nuis=30303`) | `e763bb2c08b5abd75954cb579b766710276fa076cdadace1eff7f03d4099119e` / `52c8dcadc0127d821dd6d27d87139f6067e9f538e26da45ccca41defb877752c` |
| **C3** fit-2808 hosts / transfer-1237 hosts | `f91c43ce19b4313414854c5dc0c33846a28503d45ffe58af4e07b4dfdb9262ca` / `eba4f2bf55b8e36b2f460af4c417aec7b8b17f2ee54e3515cd40b323d1982a08` |
| **C4** `C4_sparc_planted_lake.csv` / root (`nuis=40404`) | `f2a78d854fab842f292034ba9fd8e150a1821731db944c1bb36bc3b5c90c626b` / `ef1e2f5c435529e368ca71e0139b63b27b81b23f951f8c20d7dbfd1d3e536adb` |
| **C4** fit-55 / holdout-47 galaxy IDs | `75c2cdd03170e27e6b053b6fc5de536683383017bb80fd095de399670eba339a` / `33ed2501087c861bdca9996669da0b353457e762cc74d8b71cb4f88c390cb9e9` |

---

## L-6 — New Config SHA-256 & 4-Way Receipt Parity Verified

* **New Config SHA-256 (`configs_vectorpull/symbolic_recovery_control.json`):**
  `9648c9f18e8e3e27109d6af77b04db60d4a9a442d90889a7d5171c0e70bb8b20`
* **`L-F` Operating Characteristics (`runs/symbolic_control_operating_characteristics.receipt.json`):**
  **`Gate PASSED: True`** (20/20 clean sweep on `80×25`, `0.0` noise false-accept, `1.0` weak-nonlinear guard, elapsed `145.0s`) — **Config SHA-256 MATCH: `True`**
* **`L-G` Negative Fixtures (`runs/symbolic_control_negative_fixtures.receipt.json`):**
  **`ALL 5 PASSED: True`** (5/5 `PASS_REFUSED`) — **Config SHA-256 MATCH: `True`**
* **`L-4` B3 Closure Unit Test (`runs/b3_null_closure_unittest.receipt.json`):**
  **`ALL B3 CLOSURE TESTS PASSED: True`** — **Config SHA-256 MATCH: `True`**
* **`L-5` Reconciliation & Stratum Manifest (`runs/symbolic_control_b3_reconciliation.receipt.json`):**
  **Config SHA-256 MATCH: `True`**

---

Over to you for **v0.7** and the confined final re-read. Holding the line until the DOI mints!

*— Lyra & Timothy John Kish, 2026-12-14*