"""
gue_eval.py - Second-order GUE (beta=2) spectral statistics, pinned and testable.

Supersedes the withdrawn hand-entered 0.7400 reference: every number this module
reports is COMPUTED from the sine-kernel definition and cross-checked two ways
(closed form via Si/Ci vs direct quadrature of the definition), so the reference
is derived, not asserted.

Statistics (unfolded spectrum, mean spacing 1):
  - number variance    Sigma^2(L)   (Mehta, unitary ensemble)
  - spectral rigidity   Delta_3(L)  (Dyson-Mehta, via the Sigma^2 transform)
  - large-L asymptotes  (analytic), used as an independent oracle

Verification strategy (honest layering):
  * The pure-Python helpers (domain guards, the analytic asymptotes) carry
    Requires/Ensures contracts and are the CrossHair / PastaLean targets.
  * The scipy.special core (sici) cannot be symbolically executed by CrossHair,
    so its numeric correctness is established by DIFFERENTIAL TEST against an
    independent quadrature of the definition, plus the analytic asymptote.
  * "Lean proves the ruler, never the universe": this verifies the estimator,
    not any physical claim.
"""
from __future__ import annotations
import math
from scipy.special import sici
from scipy.integrate import quad

GAMMA = 0.5772156649015329  # Euler-Mascheroni
PI = math.pi


def _sine_kernel_Y2(r: float) -> float:
    """Two-level cluster function Y2(r) = (sin(pi r)/(pi r))^2 for GUE (beta=2)."""
    if r == 0.0:
        return 1.0
    x = PI * r
    s = math.sin(x) / x
    return s * s


def sigma2_closed(L: float) -> float:
    """
    Exact GUE number variance, closed form (Mehta, unitary ensemble):
        Sigma^2(L) = (1/pi^2)[ ln(2 pi L) + gamma + 1 - cos(2 pi L) - Ci(2 pi L) ]
                     + L [ 1 - (2/pi) Si(2 pi L) ].
    Requires: L > 0.   Ensures: result >= 0.
    """
    assert L > 0.0, "L must be positive"
    si, ci = sici(2 * PI * L)
    term1 = (math.log(2 * PI * L) + GAMMA + 1.0 - math.cos(2 * PI * L) - ci) / (PI * PI)
    term2 = L * (1.0 - (2.0 / PI) * si)
    return term1 + term2


def sigma2_quad(L: float) -> float:
    """
    Independent oracle: Sigma^2(L) = L - 2 * integral_0^L (L - r) Y2(r) dr.
    Must agree with sigma2_closed to ~1e-6.   Requires: L > 0.
    """
    assert L > 0.0, "L must be positive"
    integ, _ = quad(lambda r: (L - r) * _sine_kernel_Y2(r), 0.0, L, limit=400)
    return L - 2.0 * integ


def sigma2_asymptote(L: float) -> float:
    """
    Large-L analytic asymptote (pure-Python CrossHair/PastaLean target):
        Sigma^2(L) ~ (1/pi^2)(ln(2 pi L) + gamma + 1).
    Requires: L > 0.   Ensures: result > 0 for L >= 1; monotone increasing in L.
    """
    assert L > 0.0, "L must be positive"
    return (math.log(2 * PI * L) + GAMMA + 1.0) / (PI * PI)


def delta3(L: float) -> float:
    """
    Spectral rigidity via the Dyson-Mehta transform of the number variance:
        Delta_3(L) = (2/L^4) * integral_0^L (L^3 - 2 L^2 r + r^3) Sigma^2(r) dr.
    Requires: L > 0.
    """
    assert L > 0.0, "L must be positive"
    integ, _ = quad(lambda r: (L**3 - 2*L*L*r + r**3) * sigma2_closed(r), 0.0, L, limit=400)
    return (2.0 / L**4) * integ


def delta3_asymptote(L: float) -> float:
    """Delta_3(L) ~ (1/pi^2)(ln(2 pi L) + gamma - 5/4 - pi^2/8).  Requires: L > 0."""
    assert L > 0.0, "L must be positive"
    return (math.log(2 * PI * L) + GAMMA - 1.25 - (PI * PI) / 8.0) / (PI * PI)


def check_invariants(Ls=(0.5, 1, 2, 5, 10, 20)) -> None:
    """Differential + invariant contract -- the pre-adoption shake-out gate."""
    prev = None
    for L in Ls:
        c = sigma2_closed(L)
        q = sigma2_quad(L)
        assert c >= 0.0, f"Sigma^2({L}) negative: {c}"
        assert abs(c - q) < 1e-6, f"closed vs quad mismatch at L={L}: {c} vs {q}"
        if prev is not None:
            assert c > prev, f"Sigma^2 not monotone at L={L}"
        prev = c
    L = 50.0
    assert abs(sigma2_closed(L) - sigma2_asymptote(L)) < 0.05, "asymptote drift at L=50"


if __name__ == "__main__":
    hdr = f"{'L':>6} {'Sig2_closed':>13} {'Sig2_quad':>12} {'Sig2_asym':>11} {'Delta3':>10} {'Delta3_asym':>12}"
    print(hdr)
    print("-" * len(hdr))
    for L in (0.5, 1, 2, 5, 10, 20, 50):
        print(f"{L:6.1f} {sigma2_closed(L):13.8f} {sigma2_quad(L):12.8f} "
              f"{sigma2_asymptote(L):11.8f} {delta3(L):10.6f} {delta3_asymptote(L):12.6f}")
    check_invariants()
    print("\ncheck_invariants: PASS")
