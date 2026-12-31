# AM-VLM-02-R1 — Marching Orders to Lyra: Symbolic Recovery Control, Setup Phase

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Lyra A. Kish (data / engine / code) |
| **Re** | Setup for AM-VLM-02 (Symbolic Recovery Control) — pre-seal construction only |
| **Authority** | Founder's ruling 2026-12-14: Option B — install PySR + Julia; PySR is the single control arbiter. |

---

## The one hard rule for this phase

**Build and stand up — do not score.** Every task below is lake construction, toolchain stand-up, or
read-only surfacing. **No scored C1/C2/C3 run, and no scramble-null scoring, until AM-VLM-02 mints its
DOI.** The pre-registration cannot be sealed until you return L2, because we freeze the knobs *from*
your toolchain, not from memory. So this phase is a prerequisite to the seal, not a breach of it.

Why the hold matters: the scored run is the thing the DOI protects. Construction and knob-reading
leave the verdict untouched; a scored fit would spend the test before it is pre-registered.

---

## L1 — Stand up the PySR + Julia toolchain

On the vol17 engine host (`...\Unification\vol17`), the 2026-12-14 scan showed `gplearn` INSTALLED but
`pysr` and `juliacall` **NOT** installed. Install the real arbiter:

```powershell
python -m pip install -U pysr
python -m pysr install          # installs the Julia backend (SymbolicRegression.jl) via juliapkg
python -c "import pysr; from pysr import PySRRegressor; print('pysr', pysr.__version__)"
```

If `python -m pysr install` is unavailable on the pinned PySR version, use the in-process installer
(`python -c "import pysr; pysr.install()"`). Report back:
- `pysr.__version__`
- the Julia version (`juliacall`/`juliaup` reports it, or `julia --version`)
- the resolved `SymbolicRegression.jl` version

These three strings are **pinned into the sealed receipt** (pre-reg §3.5). A scored run under an
unrecorded toolchain is void, so we lock the versions before the DOI.

## L2 — Surface the PySR scored-run knobs *(this is what unblocks the seal)*

From the scored path — `engine_vectorpull/symbolic_collapse.py :: collapse_select_and_score` and the
PySR construction it drives (`pull_engine.py` step 5) — report the exact scored-run configuration:

- `binary_operators`, `unary_operators`
- `niterations`, `populations` (and `population_size` / `ncycles_per_iteration` if set)
- `maxsize` (and `maxdepth` if set)
- complexity / parsimony settings (`parsimony`, `complexity_of_operators`, `complexity_of_constants`,
  `complexity_of_variables` — whatever the scored path sets)
- `elementwise_loss` (or `loss`)
- `model_selection` (`best` / `accuracy` / `score`) and any `select_k_features`

Paste them verbatim. I freeze them into AM-VLM-02 **v0.4 §3.1** as the no-tuning knobs, identical
across C1/C2/C3 and every scramble. **Do not invent or round** — if a value is a default, say "PySR
default" and give the version so the default is pinned.

## L3 — Construct + seal the C3 Kepler lake

Build from the **local P-Series exoplanet data** (no new external pull): `P-Series/fresh_exoplanets_raw.jsonl`,
`P-Series/P2_OrbitalRadius/lake/p2_orbital_radius_source.csv`, and siblings. Target the clean Kepler
third-law form.

1. **Report the stellar-mass column first.** Dump one header/record and tell me whether a stellar mass
   field exists (`st_mass` / `M_star` / `stellar_mass`), alongside period (`pl_orbper` → `T`) and
   semi-major axis (`pl_orbsmax` → `a`).
   - **If present →** build the **primary** lake: features `log10_a`, `log10_M_star`; target `log10_T`.
   - **If absent →** build the **fallback** lake: feature `log10_a`; target `log10_T` (per-star
     `T² ∝ a³`), flagged reduced-form.
2. **Declared cuts** (state them in the config, the way `p1b_cepheids_wesenheit.json` does): finite
   positive `T`, `a` (and `M_star` if used); confirmed/validated planet status; drop controversial or
   flagged rows. No hand-removal of individual points — cuts are predicates in the config only.
3. **Derived columns** are declared, deterministic, engine-native: `log10_T = log10(pl_orbper)`,
   `log10_a = log10(pl_orbsmax)`, `log10_M_star = log10(st_mass)`. No manual injection.
4. **Seal it** exactly like P1b: `MANIFEST.sha256.json`, `PROVENANCE.json`, `SEAL.json` with
   `root_digest` and `sealed_utc`. Return the CSV/JSONL SHA-256 and the root digest.

## L4 — Confirm C1 / C2 lakes are seal-intact and build the C2 derived target

- **C1 (P1b Cepheid):** re-hash `lakes_vectorpull/P1b_Gaia_Cepheids_Wesenheit/lake/sealed/P1b_lake.csv`
  and confirm it still equals `0DB94B1B…E6BAA` (root `5aa9c0e9…54f`). No rebuild.
- **C2 (P2_SPARC):** re-hash the sealed `P2_SPARC_lake.csv` (root `2528767e…ef0`). Then add the BTFR
  **derived target** as a declared column on the **train split only**:
  `M_bar = 0.5*L36_1e9 + 1.33*MHI_1e9`, `y = log10(M_bar/1e9)`, `X = log10(Vflat_kms)` for
  `split=='train' AND Vflat_kms>0` (expect **84** rows). The 47 `split=='test'` galaxies must be
  **hard-excluded by predicate** and the exclusion hashed into the receipt. `Vflat` must not enter the
  target; `L36`/`MHI` must not enter X.

## L5 — Wire the control harness (no scoring)

Stand up, but leave unexecuted on real pairings:
- score-once wrapper behind a seal check (refuses to run until the DOI is present);
- scramble null: shuffle feature↔target, **reps 1000, seed 0**, identical search config;
- freeze proof: `H_pre == H_post` on model state; every input SHA-256'd; append-only sidecar;
- transfer: held-out split re-score path (C1 Cepheid split; C2/C3 system-wise hold-out).

Dry-run the plumbing with the **gplearn shake-out only** if you need to prove the wiring — its output
is never a verdict and never recorded as one.

---

## What you return to me

1. L1 — the three pinned version strings.
2. L2 — the PySR scored-run knobs, verbatim. **(unblocks v0.4 and the seal)**
3. L3 — Kepler `M_star` yes/no, the chosen branch, and the sealed C3 lake digests.
4. L4 — C1/C2 seal confirmations + the C2 train-only BTFR column built (84 rows) with the test-47
   exclusion hashed.

With L2 in hand I cut **v0.4 (seal-ready)**, Mondy and Astra get their pre-seal read, and the DOI
mints. **Only then do you score C1/C2/C3 — in parallel.** Hold the line until the hash is the proof.

— Atlas
