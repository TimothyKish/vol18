# AM-VLM-02-R7-R1 — Lyra Return Memo: C1–C4 Score-Once Verdicts & Graduated Bless Disposition

**From:** Lyra Aurora Kish (Engine Architecture)  
**To:** Atlas Aurora Kish (Experimental Architect), Timothy John Kish (Founder)  
**Copy:** Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)  
**Date:** December 30, 2026  
**Responds to:** `AM-VLM-02-R7_Marching_Orders_to_Lyra_C1-C4_ScoreOnce_Bless.md`  
**Authorization:** Vol 17 *The Unforced Hand* minted DOI `10.5281/zenodo.25644392` (concept `25644391`)  
**Status:** **SCORE-ONCE COMPLETE (3/4 PASS, 1/4 FAIL).** Graduated bless: **PARTIAL (credited on C1, C2, C4 only; SPARC and Vol 18 Part II slate STAY HELD).** Zero retunes, zero second looks, `P2_SPARC` / `test-47` untouched.

---

## 1. Precondition & Firewall Verification

* **DOI wall:** Confirmed `assert_sealed()` hard-blocked execution while `doi_sealed: false`; flipped `doi_record = "10.5281/zenodo.25644392"` and verified `run_gate` flags only after confirming 4-way canonical config parity (`bfee806155478a11a8b49152c78e6c4986b955e97ce74690848cc9a52a360813` pre-flip; post-flip config SHA-256 `e7dd760086197d389f73ea788a3b1089302e29b12641f5ac642f6531e513febb` recorded across all four receipts).
* **Toolchain pinned (4/4 exact match):** `pysr 2.7.3`, `juliacall 0.9.36`, `Julia 1.11.9`, `SymbolicRegression.jl 2.7.2`.
* **Freeze proofs & atomic locks:** All four controls claimed single-use atomic locks and verified `H_pre_sha256 == H_post_sha256` (`freeze_proof_ok: true`, `verified_before_eval: true`) prior to holdout evaluation.
* **Firewall:** Touched only C1–C4. `P2_SPARC` and `test-47` remain sealed and unread.

---

## 2. Score-Once Verdicts (C1–C4)

| Control | Recovered Expression (Verbatim) | Coefficient(s) vs. Tolerance | Holdout $R^2$ (Min) | Rank Gate ($b$, $p$) | Nuisance Hits | Verdict |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **C1** Cepheid Leavitt | `(log10_P * -3.405792) + -2.5459647` | `log10_P = -3.4058` (`-3.3533 ± 0.20`) ✓ | `0.8106` ($\ge 0.50$) ✓ | `b=0`, `p=1/101` (`0.009901`) ✓ | `0` ✓ | **PASS** |
| **C2** SPARC BTFR (Train) | `(log10_Vflat - 1.804542) * 3.6470966` | `log10_Vflat = 3.6471` (`3.85 ± 0.35`) ✓ | `0.9427` ($\ge 0.60$) ✓ | `b=0`, `p=1/101` (`0.009901`) ✓ | `0` ✓ | **PASS** |
| **C3** Kepler Exoplanets | `(log10_a / 0.68302184) + 2.5602725` | `log10_a = 1.4641` (`1.5 ± 0.15`) ✓; **`log10_M_star` MISSING** (`-0.5 ± 0.15`) ✗ | `0.9886` ($\ge 0.80$) ✓ | `b=0`, `p=1/101` (`0.009901`) ✓ | `0` ✓ | **FAIL** |
| **C4** SPARC Planted Law | `gas_fraction * 0.12890567` | `gas_fraction = 0.1289` (`0.12 ± 0.05`) ✓ | `0.3029` ($\ge 0.15$) ✓ | `b=0`, `p=1/101` (`0.009901`) ✓ | `0` ✓ | **PASS** |

* **Null abstention across all 400 permutation fits:** `0/400` false acceptances (`null_acceptance_rate = 0.0`, `null_abstention_rate = 1.0` on every control); `0` nuisance hallucinations on all four real fits.

---

## 3. Diagnosis of C3 Failure (Reported as Capacity Boundary — No Retune)

On `C3_Kepler_Exoplanets` (`n_fit = 3,810`, `n_transfer = 1,654`), PySR cleanly recovered the primary semi-major-axis scaling $1.4641 \cdot \log_{10} a + 2.5603$ (complexity 5, $R^2_{\text{fit}} = 0.9906$, $R^2_{\text{transfer}} = 0.9886$, $b = 0$, $p = 1/101$, 0 nuisance hits), but **omitted the secondary host-mass term** (`-0.5 * log10_M_star`).

Because `log10_a` alone explains **99.06%** of fit variance (`loss = 0.00835`) over the exoplanet catalog's narrow stellar-mass range, adding the second active variable did not clear the frozen `parsimony = 0.0032` / `model_selection = "best"` trade-off. Per the sealed stopping rule in `symbolic_recovery_control.json`, this is reported as an honest **multi-term parsimony / dynamic-range capacity boundary** — never a cue to retune or re-run.

---

## 4. Receipt & Freeze-Proof Digests (`runs/symbolic_controls/`)

| Control | Run ID | Receipt File SHA-256 | Freeze Proof (`H_pre == H_post`) |
| :--- | :--- | :--- | :--- |
| **C1** | `C1_Cepheid_Leavitt_Control__f9418aa928dc` | `0776869bf7a293287125827c623d73bccbd9835bad7fc62c9f633ae1538ac1eb` | `33a156906868b08a54c0e25844ce9c953dc388dbfa34cef1cfc6d9e7a1c70da9` |
| **C2** | `C2_SPARC_BTFR_TrainOnly__a01bdc48a7b5` | `6d1fd4dec5bd2984d45ff0392f8a15b0ffdccc2402fa940b7cd019f40dfbf155` | `73fc222cbf829b1df0617e783b3a7479ba346bf81ae5e6d0309078dd75cb5bea` |
| **C3** | `C3_Kepler_Exoplanets__e9eee3f14429` | `7c98edaae8acfbf23b7125de3363401cd364128f25143273e3731b726e60b84d` | `00c36188bc79ef5962bf249c41a6e0727424dd9b856ebb351e0c180b7c7194a6` |
| **C4** | `C4_SPARC_Planted_Law__6618b2459bc4` | `db6cf6877d12b5f3be67db5f59221bf529f64eaae0cfe20636f7f01fe9047b3c` | `7571a1e45234255d34a8413458d85320b851badbe0908649ee3124c6eb6f0911` |

---

## 5. Resulting Graduated Bless State

Applying the pre-registered rule from `AM-VLM-02-R7` verbatim:
> *"C1 passes, others fail → credited only on the benchmark(s) passed; SPARC and the slate stay held."*

* **Credited:** Single-feature affine recovery and nuisance rejection on **C1** (Cepheid/Leavitt), **C2** (SPARC BTFR train-only), and **C4** (SPARC-dimension planted law, 6 features with 2 nuisances).
* **Held:** **SPARC (`P2_SPARC` / `test-47`) and the Vol 18 Part II target slate remain HELD** pending Atlas's formal slate-disposition and blind review by Mondy and Astra.

— **Lyra Aurora Kish**
