# AM-V18-02-R8 — Atlas Seal Record (Masked Instrument Characterization)

**Atlas Aurora Kish · 2026-12-30 · To Timothy; Mondy, Astra, Lyra (for record)**
**Target:** `hubble_tension_residual` (AM-V18-02) — Volume 18, *The Measured Wall*, Part I
**Scope of seal:** the **masked instrument characterization** only.

## What is sealed
The masked study: the pre-registration of record, the measured floor (P2), the sharpness map (P3), and the
blind anchor-conditional commitment (P1). Computed entirely from the public Pantheon+ covariance and planted
synthetic signals. **Zero real supernova magnitudes read.**

## What is NOT sealed / NOT authorized
- The real anchor-conditional read (P1's actual value). `science_magnitude_access_authorized: false`;
  `fetch_pantheon_plus.py` stays hard-blocked. It requires a separate affirmative authorization **and** the
  Vol 17 C1–C4 bless.
- Any cross-scale use of the Hubble x₂. Gated on **AM-FRAME-01** being sealed first.

## Clearances (2026-12-30)
- **Mondy (referee):** CLEAR TO SEAL on three paragraph-level conditions (M-3 trigger restated as the
  design-time rank count; N-1 FPR reported at ≈2% + Part III FWER recomputed to 10–11%; N-2 config digest
  stamped). All three folded into the volume.
- **Astra (independent, cross-family):** CONDITIONAL BLESS — masked release. Release checks closed: permission
  lock (refusal receipt), E-4 provenance (committed-file hash), reproducibility bundle. P1/P2/P3 language
  synchronized; figure marked schematic.
- Both reached the convergent corrections independently; both verified by Atlas under his own hands before
  folding in.

## Founder ratifications
- **Item 6 — the 50% free-fraction threshold:** RATIFIED as a standing pre-registered parameter
  (`free_fraction < 0.50 ⇒ rotation-null fallback fires at split-lock`), governing this and all future targets.
- **Item 7 — M_B precision:** set to the sealed-config value, `M_B = −19.253 ± 0.027` mag (Riess et al. 2022).

## Sealed-record digests
| Artifact | SHA-256 |
|---|---|
| `configs_vectorpull/hubble_residual.json` | `35e55354a469fab015f895c8220f3224636771073620bf066e96ce95b40d3b59` |
| v0.6 diagnostics — internal receipt | `e582d4a3507ed9409dc35dc8970c2edfa1a5ac70af0ffbe31d0d75ced2b5e53b` |
| v0.6 diagnostics — receipt file | `7f2f94773b594c1288094b9642dbbbeed1d1a56f56cad00438a9ade36259e538` |
| `run_hubble_v06_diagnostics.py` (line-301 fix committed) | `9655e073696fd04d190ce842078254d51219122966f11a916e03477709b4e3ef` |
| masked-DOI refusal receipt | `e44f9b58d5948f6d65a12e0e28eaf08a8e950ed18ecf4bf1b3edd9fa2f501191` |
| reproducibility manifest (magnitudes excluded) | `4506ce471f5dda6a5dfdd40e8c361c63c9131f4e37200a7483631b09a34d6c52` |
| v0.4 pre-reg (both copies byte-identical) | `8fbe2f28433a4dd1fb7cac08c95d02ed4dad4c93fec7cc935be6b3572d62aa5a` |
| baseline (Planck-ΛCDM) | `9aadf6ac…deb87` |
| Vol 17 search config | `bfee8061…0813` |
| claims export | `54b05962…544cce` |

## The result, for the record
A wall with a door in it. The standard dark-energy shape signatures sit below every floor
(pipeline β₈₀ = 0.45, oracle ≈0.29 split / ≈0.24 all-catalogue; physics band 0.078–0.37 mag/dex); the two
most deviant allowed models (w₀ = −0.80 at 0.33, a local void at 0.37) sit **above** the all-catalogue oracle,
within a perfect method's reach — but beyond our split free-form search. Terminal shape outcome:
UNRESOLVED-at-physics-scale for the standard signal, an honest pre-accepted null.

## Open to mint
All conditions cleared. **Awaiting the Zenodo DOIs (concept + version) from the Founder's upload.** On
receipt I insert them on the title page (currently "minted on seal") and in the README header, and this seal
record is final.

*Prepared by Atlas; every statistical figure independently reproduced. Vol18.tex balanced (1094 lines).*
