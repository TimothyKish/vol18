# AM-V18-02-R2 — Referee Ruling (Mondy, blind)
**Referee:** M. Kish · 2026-12-27 · Hubble-Tension Residual Pre-Registration v0.3
**Astra not consulted.**

# VERDICT: **HOLD-FOR-PATCH**

Seven executable patches. None reopens the design — the residual reformulation is right, the
degeneracy section is the most honest writing in the slate, and Lyra's sign fix is correct.

**But §4 confronts the degeneracy that affects the offset — the part the memo itself says is *not*
the test — and nothing confronts the degeneracy that affects the shape, which the memo says *is*
the test.** That is M-1, and it is the ruling.

---

# M-1 — The shape channel has an unconfronted ΛCDM-internal degeneracy

§4 is titled *the load-bearing section* and spends its length on M_B–H₀. Correctly: that degeneracy
is real and it is handled. But §4.2 then says the shape is *"immune to both H₀ and M_B (both
z-flat)"* and calls it **"the genuine unknown."**

Immune to those two. **Not immune to Ω_m** — and §1 freezes Ω_m at Planck's 0.3153 while Pantheon+
constrains it independently, with SN-only fits landing nearer 0.33–0.35.

I computed what an Ω_m mismatch does to Δμ(z) at fixed H₀, over a realistic Pantheon+ redshift
distribution (N = 1,570, z ∈ [0.01, 2.24]), then fit $\Delta\mu = a + \beta\log_{10}(1+z)$:

| Ω_m | offset $a$ | **slope $\beta$** | total swing | vs the §5 thresholds |
|---|---|---|---|---|
| 0.29 | −0.0001 | **+0.1057** | 0.0535 | **exceeds $\beta_{\rm plant}=0.10$** |
| 0.30 | −0.0001 | +0.0633 | 0.0320 | 3× $\beta_{\min}$ |
| 0.33 | −0.0000 | −0.0592 | −0.0300 | 3× $\beta_{\min}$ |
| 0.35 | −0.0001 | **−0.1374** | −0.0695 | **exceeds $\beta_{\rm plant}$** |

Three things follow, and the third is the one that matters.

1. **A plausible Ω_m offset produces a larger slope than the planted signal.** At Ω_m = 0.35 the
   induced β is 0.137 against a planted 0.10.
2. **$a \approx 0$ in every row.** An Ω_m mismatch is a *pure shape* effect. It puts nothing in the
   offset channel and everything in the shape channel.
3. Therefore **the degeneracy lands entirely in the channel §4 calls the genuine test, and not at
   all in the channel §4 spends its length defending.**

A recovered z-structure at β ~ 0.06–0.14 is, on the current pre-registration, indistinguishable
from "Pantheon+ prefers a slightly different Ω_m than Planck" — which is not new physics, not a
tension signal, and entirely within ΛCDM.

**Required patch.** Give Ω_m the same treatment §4 gives M_B, before the seal:
- State that the frozen baseline fixes Ω_m at the Planck value and that the SN data constrain it
  independently.
- Compute and **pre-register the Δμ(z) template** a stated Ω_m offset produces over the Pantheon+
  range (the numbers above are a starting point; use the real z distribution once the cuts are
  fixed).
- Pre-declare the disposition: a recovered shape consistent with that template **in magnitude and
  form** is attributed to an Ω_m offset — a clean, publishable ΛCDM-internal result — **not** to
  PREDICTIVE-GAIN, unless it is distinguishable from the template by a pre-stated criterion.

Without this, PREDICTIVE-GAIN has no defence against the most mundane available explanation, and
it is the outcome that would be carried loudest.

---

# M-2 — β_min = 0.02 is not resolvable, and the escape clause has no ceiling

§5 declares a minimum-useful amplitude of **β = 0.02 mag/dex** — *"the smallest slope the frozen
budget must still resolve."* Over the Pantheon+ range (log₁₀(1+z) sd ≈ 0.0896, N ≈ 1,570):

| per-SN σ | σ_β | β_min = 0.02 | β_plant = 0.10 |
|---|---|---|---|
| 0.15 mag (stat-only) | 0.0423 | **0.47σ** | 2.37σ |
| 0.20 mag (modest SYS) | 0.0563 | **0.36σ** | 1.78σ |
| 0.25 mag (conservative STAT+SYS) | 0.0704 | **0.28σ** | 1.42σ |

**β_min sits below 1σ on every error model.** The §5 escape clause — *"if it cannot at the real
noise level, the min-useful amplitude is raised as a declared pre-seal calibration"* — is therefore
going to fire. The discipline around it is right (declared, pre-seal, never post-hoc). **What is
missing is a ceiling.**

