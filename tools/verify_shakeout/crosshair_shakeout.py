"""Trivial known-good and known-bad fixtures for CrossHair + Z3 shake-out."""


def bounded_ratio(a: int, b: int) -> float:
    """Exact IEEE-754 float64 postcondition for arbitrary-precision positive ints
    (lo / hi can underflow to 0.0 for huge ints, so the true lower bound is 0.0 <=).
    pre: a > 0
    pre: b > 0
    post: 0.0 <= __return__ <= 1.0
    """
    lo = a if a <= b else b
    hi = b if a <= b else a
    return lo / hi


def buggy_nonneg_diff(x: int, y: int) -> int:
    """Deliberate negative fixture: claims x - y >= 0 for all ints (false when x < y).
    post: __return__ >= 0
    """
    return x - y
