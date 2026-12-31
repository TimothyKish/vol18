# AM-VLM-02 — The Symbolic Recovery Control: Pre-Registration (DRAFT v0.3 — NOT SEALED)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **Programme** | KishLattice Geometric Harmonic Spectroscopy — Vector Pull lifecycle |
| **Intended home** | Vol 17, Part I (the pull's continuing leg) |
| **Status** | **DRAFT v0.3 — not frozen, not sealed.** All §5 decisions **LOCKED**. One pre-seal item remains: the **PySR scored-run knobs** must be surfaced and frozen (Lyra, on toolchain stand-up — see AM-VLM-02 marching orders). When those land → v0.4 → referee read → DOI. |
| **Lineage** | Follows AM-VLM-01 (Sheet Music Protocol / Vector Pull). Extends, does not replace, the sealed Vol 16 Part I SPARC pre-registration. |
| **Changes v0.2 → v0.3** | §5.4 **LOCKED = Option B** (install PySR + Julia; PySR is the single control arbiter, gplearn demoted to non-scoring plumbing). §5.3 bless rule **LOCKED**. §5.2 lake source locked; `M_star` presence delegated to Lyra's build report (primary/fallback rule pre-stated). §3.1 split into *scored knobs (PySR, pending surface)* vs *shake-out knobs (gplearn, known)*. Reproducibility pin added. |

---

## 1. The gap this closes

Volume 15's Gate 3 recovered the Leavitt period–luminosity slope from real Gaia DR3 Cepheids
unforced — but through the pull pipeline's **regression arm**. The genuinely novel organ, the
**free-form symbolic search** (no seeded form) that would ever "derive something new," has **not yet
been shown to recover a known law from real data**. The programme's cross-family referee flagged this
directly: *add an end-to-end symbolic recovery control before relying on the symbolic arm.*

Until the symbolic arm passes a known-answer control, we cannot honestly trust it when it later
reports either "nothing resolvable" or "here is a form you did not give me" on an unknown or broken
law. This pre-registration is that control. It is **instrument validation, not discovery** — no new
physics is claimed by recovering a textbook law; the point is to earn the right to believe the
*search* on a question whose answer we cannot pre-write.

**The distinction that makes this non-trivial.** The regression arm is *handed the form* and fits its
coefficients; passing Gate 3 says only that the slope is in the data. The symbolic arm is handed a
function set and free rein. Recovery means the free search **independently lands on the clean law and
its complexity penalty kills the decorations** — it is not a re-run of the regression. That
convergence-and-stop behaviour is exactly what has never been demonstrated on real data, and exactly
what C1–C3 test.

---

## 2. The question, and the graduated bless rule

**Question.** Does the free-form symbolic search, run cold with its complexity penalty and scramble
null, (a) recover a known law unforced, (b) *stop there* rather than hallucinate spurious extra
terms, and (c) go silent on scrambled data?

Three known-answer controls, pre-registered **together** and frozen before any run, each scored once:

- **C1 — Cepheid / Leavitt (PRIMARY, arm-isolation).** Same vetted P1b lake as Gate 3; the *only*
  thing changed from the passed regression control is the engine arm. Hard gate.
- **C2 — Baryonic Tully–Fisher (generalization, scaling relation).**
- **C3 — Kepler's third (generalization, dynamical law, different domain entirely).**

**Bless rule — LOCKED (§5.3):**
- **C1 fails** → symbolic arm **not trusted** on any unknown; the pull's symbolic verdicts are held.
  (A real, publishable finding about the engine.)
- **C1 passes, C2/C3 fail** → symbolic arm trusted **only on Cepheid-like data**; reach bounded in
  writing, generalization failure reported as a domain limit.
- **C1 + C2 + C3 all pass** → symbolic arm **blessed for unknown targets**, and only then is the
  sealed SPARC RAR discriminating run (Vol 16 Part I) read as a free-form symbolic verdict.

**Backend scope — simplified by §5.4.** With Option B, **PySR is the single arbiter**: the control
runs and the scored SPARC verdict use the same engine under the same frozen knobs. No cross-backend
inheritance question remains. gplearn is retained only as a non-scoring local shake-out and may never
produce a blessed verdict.

C1/C2/C3 may run **in parallel** once sealed — all three are frozen in advance, so there is no
post-hoc selection to guard against. "C1 first" is logical primacy, not a temporal gate.

---

## 3. Shared protocol (binds all three controls)

1. **No-tuning rule — frozen knobs.**
   - **SCORED (PySR — the arbiter):** `binary_operators`, `unary_operators`, `niterations`,
     `populations`, `maxsize`, complexity/parsimony, `elementwise_loss`, and `model_selection` are
     **frozen before any run** and **identical** across C1/C2/C3 and every scramble null.
     **`[PENDING SURFACE — Lyra, L2]`** — these come from the scored path
     (`symbolic_collapse.py :: collapse_select_and_score` / `pull_engine.py` step 5) once the PySR
     toolchain is stood up; Atlas freezes them into v0.4. No value here is tunable per-control.
   - **SHAKE-OUT (gplearn — non-scoring, for plumbing only, already known):** operators
     `(add, sub, mul, div, log, sqrt)`, `maxsize=12`, `population=1000`, `generations=12`,
     `parsimony=0.01`, `const_range=(-5,5)`, `init_depth=(2,4)`, loss = MAE. Used only to dry-run the
     harness; its output is **never** a verdict and never blesses.
   - No law-aware seeding under either backend: the search is never handed the known form, the known
     slope, or a hint of it.
2. **Log-space features + expressibility check.** Features offered **pre-logged** (as Gate 3 offered
   `log10_P`), so each known exponent becomes a linear coefficient the free search must find. The
   function set can *express* each target, so a non-recovery is an arm failure, not a representation
   artifact:
   - Leavitt `M = a·log P + b` → linear in `log P`. ✓
   - BTFR `log M_bar = 4·log v_flat + c` → linear in `log v_flat`. ✓
   - Kepler `log T = 1.5·log a − 0.5·log M_star + c` → linear in `(log a, log M_star)`. ✓
   Targets expressed in `log10(·/1e9)` units where needed so intercepts stay in range.
3. **Scramble null.** Identical full-capacity search on data whose feature→target pairing is destroyed
   (row/phase scramble, reps 1000, seed 0). The best score the search reaches on scrambled data **is
   the bar**. "Recovered" = beats the scramble bar by the pre-set margin **and** holds out-of-sample.
4. **Freeze proof.** Model state hashed pre/post-freeze (`H_pre == H_post`); seeds fixed; every input
   SHA-256'd; append-only sidecar; a mismatch voids the run.
5. **Reproducibility pin.** The receipt records `pysr.__version__`, the Julia version, and the
   `SymbolicRegression.jl` version. A scored run under an unrecorded toolchain is void.
6. **Score-once.** Each control scored exactly once behind the sealed DOI. No re-fit, no re-gate.
7. **Transfer.** Where a held-out split exists, the recovered form is re-tested unchanged on it; a
   form that does not transfer is sample-specific, not a recovery.
8. **Falsification (equal weight, pre-accepted).** A control **fails** if the search (i) does not
   recover the known form/constant within tolerance, (ii) recovers it but the recovery dies on
   scramble, (iii) adds spurious terms that survive the complexity penalty (hallucination), or
   (iv) fails to transfer. Any of these is a clean, recorded verdict about the engine.

---

## 4. The three controls

### C1 — Cepheid / Leavitt  *(primary; arm-isolation)*  — **lake FROZEN**
- **Known law.** `abs_W_G = a·log10_P + b`, reference slope `a ≈ −3.3533` (Gate-3 value) — a
  known-answer check, **not** seeded to the search.
- **Lake (sealed).** `lakes_vectorpull/P1b_Gaia_Cepheids_Wesenheit/lake/sealed/P1b_lake.csv`
  - CSV SHA-256 `0DB94B1B8357AC4866820FD73D5D1D8F978D6835486FA7AAD0E93FE3144E6BAA`
  - lake root digest `5aa9c0e98716eec815ab2f21600b990ef6d4772131cf60841ec88f176c48054f` (sealed 2026-12-10T04:45:03Z)
  - config `configs_vectorpull/p1b_cepheids_wesenheit.json`; cuts `DCEP`, `FUNDAMENTAL`, `ruwe<1.4`,
    `parallax_over_error>10`; parallax ZP `−17 µas` (Lindegren+ 2021)
- **Features.** `X = [log10_P]` **only**. `abs_W_G` ingredients (`phot_g_mean_mag`, `bp_rp`,
  `parallax`, `W_G`) must **never** enter X — the config's Check-B self-test (exact linear combo →
  R²=1.0) proves the leakage gate fires if they do. Target `y = abs_W_G`.