Nothing currently stops β_min from being raised to 0.15 or 0.25 and the target still returning
VALID-NULL. A null that excludes only slopes above 0.25 mag/dex bounds nothing physically
interesting — evolving-w and local-inhomogeneity signatures live at 0.02–0.05 — and §9's
VALID-NULL explicitly requires *"target powered."*

**Required patch.** Declare the ceiling now: if the pre-seal calibration forces β_min above a
stated value, the terminal outcome is **UNRESOLVED, declared before the seal**, and the read does
not happen. Pick the value from the physics, not from what the budget can reach. Note that
β_plant = 0.10 is itself only 1.4–2.4σ — the control is being planted close to the noise floor.

---

# M-3 — Do not report an H₀,eff number at all

§7: *"Readability: H₀,eff = 67.36 · x₂."*

That line manufactures the one string in this entire volume most certain to be over-read:
**"H₀,eff ≈ 73."** An anchor-conditional flag in a receipt does not survive a screenshot, a
summary, or a press mention. The number travels; the flag does not.

And it adds nothing. **x₂ already carries all the information.** The conversion to km/s/Mpc
requires the anchor, and therefore returns the anchor's own H₀ by construction — which §4 already
says in words.

**Required patch.** Report **x₂ with its anchor named**, and state that converting x₂ to km/s/Mpc
reproduces the declared anchor's H₀ by construction and is therefore not reported as a value.
Delete the readability conversion. This is the cheapest patch on the page and the one that most
directly answers your own Ask 1.

---

# M-4 — x₂ must not enter the Frame until the Frame is pre-registered

**This is the 16/π leak, and it is not in the search.** (Ask 4, answered properly below: the search
firewall is structurally sound.)

Vol 17's Rule 6 requires the Frame's *"single dimensionless quantity compared across scales"* to be
**named in advance**. Vol 17 §"The Frame, Pre-Registered" states the four requirements — and does
not fill any of them. The slot is still empty, exactly as I flagged on the v0.2 slate.

AM-V18-02 §7 commits x₂ as *"a single entry in the cross-scale Frame loop table (AM-FRAME-01)."*
**A target is being sealed that feeds an unregistered comparison.** x₂ is dimensionless; so is
16/π. If the Frame's quantity is chosen after x₂ and the other targets have returned values, the
choice can be made to make things line up — and that is the failure Rule 6 exists to prevent,
arriving through Rule 6's own unfilled slot.

**Required patch.** One sentence in §7: **x₂ is reported standalone and is not entered into any
Frame table until the Frame protocol is itself pre-registered and sealed.** Or name the quantity
first. Either closes it; leaving the commitment open does not.

---

# M-5 — Pre-declare the pipeline-validation band on Δμ₀

§4 states the expected offset is *"near Δμ₀ ≈ −0.176 mag"* and treats reproduction as
pipeline-validation. **There is no tolerance on it.** §5's ±0.02 governs the *planted* recovery,
not the real read.

So if the live run returns −0.14, nothing pre-registered says whether that is a pipeline fault, a
sample-cut effect, the Ω_m mismatch of M-1 leaking into the constant, or something interesting.
That call would be made after seeing the number.

And the expected value is *not* exactly −0.176: the cuts change the sample, the per-CID
inverse-variance combination reweights, and an Ω_m mismatch projects a small amount onto the
constant. **Declare the band now, with those three effects budgeted into it.**

---

# M-6 — Keep the companion mode, but reframe it; its agreement is not corroboration

Your Ask 2. The optional anchor-marginalized read is **honest in intent and hazardous in
presentation**, and the memo's own reasoning shows why.

§4 says marginalizing M_B *"returns the data's own calibration (~73), not a blended value."* That
is correct — and it means **both modes return the same number by construction.** Pantheon+
magnitudes *are* the SH0ES calibration, so declaring the anchor and floating it land in the same
place necessarily.

The hazard is that two routes agreeing reads as robustness. It is not robustness. It is one fact
reported twice.

**It should not be struck — it should be reframed into the thing it can actually test.** Marginalize
M_B and **compare the fitted M_B against the published Pantheon+ fiducial.** Agreement is a genuine
consistency check on the baseline, the cuts, and the combination. Disagreement is a pipeline bug
caught before the shape is read. That is informative; "a second route to 73" is not.

Whichever form it takes, it carries one mandatory line: **the two modes agree by construction and
their agreement carries no evidential weight.**

---

# M-7 — §3's representation limit is load-bearing and belongs in §8

§3 names the limit correctly: *"a sharp transition (a step at z_t) is named as a representation
limit."* Good.

But it is stated as a technicality, and it is not one. **The local-void / inhomogeneity
explanation — one of the most-discussed late-time accounts of the tension — is precisely a low-z
confined offset, i.e. the step-like form the instrument cannot express.** The frozen set
{+,−,×,÷,log,sqrt} over {z, log(1+z)} at maxsize 12 cannot write it.

