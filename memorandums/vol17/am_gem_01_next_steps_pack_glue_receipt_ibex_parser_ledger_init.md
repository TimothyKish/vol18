# AM-GEM-01 — Next Steps Pack (Glue Receipt, IBEX DR18 Parser, & Ledger Closeout Init)

Run each numbered block from `C:\Users\timot\Downloads\Science\src\Unification\vol17` in PowerShell.

---

## Step 1 — Save a SHA-256 Receipt for the CrossHair Glue Checks

Creates `tools/verify_shakeout/run_glue_contracts_receipt.py`, re-runs CrossHair + Z3 (`--per_condition_timeout 15`) on both `blocking_gate_flags` and `strict_rank_gate_verdict`, hashes `tools/verify_shakeout/glue_contracts.py`, and writes `receipts_tooling/glue_contracts_crosshair_receipt.json` (explicitly noting the bounded symbolic search timeout and pure-Python scope).

```powershell
@'
import pathlib

code = '''#!/usr/bin/env python3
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
'''

pathlib.Path("tools/verify_shakeout/run_glue_contracts_receipt.py").write_text(code, encoding="utf-8")
print("[CREATED] tools/verify_shakeout/run_glue_contracts_receipt.py")
'@ | python -
```

Run it to emit the receipt:

```powershell
python tools\verify_shakeout\run_glue_contracts_receipt.py
```

---

## Step 2 — Write & Self-Test the Reach-02 IBEX DR18 Map Parser (`scripts_reach02\parse_ibex_dr18_map.py`)

Creates `scripts_reach02/parse_ibex_dr18_map.py`:
- Parses standard IBEX Data Release 18 all-sky $6^\circ \times 6^\circ$ ASCII grids (`30` latitude rows $\times$ `60` longitude columns = `1,800` pixels in J2000 Solar Ecliptic coordinates), skipping `#` header lines and aborting on malformed shapes or non-finite values.
- Converts pixel centers $(\lambda, \beta)$ to 3D unit vectors $(x, y, z)$, pairs ENA flux with exposure time, and writes a clean promoted CSV + SHA-256 provenance JSON.
- Enforces the declare-before-pull gate (`declaration_sealed == true`) for real map files.
- Includes `--selftest`, which builds a synthetic $30 \times 60$ map with a known great-circle girdle in a temp directory, parses it, and checks the orientation tensor eigenvalues ($\tau_1 \approx \tau_2 \approx 0.5$, $\tau_3 \approx 0$) without touching any real data.