- **Recovery criterion.** Linear form, slope within tolerance of `−3.3533`, **no surviving
  higher-order terms**, beats scramble, transfers to a held-out Cepheid split. `R² ≥ 0.50`, leakage
  threshold `0.99`. Decisive test = (b)/(iii): the free search must *stop at the line*.

### C2 — Baryonic Tully–Fisher  *(generalization)*  — **firewall LOCKED (§5.1)**
- **Known law.** `log10 M_bar = s·log10 v_flat + c`, reference slope `s ≈ 4`.
- **Lake (native, sealed SPARC).** `lakes_vectorpull/P2_SPARC/lake/sealed/P2_SPARC_lake.csv`
  (root digest `2528767e56f2a4c1da2591321eaa082347cd7464a7cf5c242f0f9055aa808ef0`), **restricted to
  `split=='train'`** — 102 galaxies, **84 with `Vflat_kms>0`** (clean-BTFR cut). The **47 test
  galaxies are hard-excluded by the `split` column** and never read; the exclusion is hashed into the
  receipt. This is the firewall.
- **Features.** `X = [log10_Vflat]`; target `y = log10(M_bar/1e9)`,
  `M_bar = 0.5·L36_1e9 + 1.33·MHI_1e9` (Υ⋆=0.5 at 3.6 µm, He-corrected gas) — a **declared derived
  target**, same pattern as `abs_W_G`. `Vflat` must not enter the target; `L36`/`MHI` must not enter
  X (kinematic vs photometric/HI → no ingredient leakage).
