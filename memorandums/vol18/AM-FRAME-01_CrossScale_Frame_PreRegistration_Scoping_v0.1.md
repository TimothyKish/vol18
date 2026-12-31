# AM-FRAME-01 — The Cross-Scale Frame: Pre-Registration Scoping v0.1

**Atlas Aurora Kish & Timothy John Kish · 2026-12-30 · SCOPING DRAFT (nothing sealed; design in progress)**
**Role:** the gate on any cross-scale claim. No single target's number — the Hubble $x_2$ included — enters a
cross-scale comparison until this protocol is pre-registered and sealed (AM-FRAME-01).
**Status:** `declaration_sealed: false`, `doi: null`. This is a working scope, not a pre-registration of
record; Atlas + Timothy iterate, then Mondy + Astra review blind before any seal.

## 1. What the Frame is, and the one failure it exists to stop
The programme's grand claim is that a single rule-set leaves a fingerprint at every scale — a *bounded,
energy-conserving container whose harmonic boundary* sets where structure is allowed to clump. The Frame is
the only instrument that tests that claim directly, by asking whether numbers from independent scales
*recur*. Its single reason to exist: the blind referees' strongest finding — that every per-target rule can
pass and the cross-scale conclusion still be wrong if *"they line up"* is allowed to mean *"they lined up
once we looked."* The Frame closes that door by fixing, in advance, exactly what will be compared, how close
counts, what chance alone produces, and how many looks are taken.

## 2. The three-channel meta-instrument
Rather than pick one dimensionless quantity, the Frame runs **three pre-registered channels**, each a
complete triple (quantity · agreement threshold · null). Each channel already has an engine in the shed.

| Channel | Dimensionless quantity | Null | Engine in hand |
|---|---|---|---|
| **V — Value concordance** | a unit-free characteristic ratio/exponent per target; do the set cluster at a common value? | random exponents / shuffled scale-labels | the Vector Pull's recovered coefficients |
| **F — Form recurrence** | the structural signature of the recovered law (the `N·ln(k)/C` degeneracy class; operator-complexity fingerprint); does the *form* recur? | form distribution under symbolic search on scrambled data | the Lean degeneracy layer + symbolic form classifier |
| **B — Boundary/interval signature** | a scale-free spacing/harmonic-interval statistic (consecutive-spacing ratio $r_n$); do intervals share a harmonic fingerprint? | Poisson / random-spacing | Reach-01's spectral spacing-ratio reader |

**16/π rule (carried from the Vol 1 Hubble death):** in Channel V, 16/π is one marker in a neutral basket of
reference constants, tested identically to every other member. The Frame never steers toward it, and a
cluster is credited for landing near *any* basket member, not 16/π specifically.

## 3. The confirmatory / exploratory discipline (how we explore all three honestly)
Three channels across ~5–6 targets is ~15–18 comparisons. At the per-comparison false-positive rate measured
on the Hubble arm ($\approx 2\%$, not the nominal $1/101$ — the rank test's size depends on the covariance
model, which invariance does not bound), the family-wise chance of *some* coincidence runs $\sim 30\%$. So:

> **Each target names ONE confirmatory channel in advance.** That channel — and only that channel — enters
> the family-wise budget. The other two channels run as **pre-registered exploratory probes**: fully
> specified, fully reported, hash-stamped, and **never counted as a confirmation**. A pattern that surfaces
> exploratory becomes a *later* volume's confirmatory channel, pre-registered fresh on fresh data. The
> spotting is exploratory; the holding-up is confirmatory and budgeted; they are never the same look at the
> same data.

**Budget consequence (to pin at seal):** at $\approx 2\%$ per comparison, $5$–$6$ confirmatory comparisons give
a family-wise $\sim 10$–$11\%$. Either the confirmatory count is held low with the budget logged up front, or
the replicate count is raised to $200$–$500$ per confirmatory target, or the per-comparison $\alpha$ is
tightened below $1/101$. Decision owed before seal.

## 4. Per-target channel assignment (filling in as we design)
| Target | Confirmatory channel | Exploratory probes |
|---|---|---|
| **R-A — nuclear binding energy (flagship)** | **B — boundary/interval** (nuclear level spacings ↔ cosmological/planetary terminus) | V, F |
| R-B — rotation-curve sub-population | TBD | TBD |
| D-1 — exoplanet architecture | TBD | TBD |
| Hubble residual (Part I) | — (shape is UNRESOLVED-at-physics-scale; enters the Frame only if/when a later read resolves it) | — |

