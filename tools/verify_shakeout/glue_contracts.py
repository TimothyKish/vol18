"""Pure-Python glue-logic contracts checked symbolically by CrossHair + Z3.

Scope: pure-Python gating and rank-gate glue logic (mirrors run_symbolic_controls.py).
Does NOT cover external NumPy/SciPy/Julia/PySR numerical kernels.
"""
import math
from typing import Dict, List, Optional, Tuple


def blocking_gate_flags(flags: Dict[str, bool], doi_record: Optional[str]) -> List[str]:
    """Return sorted list of blocking gate keys (mirrors assert_sealed).

    Guarantees:
      - A missing or blank doi_record ALWAYS blocks ("doi_record" in result).
      - Any non-underscore flag set to False ALWAYS blocks.
      - Empty result implies doi_record is non-blank and all non-underscore flags are True.

    post: (doi_record is None or doi_record.strip() == "") <= ("doi_record" in __return__)
    post: all((k in __return__) for k, v in flags.items() if (not k.startswith("_")) and (v is not True))
    post: (len(__return__) == 0) <= (doi_record is not None and doi_record.strip() != "")
    """
    blocking: List[str] = []
    for k, v in flags.items():
        if not k.startswith("_") and v is not True:
            blocking.append(k)
    if doi_record is None or doi_record.strip() == "":
        if "doi_record" not in blocking:
            blocking.append("doi_record")
    blocking.sort()
    return blocking


def strict_rank_gate_verdict(s0: float, null_scores: List[float]) -> Tuple[int, bool, float]:
    """Pure-Python core of evaluate_rank_gate (strict b == 0 rank gate).

    pre: math.isfinite(s0)
    pre: len(null_scores) > 0
    pre: all(math.isfinite(x) for x in null_scores)
    post: 0 <= __return__[0] <= len(null_scores)
    post: __return__[1] == (__return__[0] == 0)
    post: (s0 in null_scores) <= (not __return__[1])
    post: 0.0 < __return__[2] <= 1.0
    """
    b = 0
    for x in null_scores:
        if x >= s0:
            b += 1
    strict_pass = (b == 0)
    p_val = (1.0 + b) / (len(null_scores) + 1.0)
    return (b, strict_pass, p_val)