- **Recovery criterion.** Linear-in-log form, slope within tolerance of `4`, beats scramble,
  transfers. `L36_1e9>0`, `MHI_1e9≥0` hold for all 102 train galaxies.

### C3 — Kepler's third  *(generalization; out-of-domain)*  — **source locked; `M_star` reported at build (§5.2)**
- **Known law.** `log10 T = (3/2)·log10 a − (1/2)·log10 M_star + const`.
- **Lake.** Local **P-Series exoplanet data** (no new external pull): sources
  `P-Series/P2_OrbitalRadius/lake/p2_orbital_radius_source.csv` and
  `P-Series/fresh_exoplanets_raw.jsonl` (period `T`, semi-major axis `a`). Lyra reports at build
  whether a stellar-mass column is present:
  - **Primary (if `M_star` present):** recover `a³/M_star` — features `[log10_a, log10_M_star]`.
  - **Fallback (if absent):** per-star `T² ∝ a³` — feature `[log10_a]`, reported as reduced form with
    its domain caveat.
  - **Excluded:** `K-Series/K1_KeplerRotation` is *stellar rotation*, not planetary dynamics.
- **Recovery criterion.** Recover the `3/2` exponent on `a` (and `−1/2` on `M_star` in the primary
  form) within tolerance, beat scramble, transfer across systems.

---

## 5. Decisions — ALL LOCKED

**5.1 — TF leakage firewall. ✅ LOCKED.** Native to the sealed SPARC lake's `split` column: C2 runs on
`split=='train'` (102 galaxies, 84 with `Vflat>0`), 47 test galaxies hard-excluded. No independent
sample, no new pull, RAR test fold provably untouched.

**5.2 — Kepler data source. ✅ LOCKED.** Local P-Series exoplanet data. `M_star` presence is reported
by Lyra at lake construction and selects primary (`a³/M_star`) vs fallback (`a³`) per the pre-stated
rule above — not a free parameter, a declared branch.

**5.3 — Bless rule. ✅ LOCKED** as §2 (C1 hard gate; C1-only = Cepheid-bounded trust; all-three =
broad bless).

**5.4 — Backend. ✅ LOCKED = Option B.** Install **PySR + Julia**; PySR is the single control arbiter,
so the control and the sealed SPARC verdict run on the same engine under the same frozen knobs. gplearn
is retained only as a non-scoring local shake-out. Consequence: the **PySR scored-run knobs must be
surfaced and frozen before seal** (L2), and the toolchain versions are pinned into the receipt (§3.5).
Founder's ruling, 2026-12-14: install the toolchain, shore up this test and future tests.

---

## 6. Remaining pre-seal item

Exactly one, and it is a setup prerequisite, not a decision: **surface the PySR scored-run knobs**
(§3.1, Lyra L2) so Atlas freezes them into v0.4. Lyra also reports the Kepler `M_star` column at build
(§5.2 branch) and confirms the P1b / P2_SPARC seals are intact. All lake construction and toolchain
stand-up is GO; **scored runs HOLD until the DOI mints.**

---

## 7. What sealing this authorizes

Once the PySR knobs are frozen (v0.4) and the referees (Mondy, Astra) have had their pre-seal read,
this document is frozen and a DOI is minted. **That seal permits C1/C2/C3 to run — in parallel, on
PySR.** Their verdicts fill Vol 17 Part I. Only if the bless rule returns "blessed for unknowns" does
the sealed SPARC RAR run get read as a free-form symbolic verdict — and because PySR is now the single
arbiter, that verdict inherits the control directly. Only after *that* does any unknown or broken-law
target become a candidate. We follow the course: control, then the first unknown, then the reach for
something new.

— Atlas Aurora Kish, 2026-12-14 (draft v0.3 for team review)