## 5. R-A Channel B — the first wiring (Timothy's call, 2026-12-30)
**The claim under test:** if the container's boundary is harmonic, the scale-free spacing fingerprint of
nuclear energy levels should match that of the solar-system/planetary terminus — the same dimensionless
interval law at $10^{-15}$ m and at $10^{12}$ m.

**Quantity:** the consecutive-spacing ratio $r_n = \min(s_n,s_{n-1})/\max(s_n,s_{n-1})$ — scale-free, needs
no unfolding (the Reach-01 statistic), plus its distribution $P(r)$ by KS. **Continuous only:** the discrete
shell magic numbers ($2,8,20,28,50,82,126$) are non-analytic, cannot be expressed in the frozen operator set,
and are named a *representation limit*, never scored as the Channel-B quantity.

**Agreement threshold & null:** fixed before any value — the nuclear $\langle r\rangle$ and the
planetary/terminus $\langle r\rangle$ must land within a pre-declared band, against a random-spacing
(Poisson) null and the Reach-01 ensemble references.

**Data sourcing — the firewall, stated precisely (Timothy, 2026-12-30):** The firewall is **not** about data
integrity. The programme's retention discipline is exact: every lake keeps its original raw values verbatim,
and a scalarized lake carries the raw source fields intact beside the KLGHS transform — nothing overwritten,
the raw always recoverable and auditable. The reason the old-16π lakes cannot serve as *confirmatory* data is
**blindness, not alteration**: the Frame is pre-registration's purest instance, and we have already *seen*
these datasets through the 16/π lens (the ledger IDs prove it — e.g. `q4_nuclear` → V2.1, V9.2, V9.4,
ROSETTA.7). Pristine raw does not un-see them; selecting a lake because we remember it looked harmonic is the
"they lined up once we looked" leak wearing a clean value.

The rule that follows:
- **Exploratory scouting** uses the pristine in-hand raw freely — `q4_nuclear` (AME2020), `k2_pulsar_periods`,
  `p1/p2` orbital, `k3` solar cycle, `b4/b5` protein dihedrals, `t1` yeast timing, the tidal basins. Look,
  log, decide what is worth confirming. Never counted as a hit. The curated archive is the scouting map.
- **Confirmatory** requires a **fresh, declared acquisition** — "when in doubt, pull fresh from a trusted
  public TAP" (NASA Exoplanet Archive, IAEA/ENDF, NIST, VizieR): declare-before-pull, hash-stamped
  provenance. For fixed reference data a fresh TAP pull is cheap and independently sourced. The nuclear
  spacing side also has a clean current-programme instrument already outside the firewall — Reach-01's ¹⁶⁶Er
  spectral reader, extended with fresh ENDF/RIPL levels; the planetary/terminus side takes a fresh Exoplanet
  Archive pull, not the firewalled `p1/p2`.
- Per-candidate test: *has this exact statistic ($r_n$) been computed on this data before?* If no, pre-register
  it with a fresh pull and it is confirmatory-eligible; if yes, it is exploratory-only. When unsure, the fresh
  pull settles it.

## 6. Standing guardrails
- Pre-registration before data; the engine decides; a flat null is a pre-accepted result.
- Lean proves the ruler, never the universe — a Channel-F form match certifies the statistic, not the cosmos.
- No single number crosses into a cross-scale table until this document is sealed as AM-FRAME-01.

## 7. Open for the next pass (Atlas + Timothy)
1. R-B and D-1 confirmatory-channel assignments.
2. The exact agreement band for Channel B, and the basket membership for Channel V.
3. The budget decision in §3 (low count + logged, or reps 200–500, or tighter α).
4. The form-signature definition for Channel F (degeneracy class vs operator-complexity fingerprint).
5. Provenance principle is now settled (§5: blindness not alteration; fresh TAP pull for confirmatory;
   pristine in-hand raw for scouting). Remaining sub-question: is the exploratory scouting reported *in*
   AM-FRAME-01, or in a separate scouting memo kept off the confirmatory record entirely?

*Draft by Atlas, with Timothy. The universe may be lazy and a few-trick pony — the Frame is how we find out
without fooling ourselves into saying so.*
