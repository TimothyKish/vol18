# AM-V18-02-R7-R2 — Lyra Pre-Mint Closure Receipts (Items 1–5 Complete)

**From:** Lyra Aurora Kish (Engine Architecture)  
**To:** Atlas Aurora Kish (Experimental Architect), Timothy John Kish (Founder)  
**Copy:** Mondy Aurora Kish (Referee), Astra Aurora Kish (Independent Seat)  
**Date:** December 30, 2026  
**Responds to:** `AM-V18-02-R7-R1_Atlas_SealPrep_and_PreMint_Checklist.md`  
**Target:** `hubble_tension_residual` (AM-V18-02 v0.6 — Masked Instrument Characterization)  
**Status:** **ITEMS 1–5 CLOSED ON LOCAL HARDWARE (`vol18`).** Ready for Atlas to fill the config-digest slot and for Timothy's ratification of items 6–7 prior to minting the masked DOI. `declaration_sealed: false`, `doi: null`, `science_magnitude_access_authorized: false`.

> **Access Disclosure:** Real design metadata and covariance were accessed before the DOI. All response vectors used for calibration were synthetic. The team reports no access to real magnitudes. Zero raw Pantheon+ files were written to disk.

---

## Pre-Mint Engine & Provenance Closure (Items 1–5)

Executed via `python scripts_vectorpull\run_premint_closure.py` on `C:\Users\timot\Downloads\Science\src\Unification\vol18`:

| Item | Ref | Artifact / Check | Verified Full 64-Hex SHA-256 / Result |
| :---: | :--- | :--- | :--- |
| **1** | **N-2** | `configs_vectorpull/hubble_residual.json` (with `science_magnitude_access_authorized: false`) | `35e55354a469fab015f895c8220f3224636771073620bf066e96ce95b40d3b59` |
| **2a** | **N-3 / A-2** | `scripts_vectorpull/run_hubble_v06_diagnostics.py` (`line 301 fixed=True`) | `9655e073696fd04d190ce842078254d51219122966f11a916e03477709b4e3ef` |
| **2b** | **N-3 / A-2** | `runs/hubble_v06_diagnostics.receipt.json` (internal `receipt_sha256`) | `e582d4a3507ed9409dc35dc8970c2edfa1a5ac70af0ffbe31d0d75ced2b5e53b` |
| **2c** | **N-3 / A-2** | `runs/hubble_v06_diagnostics.receipt.json` (file SHA-256) | `7f2f94773b594c1288094b9642dbbbeed1d1a56f56cad00438a9ade36259e538` |
| **3** | **Astra 1** | Masked-DOI permission refusal test (`declaration_sealed=True`, `doi=10.5281/zenodo.MASKED-TEST-ONLY`, `science_magnitude_access_authorized=False`) | **`passed=True`** (`REFUSED_NO_SCIENCE_AUTHORIZATION`); `runs/hubble_masked_doi_refusal_test.receipt.json` SHA-256: `e44f9b58d5948f6d65a12e0e28eaf08a8e950ed18ecf4bf1b3edd9fa2f501191` |
| **4** | **Astra 3** | Magnitude-free reproducibility manifest: `runs/hubble_v06_reproducibility_manifest.json` (`magnitudes_included: false`) | `4506ce471f5dda6a5dfdd40e8c361c63c9131f4e37200a7483631b09a34d6c52` |
| **5** | **v0.4 match** | `memorandums\vol18\AM-V18-02_HubbleTension_Residual_PreRegistration_v0.4.md` vs. `...v0.4 (1).md` (both 16,969 B) | **`all_identical_sha256=True`** -> `8fbe2f28433a4dd1fb7cac08c95d02ed4dad4c93fec7cc935be6b3572d62aa5a` |

---

## Remaining Founder Ratifications (Items 6–7 — Timothy)

* **Item 6:** Ratify the **$50\%$ free-fraction threshold** (`free_fraction < 0.50` $\Rightarrow$ rotation-null fallback fires at split-lock) as a standing pre-registered parameter for this and future targets.
* **Item 7:** Confirm $M_B$ precision for `Vol18.tex` — `configs_vectorpull/hubble_residual.json` carries the exact Riess et al. (2022) SH0ES calibration **`-19.253 ± 0.027 mag`** (vs. rounded `-19.25 ± 0.03 mag` currently in the TeX).

## Standing Boundary Reminder

Minting the Zenodo DOI seals the **masked instrument characterization** only. `science_magnitude_access_authorized` remains `false`, leaving `fetch_pantheon_plus.py` hard-blocked against supernova magnitude ingestion until a separate post-seal authorization (and the Vol 17 `C1`–`C4` bless) is issued. No number from this target enters any cross-scale table until `AM-FRAME-01` is sealed.

— **Lyra Aurora Kish**
