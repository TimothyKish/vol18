#!/usr/bin/env python3
"""Run known-good + known-bad shake-out checks for CrossHair+Z3 on native Windows
and emit a SHA-256-stamped tooling receipt.

    python tools/verify_shakeout/run_tooling_shakeout.py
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
RECEIPT_PATH = os.path.join(REPO, "receipts_tooling", "tooling_shakeout_receipt.json")


def _sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _run_crosshair(target_qualname: str, timeout: int = 120) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = SHAKE_DIR + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    cmd = [sys.executable, "-m", "crosshair", "check", target_qualname]
    p = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=timeout)
    return {
        "cmd": cmd,
        "returncode": p.returncode,
        "stdout": p.stdout.strip(),
        "stderr": p.stderr.strip(),
    }


def _pkg_ver(name: str) -> str:
    try:
        return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        return "NOT_INSTALLED"


def main():
    ch_file = os.path.join(SHAKE_DIR, "crosshair_shakeout.py")

    # CrossHair + Z3: known-good MUST pass (exit 0); known-bad MUST fail (exit != 0)
    ch_good = _run_crosshair("crosshair_shakeout.bounded_ratio")
    ch_bad = _run_crosshair("crosshair_shakeout.buggy_nonneg_diff")

    ch_good_ok = (ch_good["returncode"] == 0)
    ch_bad_caught = (ch_bad["returncode"] != 0)

    receipt = {
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "platform": platform.platform(),
        "scope_limit": (
            "CrossHair+Z3 verifies pure-Python glue logic (contracts, gating predicates, "
            "parsers, routing). It does NOT verify external NumPy/SciPy/Julia/PySR numerical kernels."
        ),
        "versions": {
            "python": sys.version.split()[0],
            "crosshair_tool": _pkg_ver("crosshair-tool"),
            "z3_solver": _pkg_ver("z3-solver"),
        },
        "fixture_hashes": {
            "crosshair_shakeout.py": _sha256_file(ch_file),
        },
        "crosshair_known_good_pass": ch_good_ok,
        "crosshair_known_bad_caught": ch_bad_caught,
        "pastalean_status": "UNSUPPORTED_ON_NATIVE_WINDOWS (PE/COFF 65535-symbol export cap + Unix-only resource module)",
        "windows_native_shakeout_passed": bool(ch_good_ok and ch_bad_caught),
        "details": {
            "crosshair_good": ch_good,
            "crosshair_bad": ch_bad,
        },
    }

    os.makedirs(os.path.dirname(RECEIPT_PATH), exist_ok=True)
    with open(RECEIPT_PATH, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)

    print("=" * 74)
    print("TOOLING SHAKE-OUT RECEIPT (WINDOWS NATIVE - CROSSHAIR + Z3)")
    print("=" * 74)
    print(f"  CrossHair known-good (bounded_ratio)    : {'PASS' if ch_good_ok else 'FAIL'}")
    print(f"  CrossHair known-bad  (buggy_nonneg_diff): {'PASS_CAUGHT' if ch_bad_caught else 'FAIL_MISSED'}")
    if ch_bad["stdout"]:
        print(f"  Counterexample emitted                  : {ch_bad['stdout']}")
    print(f"  PastaLean (native Windows)              : UNSUPPORTED_ON_NATIVE_WINDOWS")
    print(f"  WINDOWS NATIVE SHAKE-OUT PASSED         : {receipt['windows_native_shakeout_passed']}")
    print(f"  Receipt saved -> receipts_tooling/tooling_shakeout_receipt.json")
    print("=" * 74)


if __name__ == "__main__":
    main()
