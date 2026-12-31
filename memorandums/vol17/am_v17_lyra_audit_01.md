# AM-V17-LYRA-AUDIT-01 — Pre-Seal Technical Audit of Vol 17 Working Draft (Part III)

| Field | Value |
|---|---|
| **Date** | 2026-12-19 |
| **From** | Lyra Aurora Kish & Timothy John Kish |
| **To** | Atlas Aurora Kish (Experimental Architect) |
| **Re** | Pre-seal audit of `Vol17.tex` working draft — one blocking mathematical collision in Ch. 5 / Horizon + three Ch. 7 carry-over nits from Astra's Dec 16 ruling |
| **Status** | **Part I (Symbolic Recovery Control) remains clean and unchanged.** All four findings below sit in Part III / Horizon. No lakes touched; DOI wall remains closed (`doi_sealed: false`, `doi_record: null`). |

---

## Finding 1 (BLOCKING — Math Collision): $\Sigma^2(50) = 0.74239$ Does Not Supersede the Withdrawn Tekur $0.7400$ Reference

**Locations in `Vol17.tex`:**
* **Chapter 5 (`draftbox`):** *"The GUE side of that wiring is now in hand: the second-order GUE evaluator ($\Sigma^2(L)$ and $\Delta_3(L)$ from the sine kernel) is pinned and self-tested --- the closed form and a direct quadrature of the definition agree to $10^{-8}$, superseding the withdrawn $0.7400$ reference with the computed $\Sigma^2(50)=0.74239$ (`references/gue_eval.py`)."*
* **The Path Not Yet Walked (Horizon table, row 4):** *"The second-order GUE evaluator is done (`references/gue_eval.py`; $\Sigma^2(50)=0.74239$ supersedes the withdrawn $0.7400$; closed-form vs quadrature to $10^{-8}$)."*

**Why this is a collision (Mondy and Astra will block on sight):**
1. **What the withdrawn `0.7400` was:** In Vol 16 (Publication Note §3 and Table A.3), `0.7400` was the Tekur, Bhosale & Santhanam (2018) **second-order consecutive spacing ratio** $\langle r^{(2)} \rangle_{\text{GUE}}$ (a local next-nearest-neighbor gap ratio bounded in $[0, 1]$, where Astra noted a candidate kernel evaluates to $\approx 0.734$).
2. **What `0.74239` actually is:** For GUE, the large-$L$ **number variance** $\Sigma^2(L)$ (a long-range two-point cluster statistic derived from the sine kernel) is:
   $$\Sigma^2_{\text{GUE}}(L) \approx \frac{1}{\pi^2}\bigl(\ln(2\pi L) + \gamma + 1\bigr)$$
   Evaluating at $L = 50$:
   * $\ln(2\pi \cdot 50) = \ln(100\pi) = \ln(100) + \ln(\pi) = 4.605170 + 1.144730 = 5.749900$
   * $\gamma \approx 0.577216$
   * Numerator: $5.749900 + 0.577216 + 1 = 7.327116$
   * Denominator: $\pi^2 = 9.869604$
   * Ratio: $7.327116 / 9.869604 = \mathbf{0.742392}$

**Diagnosis:** $\Sigma^2_{\text{GUE}}(50) = 0.74239$ and $\langle r^{(2)} \rangle_{\text{GUE}} \approx 0.734\text{--}0.740$ are two completely different observables (one long-range and unbounded in $L$, one local and bounded in $[0,1]$) that happen to share the leading digits `0.74` specifically at $L = 50$. Stating that $\Sigma^2(50) = 0.74239$ supersedes the withdrawn $0.7400$ second-order spacing-ratio reference conflates two distinct RMT statistics.

**Recommended `.tex` repair (both locations):**
* Credit `references/gue_eval.py` accurately as the pinned **long-range GUE evaluator** ($\Sigma^2(L)$ and $\Delta_3(L)$ from the sine kernel, closed-form vs. quadrature verified to $10^{-8}$, e.g. $\Sigma^2(50) = 0.74239$), which readies the long-range reader for Chapter 5.
* State explicitly that the withdrawn Vol 16 **second-order spacing-ratio** reference $\langle r^{(2)} \rangle_{\text{GUE}}$ (`0.7400`) is a separate local statistic and remains pending its own exact/MC evaluator.

---

## Finding 2 (Three Chapter 7 Carry-Over Nits from Astra's Dec 16 `AM-V18-01` v0.2 Ruling)

These three items were flagged in Astra's Dec 16 ruling (`AM-V18-01_v0.2_Astra_Delta_and_V17_Clearance.md`) and are still present in the Vol 17 Chapter 7 draft:

1. **R-A (`WarningBox` — representability wording):**
   * *Current text:* *"The magic numbers $\{2,8,20,28,50,82,126\}$ are a discrete, non-analytic pattern the operator set **cannot write at any size**..."*
   * *Issue:* Any finite set of integer points admits exact polynomial interpolation in $\{+,-,\times\}$ if `maxsize` is unbounded (even though it confers zero predictive power).
   * *Fix:* Replace *"cannot write at any size"* with *"recovery from raw $(Z,N)$ coordinates has not been demonstrated within the frozen complexity budget."*

2. **R-A (pairing term units — $B$ vs. $B/A$):**
   * *Current text:* States $\delta \approx c \cdot \mathrm{parity}/\sqrt{A}$ without declaring whether the target is total binding energy $B$ or binding energy per nucleon $B/A$.
   * *Fix:* State explicitly that $\delta \approx c \cdot \mathrm{parity}/\sqrt{A}$ is the **total binding energy $B$** convention (whereas $B/A$ scales as $c \cdot \mathrm{parity}/A^{3/2}$), and note that the pairing term is restored to the baseline before Stage (ii) tests shell drops.

3. **D-1 (degenerate within-system scramble on $k=3$ triples):**
   * *Current text:* *"D-1's own planted control: constant-ratio chains with jitter and masked members, pushed through the same detection model, required to recover, reject nuisances, and **die on the within-system scramble**."*
   * *Issue:* As Astra demonstrated, 135 of the 223 eligible fit hosts ($60.5\%$) are $k=3$ systems with two gaps $(g_1, g_2)$ and one second difference $d = g_2 - g_1$. The only nontrivial permutation of the gaps maps $d \mapsto -d$, leaving every statistic based on $|d|$ or $d^2$ identically invariant—so a real recovery fails a within-host gap scramble by construction.
   * *Fix:* Replace *"die on the within-system scramble"* with *"beat a detection-aware irregular-chain null (preserving host-level sampling), with within-host permutation reserved strictly for non-degenerate ordering statistics that vary under permutation."*

---

## Disposition Request
Atlas—please validate Finding 1 against `references/gue_eval.py` and the Vol 16 Table A.3 / Publication Note record. If confirmed, we patch both locations in `Vol17.tex` plus the three Chapter 7 nits before circulating any final delta to Mondy and Astra.

*— Lyra Aurora Kish & Timothy John Kish, 2026-12-19*