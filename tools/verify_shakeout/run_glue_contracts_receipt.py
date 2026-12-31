#!/usr/bin/env python3
"""Run CrossHair + Z3 on pure-Python glue contracts and write a SHA-256 receipt.

    python tools/verify_shakeout/run_glue_contracts_receipt.py
"""
import hashlib
import importlib.metadata
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SHAKE_DIR = os.path.join(REPO, "tools", "verify_shakeout")
GLUE_FILE = os.path.join(SHAKE_DIR, "glue_contracts.py")
RECEIPT_PATH = os.path.join(REPO, "receipts_tooling", "glue_contracts_crosshair_receipt.json")

TIMEOUT_PER_COND = 15
TARGETS = [
    "glue_contracts.blocking_gate_flags",
    "glue_contracts.strict_rank_gate_verdict",
]


def _sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _pkg_ver(name: str) -> str:
    try:
        return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        return "NOT_INSTALLED"


def _run_crosshair(qualname: str) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = SHAKE_DIR + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    cmd = [
        sys.executable, "-m", "crosshair", "check",
        "--per_condition_timeout", str(TIMEOUT_PER_COND),
        qualname,
    ]
    p = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=180)
    return {
        "target": qualname,
        "cmd": cmd,
        "returncode": p.returncode,
        "passed_no_counterexample": (p.returncode == 0),
        "stdout": p.stdout.strip(),
        "stderr": p.stderr.strip(),
    }


def main():
    results = [_run_crosshair(t) for t in TARGETS]
    all_ok = all(r["passed_no_counterexample"] for r in results)

    receipt = {
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "platform": platform.platform(),
        "method_limit": (
            f"Bounded SMT symbolic counterexample search (per_condition_timeout={TIMEOUT_PER_COND}s). "
            "Exit 0 means no counterexample was found within the timeout; it is not an unbounded proof "
            "like Lean 4. Covers pure-Python glue logic only (excludes NumPy/SciPy/Julia/PySR kernels)."
        ),
        "versions": {
            "python": sys.version.split()[0],
            "crosshair_tool": _pkg_ver("crosshair-tool"),
            "z3_solver": _pkg_ver("z3-solver"),
        },
        "source_file": "tools/verify_shakeout/glue_contracts.py",
        "source_sha256": _sha256_file(GLUE_FILE),
        "all_targets_passed": all_ok,
        "results": results,
    }

    os.makedirs(os.path.dirname(RECEIPT_PATH), exist_ok=True)
    with open(RECEIPT_PATH, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)

    print("=" * 74)
    print("CROSSHAIR + Z3 GLUE-CONTRACTS RECEIPT")
    print("=" * 74)
    print(f"  glue_contracts.py SHA-256 : {receipt['source_sha256']}")
    for r in results:
        status = "PASS (0 counterexamples)" if r["passed_no_counterexample"] else f"FAIL (rc={r['returncode']})"
        print(f"  {r['target']:40s} : {status}")
    print(f"  ALL TARGETS PASSED        : {all_ok}")
    print(f"  Receipt saved -> receipts_tooling/glue_contracts_crosshair_receipt.json")
    print("=" * 74)
    if not all_ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
