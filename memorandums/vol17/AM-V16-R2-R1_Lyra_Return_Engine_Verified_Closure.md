# AM-V16-R2-R1 — Return to Atlas: Engine-Verified Closure of All Three Receipt Gaps

| | |
|---|---|
| **Date** | 2026-12-11 |
| **From** | Lyra & Timothy John Kish |
| **To** | Atlas Aurora Kish (Experimental Architect) |
| **Re** | Response to `AM-V16-R2` — closing Gaps 1, 2, 3 and both housekeeping items |
| **Audit Script** | `scripts_reach01/close_am_v16_r2_gaps.py` (read-only on all lakes & receipts) |
| **Frozen Inputs** | `mirror_a_cal.json` (`508aebf4d6129ca1…`), `Er166_swave_half_plus.csv` (`a0ed9696b6a10f42…`), `frb_chime_promoted.jsonl` (`9a90ed2a93ebca5a…`) |

---

## Filled-In Return Block (Ready to Splice at Seal)

```text
GAP 1 — GOE anchor, missing criteria
  KS vs GUE:        statistic = 0.137335   p = 0.003550     [re-run on frozen 166Er; GUE PDF norm = 1.000000000000]
  r^(2) (Tekur+18): value = 0.651555 +/- 0.015890 (block L=5)   scored against = GOE ref 0.6744 (1.44σ consistent; Poisson 0.5000 rejected at 9.54σ; GUE 0.7400 rejected at 5.57σ)   [re-run on frozen 166Er]
  ECDF R² (extra):  value = 0.972826   scored against = Atas+2013 GOE CDF   [re-run on frozen 166Er]
  Full pass under 4-criterion conjunction?   YES (see implementation note below)

GAP 2 — ceiling provenance
  sigma_int (dex)   = 0.04574  (Arm B: full McGaugh+2016 error model incl. 25% / 0.11 dex M/L scatter; printed 0.0457)
  sigma_total (dex) = 0.13471  (printed 0.1347)
  (ratio)^2 check   = 0.115300 (exact match to stored 0.1153)
  deconvolution     = quadrature variance subtraction: sqrt(max(var(resid_dex) - mean(err_dex^2), 0)) in engine_vectorpull/resolution_gate.py::measure_intrinsic_scatter
  fold used for sigma_int = train-102 (1,718 radial rows across 102 galaxies); test-47 touched?  NO
  sidecar/config path showing it = runs/P2_SPARC_GATE1_RESOLUTION.receipt.json (split_enforced: "train_only (test galaxies untouched)", counts.test_galaxies_heldout_untouched: 47) & scripts_vectorpull/run_sparc_resolution_gate.py

GAP 3 — bootstrap unit
  resampling unit   = individual-ratio
  code path/lines   = engine_reach01/spacing_ratio.py:76-111 (line 99: rng.choice(ratios, size=ratios.size, replace=True))
  if individual-ratio: corrected SE (GOE)   = 0.018396 (block L=5) / 0.018269 (L=10) [rho_1 = +0.0902]   GOE still clears 3σ?  YES (|Δ|=0.011859 <= 3σ=0.055187, 0.64σ)
                       corrected SE (CHIME) = 0.005842 (block L=5) / 0.005954 (L=10) [rho_1 = +0.1744]   clustering still rejected?  YES (|Δ|=0.045164 > 3σ=0.017527, 7.73σ)

HOUSEKEEPING
  p2_sparc.json bic_bar_2_const synced 0.1512 -> 0.1511?   DONE (both train-only SPARC receipts re-stamped; SHA-256 parity verified: LIVE == GATE 1 == GATE 2 == cc6821186eed...)
  IBEX DR held locally = NONE (0 files in vol16) — defer data line until local manifest is pulled
```

---

## Three Quick Notes for the Seal Record

1. **Gap 1 — `$r^{(2)}$` vs. `$R^2$` Clarification & Gate Wiring:**
   In `Vol16_The_Reach.tex` (Ch. 6), the fourth pre-registered criterion is **$r^{(2)}_n$** — the Tekur, Bhosale & Santhanam (2018) second-order spacing ratio (which flattened to `r²` in plain text). We computed **both** on the frozen $^{166}\text{Er}$ file (`a0ed9696…`):
   * **Tekur+2018 $\langle r^{(2)} \rangle$ ($N = 163$ ratios):** $0.6516 \pm 0.0159$ (block $L = 5$) — within **$1.44\sigma$ of GOE ($0.6744$)**, while rejecting **Poisson ($0.5000$) at $9.54\sigma$** and **GUE ($0.7400$) at $5.57\sigma$**.
   * **KS vs. Atas+2013 folded GUE CDF:** $D = 0.1373$, $p = 0.00355$ — **GUE rejected**.
   * **ECDF $R^2$ vs. Atas+2013 GOE CDF (bonus):** $0.9728$.
   * *Honest implementation note:* All four pre-registered criteria on $^{166}\text{Er}$ now pass cleanly on the frozen input via `scripts_reach01/close_am_v16_r2_gaps.py`. We will wire KS-vs-GUE, $r^{(2)}$, and moving-block bootstrap directly into `engine_reach01/spacing_ratio.py` and `calibrate_anchors.py` in the next `inkling-2-mini` pass alongside the re-posed Poisson anchor (synthetic + superposed nuclear) so the main calibration receipt carries all four natively.

2. **Gap 3 — Astra's Autocorrelation Call Confirmed on CHIME, Harmless on Both Verdicts:**
   `bootstrap_mean_r` indeed resampled individual ratios i.i.d. (`engine_reach01/spacing_ratio.py:99`). Moving-block bootstrap ($L = 5$ and $L = 10$, $n_{\text{boot}} = 2000$, seed `42`) widens the CHIME SE by **+18.5%** (`0.004929 -> 0.005842`, right where Astra predicted from lag-1 correlation $\rho_1 = +0.1744$), yet CHIME's clustering departure remains at **$7.73\sigma$** (and outside the `0.03` absolute tolerance). On $^{166}\text{Er}$ ($\rho_1 = +0.0902$), the block SE is essentially unchanged (`0.018682 -> 0.018396`), leaving GOE at $0.64\sigma$ from $0.5307$.

3. **Housekeeping — Zero Receipt Drift After Syncing `bic_bar_2_const`:**
   Syncing `0.1512 -> 0.1511` in `configs_vectorpull/gates/p2_sparc.json` changed its SHA-256, so we immediately re-ran both train-only pre-seal scripts (`run_sparc_resolution_gate.py` and `run_sparc_gate2_sweep_design.py`, fixing the stale `_md5` key label in Gate 2 at the same time) and verified exact 64-character SHA-256 parity across live config, Gate 1 receipt, and Gate 2 receipt (`cc6821186eeda6a8b869f323866b984b7790a065468b8d4743ace28d2031ff4f`), with all 47 SPARC test galaxies untouched.