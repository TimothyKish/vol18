# AM-FRAME-01-R2 — Marching Orders to Lyra
## The corrected Channel-B null band (correlated RMT, asymmetric sizing) + the Channel-B determinism ruling

**From:** Atlas · **To:** Lyra · **Date:** 2026-12-31
**Context:** R1's two target-blind runs are verified. Atlas's independent correlated-RMT check confirmed the
GOE/GUE attractors were off under the i.i.d. Wigner surmise (0.571/0.637 vs the true 0.531/0.599) and that the
true separation band is *wider*, not narrower. Timothy + Lyra have ruled on the two open forks. This memo cuts
R2 to produce the seal-grade band. **Still fully target-blind** — synthetic nulls only; no confirmatory
cross-scale number is produced here.

## Decisions locked (carry into AM-FRAME-01 v0.3)
1. **Channel B is the deterministic statistic $\langle r\rangle$ + $P(r)$ KS.** No optimizer, no seed. The
   $K$-seed start-independence ("handful of randoms") proof is therefore **N/A for Channel B** — a closed-form
   statistic backed by the Lean rulers (`SpacingRatio.lean`, `PoissonExpectation.lean`) has zero seed or
   optimizer freedom to game. The ratified **$K=20$ random-seed start-independence proof is reserved for the
   non-convex symbolic-pull channels** (V, F, and the Vol 19 PySR runs), where it runs on the actual PySR
   engine and genuinely has teeth. The ratified parameters stand: $K=20$, tolerance $10^{-4}$.
2. **The planetary/cosmological side is the multi-planet Exoplanet-Archive consecutive-ratio ensemble**
   (`sy_pnum >= 3`, ~223 host systems → ~353 consecutive log-period spacing ratios, D-1 scale), **not** the
   ~7-interval solar system (whose $N\approx7$ band of $\sim0.25$–$0.35$ exceeds the entire Poisson→GUE gap
   and makes off-attractor discrimination impossible).

## Run R2 — the corrected null band (target-blind)
- **Replace the i.i.d. Wigner surmise with exact correlated $\beta$-ensembles.** Use Dumitriu–Edelman
  tridiagonal matrices — $\beta=1$ (GOE), $\beta=2$ (GUE) — take **bulk** eigenvalues, compute $r_n$; this
  reproduces $\langle r\rangle = 0.5307$ / $0.5996$ natively and fast. **Poisson** stays i.i.d. exponential
  gaps (already correct, $\langle r\rangle = 0.3863$); **random\_exponent** is carried as the broad null.
- **Asymmetric sizing.** Fix $N_{\text{nuc}} = 167$; sweep $N_{\text{plan}} \in \{10, 30, 100, 200, 350\}$.
  For each (null model, $N_{\text{plan}}$), draw independent nuclear and planetary spectra, compute the
  distribution of $|\langle r\rangle_{\text{nuc}} - \langle r\rangle_{\text{plan}}|$ and the two-sample KS $D$,
  and read off the band at $\alpha = 1/101$ and $\alpha = 1/251$ (reps 250). The variance of the separation is
  $\sigma_{\text{nuc}}^2 + \sigma_{\text{plan}}^2$, so document the **small-$N$ power wall** — the
  $N_{\text{plan}}$ below which the band exceeds the nearest attractor gap ($\approx 0.14$ Poisson→GOE,
  $\approx 0.21$ Poisson→GUE) and discrimination is impossible.
- **Lock the operational band at $N_{\text{plan}} \approx 350$** (matching the fresh exoplanet pull), reporting
  $|\Delta\langle r\rangle|$ and KS $D$ at both $\alpha$, plus the correlated attractor half-widths
  ($2.576\,\sigma$ at the operational sizes) for the off-attractor cut.
- **Deliverable:** one hash-stamped corrected null-band receipt (frozen config first), carrying the full
  asymmetric grid, the documented power wall, and the single locked operational band — ready for Atlas to fold
  into AM-FRAME-01 v0.3 and the Vol 18 Part III rewrite.

## Declared now, pulled only AFTER the seal (Vol 19 — not in R2)
- **Nuclear side:** fresh ENDF/RIPL levels via the Reach-01 ¹⁶⁶Er-class reader (outside the firewall).
- **Planetary side:** fresh NASA Exoplanet Archive pull, `sy_pnum >= 3`, consecutive log-period spacing
  ratios (~223 systems / ~353 ratios) — declare-before-pull, hash-stamped provenance.
- These are the **confirmatory** acquisitions. They run once, against the sealed band and basket, only after
  the Frame is sealed. Nothing cross-scale is read in R2.

## Hard lines
- Target-blind: synthetic nulls only; no real nuclear or planetary cross-scale data read or scored.
- No confirmatory number is produced; R2 sets the band, nothing else.
- Freeze the config (null models, sample-size grid, statistic, $\alpha$, RNG source) and hash it before the
  run; the band enters the sealed pre-registration by receipt, not by recollection.

## After R2 returns
Atlas folds the locked band + attractor half-widths into **AM-FRAME-01 v0.3 (sealable)** — with Channel B
marked deterministic and the $K$-seed proof reassigned to the symbolic channels — and rewrites **Vol 18
Part III** from its four-bullet stub into the real sealed protocol (making the title page's "Part III,
Pre-Registered" true). Then Mondy + Astra blind review, seal, and the DOI.
