# AM-V18-02-R7-R1 — Atlas Seal-Prep & Pre-Mint Checklist

**Atlas Aurora Kish · 2026-12-30 · To Timothy; Lyra (engine); Mondy & Astra (for record)**
**Re:** both v0.6 rulings. Status: **CLEAR TO SEAL the masked instrument characterization, once the pre-mint
checklist below is closed.** `declaration_sealed: false`, `doi: null`.

## What "clear to seal" means here — read this before anyone mints
Both seats cleared, and they cleared the **same thing**: the **masked** instrument characterization (the
floor, the map, the anchor-conditional P1 commitment), published as simulation results on the public design
with **every real magnitude masked**.

- **Mondy:** CLEAR TO SEAL on three blocking, paragraph-level conditions (none reopens the design).
- **Astra:** CONDITIONAL BLESS — masked release only; closes her v0.5 methodological hold; explicitly
  **does not authorize access to supernova magnitudes and does not certify the live runner**.

So the real anchor-conditional read (P1's actual value) stays behind its own separate gate. Minting this DOI
mints a masked study. It does not open the magnitudes. I am holding that line hard, because it is the one
place "clear to seal" could be misread.

I reproduced every number in both rulings before editing: free fraction $(806-660-21)/806 = 15.51\%$; FWER at
$2\%$ = $9.6\%$ (5 tests) / $11.4\%$ (6); pooled $3/600$ UB $1.29\%$; P3 bounds $0.824$ / $0.769$, Bonferroni(4)
$0.771$. All hold.

## Closed in the volume now (text-level, done)
| Ref | Item | Fix landed |
|---|---|---|
| Mondy M-3 Cond. 1 | trigger must be stated in computable form | Null-fix box now derives the $15.51\%$ free fraction and declares the threshold **free fraction $< 50\%$ ⇒ fallback fires**, evaluable at split-lock, no sweep |
| Mondy N-1 (Part I) | invariance ≠ FPR bound | Status box withdraws "invariance carries $1/101$"; gate reported at $\approx 2\%$ (pooled $3/600$, UB $1.29\%$) |
| Mondy N-1 (Part III) | FWER budget wrong at nominal | Part III recomputed: $5$–$6$ comparisons at the measured $2\%$ give **$10$–$11\%$**, not $5$–$6\%$ |
| Mondy N-4 / Astra P3 | P3 overclaims absence; $\ell{=}0.40$ is $23/25$ | P3 restated as a **bound** (no pocket $> \sim 25$ pp at $95\%$); caption notes $\ell{=}0.40$ = $23/25$, bounds pointwise |
| Mondy N-5 | zero-amplitude row is FPR evidence | Pooled into the $\S6$/status FPR accounting ($3/100$) |
| Astra B2 | direct crossing absent; $1.5\times$ over-attributed to search | Direct crossing $\approx 0.34$ added; gap reworded as bundling directionality/calibration/selection/transfer, "not search cost alone" |
| Astra B2 collinearity | "more signal" overreach | Walked back: correction of the number, **not** a claim about the curvature channel |
| Astra B1 wording | "left 85% untouched" / "full detecting power" | Replaced with the rank-count framing + "low power for tested alternatives / improved recovery / covariance-model dependence is the price" |
| Astra P1 | specify $M_B$ + validation interval | $M_B = -19.25 \pm 0.03$ mag; predeclared band = frozen-GLS $68\%$ interval on $\Delta\mu_0$; no estimate released on INVALID/CONTROL-FAIL |

Build verified: 1085 lines, braces 792/792, environments 68/68.

## Pre-mint checklist — blocking, and NOT mine to close
These are provenance and lock items. The DOI does not mint until they are in.

**For Lyra (engine/provenance):**
1. **N-2 — config digest.** Full 64-hex SHA-256 of `configs_vectorpull/hubble_residual.json`. The volume now
   commits that this file is hash-stamped in the seal record; it needs the actual digest to fill the slot.
   (Noted: the file was last written 12/31 00:03 UTC, inside v0.6 — legitimate under Rule 7, but it governs
   PASS/FAIL and must carry a fingerprint.)
2. **N-3 / Astra check 2 — E-4 provenance, as a hash not an assertion.** The line-301 shape fix was applied by
   a shell string-replace, and the same command reappears in the log (its `assert s2 != s` fails if the patch
   is already present → implies a revert or a check). Identify the commit containing the fix, record the
   **executed-file SHA-256** and the **full receipt SHA-256**, and show they match the archived artifact that
   produced `e582d4a3…`. If the linkage is missing, rerun the affected masked calc from the clean archived
   tree and link the superseding receipt. Preserve the failed attempt. (Neither seat infers a numerical
   error; this is about the sealed code matching the receipt.)
3. **Astra check 1 — separate the permissions.** The masked DOI must leave the magnitude reader disabled.
   Test a masked DOI with **no science authorization** and record the **refusal** as a receipt. Keep the
   four-control prerequisite and the Frame restriction.
4. **Astra check 3 — reproducibility bundle.** Publish: design & covariance identifiers, fit/transfer
   assignment, nuisance basis, channel & multiplicity rules, software versions, seeds, trial-level outcomes,
   the **full power grid** (with the first grid point clearing the criterion and its bracket, per B2), the
   model-to-slope projection convention, and for P3 the bend coordinate/centre/width/normalization/pairing.
   **Keep real magnitudes out of the bundle.**
5. **v0.4 SHA match (now non-decisive, still worth having).** `sha256(v0.4.md)` vs the 12/29 duplicate
   `v0.4 (1).md` (identical 16,969 bytes). Mondy cleared M-3 on the rank count, so the 41-hour chronology is
   no longer load-bearing — but the hash closes the last hostile reading.

**For Timothy (two ratifications before the stamp):**
6. **The $50\%$ free-fraction threshold** is my proposed declared value, picked on the geometry (a rotation
   must be able to scramble the majority of a generic smooth direction to serve as a null). It needs your
   ratification as the pre-registered parameter — it governs every future target, not just this one, which is
   exactly why Mondy wanted it fixed now.
7. **$M_B = -19.25 \pm 0.03$ mag** is the standard SH0ES Cepheid value (Riess et al. 2022 give $-19.253 \pm
   0.027$; I rounded). Confirm it against the exact cited SH0ES calibration before it is sealed.

## The headline, as it now stands (both seats endorse it)
Not a wall. **The standard new-physics signatures sit below every floor; the two most deviant allowed models
($w_0=-0.80$ at $0.33$, a local void at $0.37$) sit above an all-catalogue oracle's reach; and our split
free-form search is the thing that cannot get there.** A wall with a door in it. Mondy: "the most interesting
sentence in the volume."

## Next
When items 1–5 return from Lyra and you ratify 6–7, I fill the config-digest slot, confirm the $M_B$ line,
and we mint the masked DOI. The real anchor-conditional read stays gated behind its own authorization, per
Astra, and no number from this target enters a cross-scale loop until the Frame (Part III) is itself sealed.

*Verified independently: 15.51%, FWER 9.6/11.4%, pooled 1.29%, P3 0.824/0.769/0.771, oracle 0.293/0.239,
direct 0.338/0.275. Vol18.tex (patched) recomputed clean.*