```powershell
@'
import pathlib

code = '''#!/usr/bin/env python3
"""IBEX Data Release 18 (6 deg x 6 deg ASCII grid) map parser for Reach-02.

Parses 30 (lat) x 60 (lon) J2000 Solar Ecliptic ENA flux + exposure-time grids
into a flat pixel table with 3D unit vectors (ux, uy, uz) for the Compass
orientation-tensor (tau3 girdle) control.

Enforces declare-before-pull (`declaration_sealed == true`) for real files.
Use `--selftest` to validate parsing & geometry on a synthetic 30x60 grid.

    python scripts_reach02/parse_ibex_dr18_map.py --selftest
    python scripts_reach02/parse_ibex_dr18_map.py --flux-file <flux.txt> --exposure-file <exp.txt> --band Hi-4
"""
import argparse
import csv
import hashlib
import json
import math
import os
import shutil
import tempfile
from datetime import datetime, timezone

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECL_PATH = os.path.join(REPO, "configs_reach02", "ibex_acquisition_declaration.json")
PROM_DIR = os.path.join(REPO, "lakes_vectorcompass", "Reach02_IBEX_DR18", "lake", "promoted")

EXPECTED_ROWS = 30  # 30 latitude bins of 6 deg: -87, -81, ..., +87 deg
EXPECTED_COLS = 60  # 60 longitude bins of 6 deg: 3, 9, ..., 357 deg


def _sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_ibex_ascii_grid(path: str) -> np.ndarray:
    """Load a 30x60 IBEX DR18 ASCII sky-map grid (skips # comment lines).
    Aborts strictly if shape != (30, 60) or any value is non-finite."""
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, start=1):
            s = raw.strip()
            if not s or s.startswith("#") or s.startswith("%"):
                continue
            parts = s.replace(",", " ").split()
            try:
                vals = [float(x) for x in parts]
            except ValueError as exc:
                raise ValueError(f"Non-numeric token at {path}:{lineno}: {exc}") from exc
            rows.append(vals)

    if len(rows) != EXPECTED_ROWS or any(len(r) != EXPECTED_COLS for r in rows):
        lens = sorted({len(r) for r in rows})
        raise ValueError(
            f"STRICT_IO_ABORT: expected {EXPECTED_ROWS}x{EXPECTED_COLS} IBEX grid in {path}, "
            f"got {len(rows)} rows with col counts {lens}."
        )

    arr = np.asarray(rows, dtype=float)
    if not np.isfinite(arr).all():
        raise ValueError(f"STRICT_IO_ABORT: non-finite values found in {path}.")
    return arr


def grid_to_pixel_rows(flux_grid: np.ndarray, exp_grid: np.ndarray, lat_north_first: bool = False) -> list[dict]:
    """Convert 30x60 flux + exposure grids into pixel records with J2000 ecliptic
    center coordinates (lon_deg, lat_deg) and 3D Cartesian unit vectors."""
    if flux_grid.shape != (EXPECTED_ROWS, EXPECTED_COLS) or exp_grid.shape != (EXPECTED_ROWS, EXPECTED_COLS):
        raise ValueError("Grid shapes must both be (30, 60).")

    # Bin centers: lat in [-87, +87] step 6 deg; lon in [3, 357] step 6 deg
    lats = np.arange(-87.0, 90.0, 6.0)
    if lat_north_first:
        lats = lats[::-1]
    lons = np.arange(3.0, 360.0, 6.0)

    records = []
    pid = 0
    for i, lat_deg in enumerate(lats):
        lat_rad = math.radians(float(lat_deg))
        cos_lat = math.cos(lat_rad)
        sin_lat = math.sin(lat_rad)
        pixel_area_sr = math.radians(6.0) * (
            math.sin(math.radians(float(lat_deg) + 3.0)) - math.sin(math.radians(float(lat_deg) - 3.0))
        )
        for j, lon_deg in enumerate(lons):
            lon_rad = math.radians(float(lon_deg))
            flux = float(flux_grid[i, j])
            exp_s = float(exp_grid[i, j])
            if exp_s < 0.0:
                raise ValueError(f"Negative exposure time ({exp_s}) at pixel ({i},{j}).")
            records.append({
                "pixel_id": pid,
                "row_lat_idx": i,
                "col_lon_idx": j,
                "lon_ecl_deg": round(float(lon_deg), 4),
                "lat_ecl_deg": round(float(lat_deg), 4),
                "ux": round(cos_lat * math.cos(lon_rad), 8),
                "uy": round(cos_lat * math.sin(lon_rad), 8),
                "uz": round(sin_lat, 8),
                "solid_angle_sr": round(pixel_area_sr, 8),
                "ena_flux": flux,
                "exposure_sec": exp_s,
            })
            pid += 1
    return records


def orientation_tensor_eigs(records: list[dict]) -> tuple[np.ndarray, np.ndarray]:
    """Compute flux*solid_angle-weighted orientation tensor T = sum(w u u^T) / sum(w).
    Returns sorted eigenvalues [tau1 >= tau2 >= tau3] and corresponding eigenvectors."""
    u = np.asarray([[r["ux"], r["uy"], r["uz"]] for r in records], dtype=float)
    w = np.asarray([max(0.0, r["ena_flux"]) * r["solid_angle_sr"] for r in records], dtype=float)
    w_sum = float(np.sum(w))
    if w_sum <= 0.0:
        raise ValueError("Total positive flux weight must be > 0.")
    T = (u.T * w) @ u / w_sum
    vals, vecs = np.linalg.eigh(T)
    order = np.argsort(vals)[::-1]
    return vals[order], vecs[:, order]


def run_selftest():
    """Verify 30x60 grid parsing, unit-vector norms, and girdle tensor recovery on a synthetic map."""
    tmp = tempfile.mkdtemp(prefix="ibex_parser_selftest_")
    try:
        # Plant a clean great-circle girdle around normal n = (0, 0, 1) (ecliptic equator)
        lats = np.arange(-87.0, 90.0, 6.0)
        flux_grid = np.zeros((EXPECTED_ROWS, EXPECTED_COLS), dtype=float)
        for i, lat in enumerate(lats):
            flux_grid[i, :] = math.exp(-0.5 * (lat / 8.0) ** 2)  # narrow equatorial ribbon
        exp_grid = np.full((EXPECTED_ROWS, EXPECTED_COLS), 1000.0, dtype=float)

        flux_p = os.path.join(tmp, "syn_flux.txt")
        exp_p = os.path.join(tmp, "syn_exp.txt")
        np.savetxt(flux_p, flux_grid, fmt="%.6f", header="Synthetic 30x60 IBEX-like grid")
        np.savetxt(exp_p, exp_grid, fmt="%.2f", header="Synthetic 30x60 exposure grid")

        fg = load_ibex_ascii_grid(flux_p)
        eg = load_ibex_ascii_grid(exp_p)
        recs = grid_to_pixel_rows(fg, eg)
        assert len(recs) == 1800

        # Check unit-vector norms and solid-angle sum == 4*pi
        norms = [math.sqrt(r["ux"]**2 + r["uy"]**2 + r["uz"]**2) for r in recs]
        assert max(abs(n - 1.0) for n in norms) < 1e-6
        tot_sr = sum(r["solid_angle_sr"] for r in recs)
        assert abs(tot_sr - 4.0 * math.pi) < 1e-4

        eigs, vecs = orientation_tensor_eigs(recs)
        # Equatorial girdle -> tau1 ~ tau2 ~ 0.49, tau3 ~ 0.02, normal ~ (0, 0, +-1)
        assert eigs[2] < 0.05 and abs(eigs[0] - eigs[1]) < 1e-4
        assert abs(abs(vecs[2, 2]) - 1.0) < 1e-4

        print("=" * 72)
        print("IBEX DR18 MAP PARSER SELFTEST (SYNTHETIC 30x60 GIRDLE) : ALL PASS")
        print(f"  Pixels parsed (30x60) : {len(recs)}")
        print(f"  Total solid angle     : {tot_sr:.6f} sr (4*pi = {4*math.pi:.6f})")
        print(f"  Tensor eigenvalues    : tau1={eigs[0]:.4f}, tau2={eigs[1]:.4f}, tau3={eigs[2]:.4f}")
        print(f"  Recovered normal |nz| : {abs(vecs[2, 2]):.6f} (expected 1.0)")
        print("=" * 72)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true", help="Run synthetic 30x60 girdle parser test.")
    ap.add_argument("--config", default=DECL_PATH)
    ap.add_argument("--flux-file", help="Path to IBEX DR18 30x60 ASCII flux grid")
    ap.add_argument("--exposure-file", help="Path to IBEX DR18 30x60 ASCII exposure grid")
    ap.add_argument("--band", default="Hi-4", help="IBEX-Hi energy band label (e.g., Hi-4)")
    ap.add_argument("--lat-north-first", action="store_true", help="Set if row 0 is +87 deg instead of -87 deg")
    args = ap.parse_args()

    if args.selftest:
        run_selftest()
        return

    decl = json.load(open(args.config, encoding="utf-8"))
    if decl.get("declaration_sealed") is not True:
        raise SystemExit(
            "PARSE BLOCKED (DECLARE-BEFORE-PULL): Set declaration_sealed: true in "
            "configs_reach02/ibex_acquisition_declaration.json before promoting real IBEX DR18 maps."
        )
    if not args.flux_file or not args.exposure_file:
        raise SystemExit("Pass --flux-file and --exposure-file (or --selftest).")

    fg = load_ibex_ascii_grid(args.flux_file)
    eg = load_ibex_ascii_grid(args.exposure_file)
    recs = grid_to_pixel_rows(fg, eg, lat_north_first=args.lat_north_first)

    os.makedirs(PROM_DIR, exist_ok=True)
    out_csv = os.path.join(PROM_DIR, f"ibex_dr18_{args.band.lower().replace('-', '')}_pixels.csv")
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(recs[0].keys()))
        w.writeheader()
        w.writerows(recs)

    prov = {
        "promoted_utc": datetime.now(timezone.utc).isoformat(),
        "band": args.band,
        "lat_north_first": bool(args.lat_north_first),
        "n_pixels": len(recs),
        "flux_file": os.path.abspath(args.flux_file),
        "flux_sha256": _sha256_file(args.flux_file),
        "exposure_file": os.path.abspath(args.exposure_file),
        "exposure_sha256": _sha256_file(args.exposure_file),
        "promoted_csv": os.path.basename(out_csv),
        "promoted_csv_sha256": _sha256_file(out_csv),
    }
    prov_path = os.path.join(PROM_DIR, f"PROVENANCE_{args.band.lower().replace('-', '')}.json")
    with open(prov_path, "w", encoding="utf-8") as f:
        json.dump(prov, f, indent=2)

    print(f"[PROMOTED] {len(recs)} pixels -> {out_csv}")
    print(f"  promoted_csv_sha256 : {prov['promoted_csv_sha256']}")


if __name__ == "__main__":
    main()
'''

pathlib.Path("scripts_reach02/parse_ibex_dr18_map.py").write_text(code, encoding="utf-8")
print("[CREATED] scripts_reach02/parse_ibex_dr18_map.py")
'@ | python -
```

Run the synthetic `--selftest`:

```powershell
python scripts_reach02\parse_ibex_dr18_map.py --selftest
```

---

## Step 3 — Locate `claims_126.csv` & Initialize `ledger_closeout_runner.py`

First check whether a CSV export of the 126-claim ledger already exists in your repo (skips `.lake` and `.git`):

```powershell
Get-ChildItem -Recurse -File -Filter "*claim*csv" -ErrorAction SilentlyContinue |
  Where-Object { $_.FullName -notmatch '\\\.lake\\|\\\.git\\' } |
  Select-Object FullName, Length
```

Once your `claims_126.csv` is in `ledger_closeout\claims_126.csv` with header columns `claim_id,claim_type,summary` (check the first 2 lines first):

```powershell
# Verify header has claim_id, claim_type, summary
Get-Content ledger_closeout\claims_126.csv -TotalCount 3

# Initialize the one-pass closeout state machine (auto-firewalls non-Lean-able types)
python ledger_closeout\ledger_closeout_runner.py --init ledger_closeout\claims_126.csv

# Inspect initial triage counts (PENDING vs auto-FIREWALLED)
python ledger_closeout\ledger_closeout_runner.py --summarize
```