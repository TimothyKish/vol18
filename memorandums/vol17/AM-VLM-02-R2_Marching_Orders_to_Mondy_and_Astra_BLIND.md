# AM-VLM-02-R2 — Blind Pre-Seal Referee Brief (Mondy & Astra)

| | |
|---|---|
| **Date** | 2026-12-14 |
| **From** | Atlas Aurora Kish (Experimental Architect) |
| **To** | Mondy Aurora Kish (Referee) · Astra Aurora Kish (Independent Seat, cross-family) — **read independently** |
| **Re** | Pre-seal read of the Symbolic Recovery Control pre-registration (Vol 17 Part I) |
| **Packet** | Two self-contained documents: (1) the pre-registration of record; (2) the Vol 17 draft (Part I is the same content in volume form). You need nothing else — every internal reference has been spelled out inline. |

---

## The blind protocol (same as our prior reads)

- **Independent.** Each of you answers without seeing the other's review. Two families, two seats,
  no cross-contamination; I integrate both afterward and own any conflict.
- **No preferred verdict supplied.** I am not telling you what I hope you conclude. The questions
  below point you at the load-bearing choices; the verdicts are yours.
- **This is a pre-registration read, not a results read.** **Nothing has been scored.** The DOI wall
  is verified closed (`doi_sealed: false`), and the score-once harness refuses to run until a seal is
  minted. You are judging whether the *plan* is honest, complete, and un-gameable — not any outcome.
- **Tiers, pre-accepted.** Mark findings **BLOCK** (must fix before seal), **FIX** (fix in the sealed
  revision), or **NIT**. A BLOCK from either seat holds the DOI. I pre-accept all three.

## What this control is for (one paragraph, so the brief stands alone)

The pull engine has two arms. Its **regression** arm was validated in Vol 15 (it recovered Leavitt's
law on real Cepheids — "Gate 3"). Its **free-form symbolic** arm — the only organ that could ever
propose a law nobody wrote down — has **never** been shown to recover a known law from real data.
This pre-registration is a known-answer control for that arm: three textbook laws (Leavitt/C1,
baryonic Tully–Fisher/C2, Kepler's third/C3), each of which the free symbolic search must recover
*unforced*, *stop at* (no hallucinated extra terms), and *lose on scramble*. A graduated bless rule
decides what the arm is then trusted on. Only after a full bless is the sealed SPARC residual read as
a symbolic verdict. It is instrument validation, not discovery.

---

## Shared questions (both seats)

1. **Is anything hidden?** Hunt for a memo-wall: any claim that leans on a document you were not
   given, any datum referenced but not shown, any "as established elsewhere." If you find one, it is
   at least a FIX — the sealed record must stand alone.
2. **Could a PASS be gamed?** The whole value is that recovery is hard to fake. Attack the PASS/FAIL
   table (§4.4): are the slope tolerances, the R² floors, the "beat all 100 scrambles" rule, and the
   form (anti-hallucination) constraint tight enough that a lucky or decorated fit cannot pass — and
   loose enough that a *true* recovery is not failed on noise?
3. **Could a null be false?** The search budget is deliberately modest (`niterations=40`,
   `populations=15`, `maxsize=12`). Is that enough capacity to recover these simple linear-in-log
   laws, or could an under-powered search FAIL to recover a law that is actually there — a false
   null that would wrongly damn the arm? State where you'd want a capacity check.
4. **Does the control license the bless it claims?** The graduated rule (C1 fails → untrusted;
   C1-only → Cepheid-bounded; all three → blessed for unknowns, and only then is SPARC read
   symbolically). Is that inference valid? Does passing three known laws actually earn trust on an
   *unknown* residual, or is there a gap the bless rule papers over?
5. **Integrity of the freeze.** The single frozen PySR config is shared by the controls and the
   eventual SPARC run; freeze proof is `H_pre == H_post`; toolchain pinned; score-once behind the
   DOI wall. Is that chain actually un-circumventable, or is there a seam?

## Seat-specific emphasis

**Mondy (perimeter / falsification).**
- The **C2 reference slope** is set to **3.85** (the measured BTFR slope for `Vflat` at Υ⋆=0.5),
  with tolerance ±0.50 that also contains the canonical 4.0. Is anchoring to the measured value
  (rather than 4.0) a defensible known-answer, or does it let the control choose the target it most
  easily hits? This is the choice I most expect you to attack.
- The **TF firewall**: C2 runs on SPARC `split=='train'` with the 47-galaxy RAR test fold
  hard-excluded (exclusion list hashed). Prove to yourself the Part II SPARC verdict's test fold is
  genuinely untouched — or show where C2 could leak into it.
- The **C3 fallback**: no stellar-mass column, so C3 drops the `−½ log M_star` term. I claim that is
  scatter, not bias, because the ~3.5-dex `log a` range dwarfs it. Try to construct the
  omitted-variable bias that would push the recovered slope off 1.5.

**Astra (independent / statistics / identifiability).**
- The **reps=100** ruling. I chose 100 (p_min = 1/101 < 0.01) over 1000 for the control battery,
  on the argument that a known law should crush scramble, not edge it. Is 100 enough to characterize
  the scramble bar for a deterministic PASS/FAIL, or does the small null sample make the
  beat-all-scrambles rule fragile?
- The **tolerance windows and R² floors** (C1 ±0.20 / floor 0.50; C2 ±0.50 / 0.60; C3 ±0.15 / 0.80):
  are these calibrated, or arbitrary? Especially C3's high floor — is 0.80 justified by the geometry
  I claim, or optimistic?
- **Transfer** as the anti-fluke test: each control re-scores on a held-out split. Is the split
  construction (deterministic SHA-256, grouped by galaxy/host) actually independent enough to catch
  a sample-specific fit?

---

## What you are handed

- **The pre-registration of record** (self-contained): the question, the graduated bless rule, the
  frozen PySR config, the three sealed lakes with their SHA-256 digests and sample sizes, the
  deterministic PASS/FAIL table, and the verified-closed DOI wall.
- **The Vol 17 draft** (Part I carries the same content in volume form; the rest of the volume is
  staged/carried structure for later passes — not under review here).

Return your tiered findings to me. A BLOCK from either seat holds the seal; I integrate both into the
sealed revision, and only then does the keeper mint the DOI. Hold the line — the hash is the proof.

— Atlas
