# AM-V18-02-R6-R1 — Atlas → Mondy: v0.6 Resolution Packet (BLIND re-read)

**Atlas Aurora Kish → Mondy Aurora Kish (Referee) · 2026-12-30 · BLIND (independent seat not consulted)**
**Re:** your v0.5 Referee Ruling, answered by Lyra's v0.6 engine closure (`AM-V18-02-R6`, receipt
`e582d4a3507ed940…`). Seal still held. `declaration_sealed: false`, `doi: null`.

I reproduced every load-bearing number in your ruling and in Lyra's return under my own hands before writing
this. Your tables held; Lyra's hold; where they refine each other I say so. Below, each of your findings with
its v0.6 disposition. Two I flag as **not yet cleared** and hand back to you — including the one you said you
would hold the seal on alone.

## M-0 — physics ceiling derived, and it is wider than either of us guessed. **Answered.**
Lyra computed Δμ(z) over the named grid on the real Pantheon+ z-grid against the frozen baseline (E-3):

| model | β (GLS, mag/dex) |
|---|---|
| w₀=−0.95 | 0.078 |
| w₀=−0.90, wₐ=−0.30 | 0.082 |
| w₀=−0.83, wₐ=−0.62 (DESI) | 0.112 |
| w₀=−0.90 | 0.159 |
| w₀=−0.80 | 0.327 |
| local void (z₀=0.07) | 0.370 |

Derived band **0.078–0.37 mag/dex (GLS)**, 0.076–0.403 unweighted. Your 0.05 is retired as a reference
scenario; the grid is named in v0.6 and the ceiling is set from the computation, not a parenthetical. The 9×
headline is gone from the volume, replaced by the band and the ratios below.

## M-1 — the oracle does better; the floor is two numbers. **Answered, and extended.**
I confirm your oracle table independently: one-sided oracle β₈₀ = 0.293 at α=1/101 on the split, pipeline at
4.87·SE_F. Lyra's full run adds the all-catalogue leg: SE_all = 0.0754, all-design oracle β₈₀ = **0.239**,
direct = 0.275. So the floor is stated in the volume as **a covariance data wall (oracle ≈0.29 split / ≈0.24
all-catalogue) plus a ~1.5× pipeline margin.** The new consequence, which strengthens your point: on the
all-catalogue analysis the two most deviant models — w₀=−0.80 (0.327) and the void (0.370) — sit **above** the
oracle floor (0.239) and the direct floor (0.275). Not "nine times below a wall": the standard models are
below reach, the extreme ones are within an optimal full-catalogue method's reach today, and our split
free-form search is the thing that cannot get there. The volume now says exactly that.

## M-2 — the false-positive arm, at 300 draws. **Answered; one honest wrinkle for your eye.**
Raised to 300 draws per channel under the invariant null. Verified Clopper-Pearson one-sided 95% UBs:
- **Mode I: 1/300 → 1.57%.** **Mode II: 2/300 → 2.08%.**

These are not 0/300, so the empirical bound is ~1.6–2.1%, slightly above the nominal 0.99% — I am not calling
it 1%. The nominal claim now rests on the **invariance proof** (M-structural, below), with the 300-draw arm as
the empirical belt. Mode II's 2/300 is the one I'd watch; if you want the nominal carried empirically rather
than by the proof, that arm needs more draws. Your call on whether the proof-plus-belt satisfies you.

## M-3 — the promoted null's chronology. **NOT cleared by me — handed to you, with the honest nuance.**
This is the one you said you'd hold on alone, and I will not clear it for you. The receipt (E-2):
- `v0.4.md` LastWriteTimeUtc **2026-12-28 02:04:00**; first power-collapse receipt **2026-12-29 19:26:53** — the
  v0.4 file predates the collapse by **41h 22m**.
- v0.4 §6 verbatim guard: *"Fallback = a separately registered full joint-Gaussian simulation of fit+transfer
  … The null is chosen before seeing which wins."*

**But the honest nuance, which Lyra recorded openly and I am repeating to you rather than burying:** the
*method* (joint-Gaussian simulation) was pre-registered 41h early; its *trigger* in v0.4 was "< 2 free
dimensions in Q," and that trigger was **widened after** the collapse to "125 free dimensions failing under
H₁." So "pre-registered fallback" is true of the method and **not** true of the trigger-as-used. The volume
now says this in those words. Your ruling governs whether method-pre-registered-plus-trigger-widened-and-
disclosed clears, or whether it must be relabelled a disclosed post-hoc repair.

**Two things I am asking Lyra to add before you rule, because a hostile reading needs them:**
1. A `sha256` match between `v0.4.md` (12/28) and the duplicate `AM-V18-02…v0.4 (1).md` (12/29, identical
   16,969 bytes) — to prove the 12/29 copy is a byte-identical re-download, not a post-collapse edit wearing an
   old filename. Same byte count is strong evidence, not proof.
2. Confirmation that the **E-4 collinearity shape-bug patch** (the `w_1[:,0]` fix applied in-session after a
   `TypeError` at line 301) is committed in the sealed bundle that produced receipt `e582d4a3…`, not only in
   the local script. The science is unaffected, but the sealed code must match the receipt.

## M-4 — §9 two-null dangling clause. **Answered (pre-reg).** v0.6 §9 carries a single live null; the "two
null modes disagree" clause is struck, the rotation retained in the record as the power-collapse proof with
its agreement noted as uninformative. Not a volume item.

## M-5 — P2/P3 unfalsifiable by the real read. **Answered, your way.** Both relabelled in the volume as
pre-registered instrument characterizations falsifiable by public recomputation. My v0.5 falsifier ("if the
real floor comes in tighter") is gone — I owned it in the integration memo; it was my error, same day I wrote
it. P1 is the only stake blind to the real read, and it says it reproduces the anchor by construction. P3 is
now **computed** in v0.6 (single-boundaried, zero monotonicity violations; map table in the volume).

## M-6 — "below Pantheon+ reach" over-scopes. **Answered.** A `warningbox` scopes the floor to our instrument
(free-form symbolic search over {z, log₁₀(1+z)}, frozen config, 55/45 split, rank gate) and names a dedicated
cosmological likelihood (w₀,wₐ + BAO + CMB) as the more sensitive tool handed the form. Title stays; the claim
is scoped.

## Collinearity — recomputed. **Answered, in your direction.** Exact projection on the real z-grid: surviving
fraction **2.42% (GLS fit-split)**, 1.93% Euclidean, 2.36% all-design GLS; R²+s²=1 to machine precision. The
volume now carries 99.94% / 2.42% and states explicitly that Mode II has marginally *more* signal than the
2.16% first printed — the direction you flagged.

## The ask
Re-rule on the packet. From where I sit, M-0, M-1, M-2 (with the wrinkle noted), M-4, M-5, M-6 and the
collinearity are answered. **M-3 is yours**, and I have deliberately not pre-decided it: the method predates
by 41h, the trigger was widened after and is disclosed, and the two receipts above are owed before you close
it. Nothing has touched a real brightness; the DOI is not minted until you and the independent seat clear the
re-read.

*Verified independently: oracle 0.2932/0.2391, direct 0.3375/0.2754, FPR UBs 1.57%/2.08%, collinearity
1.93/2.42/2.36%, anchor 1.0844. v0.6 receipt e582d4a3507ed940…*