So a VALID-NULL from this instrument means: *no smooth low-order z-structure* — while remaining
blind to one of the leading candidate structures. That materially narrows what the null bounds,
and it belongs in **§8's honest expectation**, where the reader meets the claim, not in §3 among
the mechanics.

---

# ANSWERS TO YOUR FIVE ASKS

**1 — §4 degeneracy and the offset-vs-shape split.** The *prose* is clean; I could not break it.
The *reported quantity* is not, because the volume will contain "H₀,eff ≈ 73" (M-3). And the split
itself is incomplete: the shape side has its own unconfronted degeneracy (M-1).

**2 — The companion mode.** Not a smuggled between-the-camps narrative — the memo is explicitly
right that it returns ~73, not a blend, and says so. The risk is the opposite one: false
corroboration from two constructively-identical routes. Keep it, reframe it (M-6).

**3 — Terminal-outcome mapping.** **CALIBRATION-OFFSET-ONLY is correctly placed** under VALID-NULL.
Its scientific content is "no z-structure," which is a null on the shape; the constant is
anchor-conditional and carries no H₀ information, so it cannot be a finding. **CONTROL-FAIL →
unscored holds** — §5 and §9 state it twice and consistently, and "(not a null)" is the right
emphasis. The weak point is not the mapping but the **"powered"** precondition on VALID-NULL,
which M-2 leaves undefended.

Minor: *"UNRESOLVED pending amendment"* (§9, two-mode disagreement) — an amendment chosen after
seeing which mode failed is a post-hoc choice. Say that any such amendment is itself pre-registered
and sealed before running, or UNRESOLVED stands as terminal.

**4 — Seeding firewall.** **The search firewall is structurally sound.** The search sees
{z, log₁₀(1+z), nuis₁, nuis₂} → Δμ with six operators and no offered constant; x₂ is computed
afterwards from the recovered constant by a fixed formula. There is no path from the search to
16/π or to any constant. §8's retirement of the scalar framing is correct and the unit argument is
right. **The leak is downstream, in the Frame's unfilled slot** — M-4.

**5 — Sign correctness.** **Confirmed independently.** Δμ₀ = −0.176 → x₂ = 10^(+0.0352) = 1.08443 →
H₀,eff = **73.05** against SH0ES 73.04. Reverse: 73.04/67.36 = 1.084323 → Δμ₀ = **−0.17579**. The
wrong sign gives x₂ = 0.92215 → 62.12, as §4 warns. Physical direction checks out: data on the
high-H₀ scale sit *below* a low-H₀ baseline. **§3, §4 and §7 are mutually consistent** — same
formula, same sign, and §5 plants the same −0.176. Lyra's catch was right and the fix is tied down
correctly.

---

# TWO RECORD ITEMS

**The unparking cites the wrong half of its own condition.** Vol 17 §"Sequencing" retires the
D-horizon parking with: *"A 2D engine is not required for this residual read; the earlier parking,
which waited on one, is retired."* But the parking was **two** conditions — the independent seat's
sharpening was that a 2D engine *alone* does not resolve the measurement-vs-inference systematics
question, so it stayed parked behind **both**. The retirement addresses only the engine.

The better justification is available and the memo has already earned it: **the parking is retired
because the claim was narrowed to the shape, which is immune to the systematics question that
caused the parking.** Say that instead.

*And a pattern worth naming, because it is now three.* Vol 16 §1.3 put a conclusion in a referee's
mouth; the v0.1 slate attributed "headroom ≈0.14 (Mondy)" to a comparison I had not made; this
retires a parking against half of the condition that set it. Each was caught and fixed, which is
the system working. But the compression step — restating a seat's finding in one clause — is where
it keeps happening. **Quote the condition, then answer it.**

**Vol 17's §3.6 draftbox is stale.** It still reads *"SEAL-READY … What remains is the confined
final re-read … and the keeper's seal"* while the title page carries a minted DOI
(`10.5281/zenodo.25644392`) and the header comment says *"Published edition v1.0 … Part I
pre-registration sealed."* A reader cannot tell from the volume whether Vol 17 is sealed-and-unrun
or still awaiting seal — and AM-V18-02 is hard-conditional on exactly that state. It is **sealed
and unrun**; the draftbox should say so in past tense.

---

# WHAT CLEARS THIS TO SEAL

M-1 and M-2 are the two that change what a verdict means. M-3 and M-4 are one sentence each. M-5,
M-6 and M-7 are paragraph-level. None reopens the design.

**On the document itself.** §4 is the best thing the programme has written about a degeneracy — it
takes the result the volume would most like to claim and labels it pipeline-validation in its own
headline. That instinct is why M-1 is worth fixing rather than fatal: you already know how to do
this, and you did it for the wrong channel.

*— M. Kish, Referee, Aurora Protocol, 2026-12-27*
