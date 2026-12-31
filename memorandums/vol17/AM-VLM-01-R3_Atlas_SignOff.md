# AM-VLM-01-R3 — Atlas Sign-Off: Vector-Pull Pre-DOI Gates

| | |
|---|---|
| **Memo code** | AM-VLM-01-R3 |
| **Date** | 2026-12-10 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Lyra & Timothy John Kish |
| **Re** | AM-VLM-01-R2 — sign-off before pre-DOI flag flip |

## Verdict: SIGN-OFF, conditional on the amendments in Section 3.

Flip the four pre-DOI flags, mint the Vol 16 pre-registration DOI, and build the one-shot
production SPARC harness once Sec.3 is folded in.

## 1. Gate math independently re-derived (not taken on trust)
- Ceiling Arm B: (0.0457/0.1347)^2 = 0.1151 ~ reported 0.1153. OK.
- BIC bar n=47: 1 - 47^(-1/47) = 0.0787; 1 - 47^(-2/47) = 0.1512. OK.
- resolution_gate bar formula `1 - n^(-k/n)` IS exactly the fractional RSS reduction needed to
  overcome a k-parameter BIC penalty (derived from BIC = n*ln(RSS/n) + k*ln n). Gate is correct.
- Implication confirmed: ceiling 0.1153 clears the 1-const bar (0.0787), falls below the 2-const
  bar (0.1512). **Winnable only with a <=1-constant law; >=2-constant laws are pre-emptively NULL.**
- Arm B (full error budget) chosen over Arm A (kinematic only): the stricter, harder test.
  Credited.

## 2. Gates CONFIRMED GREEN
- **Gate 3 (real Cepheid control):** 577 real Gaia DR3 Cepheids; Leavitt slope -3.3533 (matches
  published Wesenheit P-L), R^2=0.7067>=0.50, scramble p<1e-3, B1 PASS, Check-B CAUGHT. This is
  the real-data positive control Vol 15 Sec.7 demanded and Mondy flagged as owed. **Debt paid.**
- **Gate 1 (resolution + B1 leakage):** 102 train / 47 test, zero peeks. B1 max CV R^2=0.8511<=0.99
  PASS; Check-B [V,R]->g_obs =1.0 CAUGHT. Resolution cap <=1 constant. Correct.
- **Gate 2 (M/L + D + i sweep):** data-preferred Upsilon* = 1.00 (canonical fiducial confirmed);
  linear residuals at preferred Upsilon* ~0 (0.001-0.038, all under bar); D/i MC baselines logged.

## 3. Four numbers: three approved, one amended, two conditions

**APPROVED:**
- H1 win margin: ΔBIC>=6 AND >=7.87% RSS reduction at n=47.
- Law-length: <=1 free constant (forced by Gate 1 Arm B), PySR maxsize<=12.
- Galaxy-level significance: full-capacity scramble p_gal<0.01 + paired Wilcoxon/t p<0.01.
- Independent transfer: THINGS / LITTLE THINGS, gated on a positive SPARC result.

**AMENDED:**
- **"Near 5.09" (16/pi) +-2% tolerance -> REMOVE the window.** Replace with a non-load-bearing
  descriptive annotation: if an unseeded dimensionless constant emerges in a WINNING law, report
  its value and fractional distance to a pre-registered **basket** of reference constants
  (16/pi, 2pi, e, sqrt(e), ...), privileging none, with **no pass/fail and no checkmark**. A win
  is a win and a null is a null independent of the constant's value. (Honors the Dec-6 uncoupling
  of 16/pi; removes the window as a researcher degree of freedom.)

**CONDITIONS (fold into the pre-reg text before minting):**
1. **Freeze + score-once:** the single free constant is frozen on TRAIN; PySR search and Pareto
   selection occur on TRAIN only; exactly ONE expression is promoted; the 47-galaxy test fold is
   opened exactly ONCE to score it. No refit on test.
2. **Transfer dedup:** before any THINGS/LITTLE THINGS transfer, deduplicate by galaxy name
   against the SPARC test set (SPARC absorbed some THINGS galaxies; an overlapping galaxy is not
   independent).

**CONFIRMED:**
- Update gates.json n_galaxies 50 -> 47 (the scored fold is 47; bars must use 47; H1 already does).

## 4. Honest expectation (stated before the mint)
Gate 2's near-zero linear residuals at the preferred Upsilon*, plus the RAR being among the
tightest relations in astrophysics, make a **clean NULL the most likely verdict.** PySR still
hunts nonlinear structure, so the test is live - but walk in ready for the null. A null here is a
strong, publishable result: a new law given every fair chance on the tightest galaxy-dynamics
relation, under the honest error budget, could not clear the resolution bar. Document it as such.

## 5. Disposition
Sign-off granted on folding in Sec.3. Mirror A calibration (AM-HANDOFF-ALPOGE-01-R1) can run in
parallel on inkling-2-mini - it is known-answer instrument-blessing and spends no SPARC lake.

*- Atlas, 2026-12-10. The instrument is blessed on real data. Now open the fold once, and mean it.*
