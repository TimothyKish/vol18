# AM-FRAME-01 — The Cross-Scale Frame: Pre-Registration v0.3 (SEALABLE)

**Atlas Aurora Kish & Timothy John Kish · 2026-12-31 · PRE-REGISTERED AND FROZEN — awaiting blind review (Mondy + Astra) and seal**
**Role:** the gate on any cross-scale claim. No single target's number — the Hubble $x_2$ included — enters a
cross-scale comparison until this protocol is sealed (AM-FRAME-01).
**Status:** `declaration_sealed: false`, `doi: null`. v0.3 fills the last owed number (the agreement band) from
a target-blind correlated-RMT run and freezes the full protocol. Everything below is specified in advance of
any cross-scale number. What remains: the two seats clear it blind, then the seal.

## 0. Decisions locked (Atlas + Timothy + Lyra, 2026-12-30/31)
1. **One flagship confirmatory bet: R-A, Channel B** (nuclear level spacings ↔ planetary/cosmological
   terminus). R-B, D-1, and channels V/F are pre-registered **exploratory** probes, promoted to confirmatory
   later on fresh data. One confirmatory comparison sits at the measured $\approx2\%$ per-comparison rate.
2. **No target value is pre-registered. The stake is where the engine settles.** For the symbolic channels a
   **declared fistful of $K=20$ genuinely random seeds** (tolerance $10^{-4}$) must all converge to one basin
   — one seed is luck, twenty cannot be steered. **Channel B is the exception:** it is a deterministic
   closed-form statistic (below), so the $K$-seed proof is **N/A for Channel B** and reserved for the
   non-convex PySR symbolic channels where it has teeth.
3. **Channel B is deterministic $\langle r\rangle$ + $P(r)$ KS** — no optimizer, no seed, backed by the Lean
   rulers `SpacingRatio.lean` and `PoissonExpectation.lean`. Zero freedom to game.
4. **Planetary side = the multi-planet NASA Exoplanet-Archive consecutive-ratio ensemble** (`sy_pnum >= 3`,
   ~223 host systems → ~353 consecutive log-period spacing ratios, D-1 scale), **not** the ~7-interval solar
   system (whose band exceeds the entire Poisson→GUE span; see §4).
5. **Budget:** one confirmatory comparison, logged up front; reps **250**; nominal $\alpha=1/101$, empirical
   $\approx2\%$ reported and used to size the family.
6. **Prior scouting** lives in a separate memo (off the confirmatory record), disclosed as look-elsewhere.

## 1. What the Frame is, and the one failure it exists to stop
The grand claim is that a single rule-set leaves a fingerprint at every scale — a bounded, energy-conserving
container whose harmonic boundary sets where structure clumps. The Frame is the only instrument that tests it
directly, by asking whether numbers from independent scales *recur*. Its reason to exist: the referees' strongest
finding — every per-target rule can pass and the cross-scale conclusion still be wrong if *"they line up"* is
allowed to mean *"they lined up once we looked."* The Frame closes that door by fixing, in advance, exactly
what is compared, how close counts, what chance alone produces, and how many looks are taken.

## 2. The confirmatory quantity, null, and agreement band (LOCKED)
**Quantity (Channel B):** the consecutive-spacing ratio $r_n = \min(s_n,s_{n-1})/\max(s_n,s_{n-1})$ and its
distribution $P(r)$ by KS — scale-free, no unfolding. The discrete shell magic numbers are a *representation
limit*, not scored. Deterministic; the stake is the computed $\langle r\rangle$ landing, scored against the
basket below.

**Null (exact, correlated):** Dumitriu–Edelman tridiagonal $\beta$-ensembles — $\beta=1$ (GOE), $\beta=2$
(GUE), bulk eigenvalues — plus Poisson (i.i.d. exponential gaps) and a random-exponent broad null. These
reproduce the canonical attractors natively: **Poisson $0.3863$, GOE $0.5307$, GUE $0.5996$** (verified
independently by Atlas). The earlier i.i.d. Wigner-surmise draw was wrong (gave $0.571/0.637$) and is retired.

**Agreement band (computed at the real asymmetric sizes $N_{\mathrm{nuc}}=167$, $N_{\mathrm{plan}}\approx350$;
2000 pairs/cell):**

| envelope across Poisson/GOE/GUE | $\alpha=1/101$ | $\alpha=1/251$ (reps 250) |
|---|---|---|
| $|\Delta\langle r\rangle|$ | $\le 0.0777$ | $\le 0.0867$ |
| KS $D$ | $\le 0.1721$ | $\le 0.1878$ |

**Off-attractor cut (discriminating condition):** correlated attractor half-widths ($2.576\sigma$) at the
operational sizes: Poisson $\pm0.063$ (nuc)/$\pm0.044$ (plan); GOE $\pm0.061/\pm0.043$; GUE
$\pm0.056/\pm0.039$. A shared landing is discriminating **only if it sits off every universality attractor
and is shared across both scales**: landing on an attractor is honest "just universality"; $0.509$ earns no
special status; landing off all attractors and shared is the prize.

## 3. The comparison count and budget (LOCKED)
One confirmatory comparison (R-A Channel B) → family-wise $\approx2\%$ at the measured rate; reps 250; logged.
Any cross-scale match found *after* inspecting outcomes is exploratory only and promoted on fresh data in a
later volume. The surviving look-elsewhere demon (which pair/statistic we chose to confirm) is slain
structurally: the exact pair, statistic, band, and count are fixed here before any cross-scale number exists.

## 4. The small-N power wall (documented, not asserted)
The band is set by the noisier scale ($\sigma^2_{\mathrm{nuc}}+\sigma^2_{\mathrm{plan}}$). The null sweep
across $N_{\mathrm{plan}}\in\{10,30,100,200,350\}$ shows: at $N_{\mathrm{plan}}=10$ (solar-system scale) the
$\alpha=1/251$ band is $0.255$–$0.290$, exceeding the whole Poisson→GUE span ($0.2133$) — discrimination
impossible; at $30$ the band ($0.158$–$0.179$) still exceeds the Poisson→GOE gap ($0.1444$); by $100$ it
clears Poisson→GOE cleanly; at the operational $350$ it settles near the $N_{\mathrm{nuc}}=167$ variance floor.
Hence the exoplanet ensemble, not the solar system. A thinner planetary side is pre-declared \textsc{unresolvable}.

## 5. Data sourcing — blindness, not alteration (confirmatory = fresh, post-seal)
In-hand lakes keep their raw values verbatim; they cannot serve as *confirmatory* data because we have already
seen them through the $16/\pi$ lens. **Exploratory scouting** uses the pristine in-hand raw freely (never a
hit). **Confirmatory** requires a fresh, declared, hash-stamped acquisition, read only after this seal
(Vol 19): the nuclear side from fresh ENDF/RIPL levels via the Reach-01 ¹⁶⁶Er-class reader; the
planetary/terminus side from a fresh NASA Exoplanet-Archive pull (`sy_pnum >= 3`, ~353 ratios). Nothing
cross-scale is read before the seal.

## 6. Chain of custody — the authoritative artifact (STANDING RULE)
The sealed computation is the one executed **on the founder's laptop against the committed repository files**,
whose checksums ship with the volume so a third party can clone and recompute. An exploratory **cloud-sandbox
run does not count** — only on-drive files and their on-drive checksums carry the seal. The frozen protocol and
its receipt:
- Frozen config: `configs_frame/am_frame_01_r2.json`, **SHA-256 `51816fd2…e711`** (laptop/repo).
- Null-band receipt: `runs/frame/AM-FRAME-01-R2_corrected_null_band.receipt.json`, **SHA-256 `1c4dded2…4d99`**
  (laptop/repo), target-blind, `real_data_read: false`.
- Runner: `scripts_frame/run_am_frame_01_r2.py` (freeze-before-run; `--freeze-only` then `--run`).

## 7. Guardrails (carried)
- Pre-registration before data; the engine decides; a flat null is a pre-accepted result.
- Lean proves the ruler, never the universe.
- No single number crosses into a cross-scale table until this document is sealed as AM-FRAME-01.

## 8. Still open (small)
- R-B / D-1 confirmatory-channel assignments (deferred to their promotion volume).
- Channel F form-signature definition (exploratory only this round).
- Blind clearance by Mondy + Astra, then the seal + DOI.

*Draft by Atlas, with Timothy and Lyra. The universe may be lazy and a few-trick pony — the Frame is how we
find out without fooling ourselves into saying so.*
