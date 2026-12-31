#!/usr/bin/env python3
# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""
AM-VLM-02 Score-Once Control Harness (C1 Cepheid, C2 BTFR, C3 Kepler).

HARD WALL: Refuses to execute any scored run until `run_gate.doi_sealed` is True
and `doi_record` is non-empty in configs_vectorpull/am_vlm_02_symbolic_control.json.

    python scripts_vectorpull/run_am_vlm_02_controls.py --check-wall
    python scripts_vectorpull/run_am_vlm_02_controls.py --control C1_Cepheid_Leavitt
"""
import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(REPO, "engine_vectorpull"))

from config_loader import Config, ConfigError              # noqa: E402
from run_pipeline_vectorpull import verify_sealed          # noqa: E402
from symbolic_collapse_pysr import (                       # noqa: E402
    fit_freeze_and_score,
    fit_pysr,
    get_toolchain_pin,
)

DEFAULT_CFG = os.path.join(REPO, "configs_vectorpull", "am_vlm_02_symbolic_control.json")


def assert_am_vlm_02_sealed(cfg: Config):
    gate = cfg.require("run_gate")
    blocking = [k for k, v in gate.items() if not str(k).startswith("_") and v is not True]
    doi = cfg._d.get("doi_record")
    if not doi:
        blocking.append("doi_record")
    if blocking:
        raise ConfigError(
            "AM-VLM-02 SCORED RUN BLOCKED until sealed: " + ", ".join(blocking)
        )
    return True


def _load_control_split(ctrl_cfg: dict):
    sealed_dir = os.path.join(REPO, ctrl_cfg["probe_dir"], "lake", "sealed")
    ok, root, problems = verify_sealed(sealed_dir)
    if not ok:
        raise SystemExit(f"ABORT_UNSEALED ({ctrl_cfg['probe_dir']}): {problems}")

    csv_path = os.path.join(sealed_dir, ctrl_cfg["csv_file"])
    csv_sha = hashlib.sha256(open(csv_path, "rb").read()).hexdigest()
    df = pd.read_csv(csv_path)

    role_col = ctrl_cfg.get("role_col")
    if role_col:
        df_fit = df[df[role_col] == "fit"].reset_index(drop=True)
        df_tr = df[df[role_col] == "transfer"].reset_index(drop=True)
    else:
        rng = np.random.default_rng(int(ctrl_cfg.get("split_seed", 0)))
        idx = rng.permutation(len(df))
        cut = int(float(ctrl_cfg["fit_frac_if_no_role"]) * len(df))
        df_fit = df.iloc[idx[:cut]].reset_index(drop=True)
        df_tr = df.iloc[idx[cut:]].reset_index(drop=True)

    feats = list(ctrl_cfg["features_X"])
    tgt = str(ctrl_cfg["target_y"])
    return (
        df_fit[feats].to_numpy(float),
        df_fit[tgt].to_numpy(float),
        df_tr[feats].to_numpy(float),
        df_tr[tgt].to_numpy(float),
        root,
        csv_sha,
    )


def run_control(cfg: Config, ctrl_name: str):
    assert_am_vlm_02_sealed(cfg)
    tc = get_toolchain_pin()
    knobs = cfg.require("pysr_knobs")
    ctrl_cfg = cfg.require(f"controls.{ctrl_name}")
    n_reps = int(cfg.require("scramble_null.reps"))
    scr_seed = int(cfg.require("scramble_null.seed"))

    X_fit, y_fit, X_tr, y_tr, root, csv_sha = _load_control_split(ctrl_cfg)

    out_dir = os.path.join(REPO, "runs", "am_vlm_02")
    os.makedirs(out_dir, exist_ok=True)
    receipt_path = os.path.join(out_dir, f"{ctrl_name}.receipt.json")
    if os.path.exists(receipt_path):
        raise SystemExit(f"SCORE-ONCE VIOLATION: receipt already exists at {receipt_path}")

    res = fit_freeze_and_score(
        X_fit, y_fit, X_tr, y_tr,
        knobs=knobs,
        seed=scr_seed,
        ledger_dir=out_dir,
        run_id=ctrl_name,
        input_meta={
            "control": ctrl_name,
            "doi_record": cfg._d["doi_record"],
            "config_sha256": cfg.hash(),
            "lake_root_digest": root,
            "csv_sha256": csv_sha,
            "toolchain": tc,
        },
    )

    # Full-capacity scramble null (identical knobs, shuffled feature->target pairing)
    rng = np.random.default_rng(scr_seed)
    null_r2 = []
    v_tr = float(np.var(y_tr))
    for rep in range(n_reps):
        y_perm = rng.permutation(y_fit)
        m_null = fit_pysr(X_fit, y_perm, knobs=knobs, seed=scr_seed + rep + 1)
        p_null = np.asarray(m_null.predict(X_tr), dtype=float)
        r2_n = 0.0 if v_tr == 0.0 else float(1.0 - np.var(y_tr - p_null) / v_tr)
        null_r2.append(r2_n)

    null_arr = np.asarray(null_r2, dtype=float)
    p_val = float((np.sum(null_arr >= res["r2_transfer"]) + 1) / (n_reps + 1))

    receipt = {
        "protocol": "AM-VLM-02",
        "control": ctrl_name,
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "doi_record": cfg._d["doi_record"],
        "config_sha256": cfg.hash(),
        "toolchain": tc,
        "lake_root_digest": root,
        "csv_sha256": csv_sha,
        "n_fit": int(len(y_fit)),
        "n_transfer": int(len(y_tr)),
        "equation": res["equation"],
        "sympy_expr": res["sympy_expr"],
        "complexity": res["complexity"],
        "r2_fit": res["r2_fit"],
        "r2_transfer": res["r2_transfer"],
        "H_pre_sha256": res["H_pre_sha256"],
        "H_post_sha256": res["H_post_sha256"],
        "freeze_proof_ok": res["freeze_proof_ok"],
        "scramble_null": {
            "reps": n_reps,
            "seed": scr_seed,
            "null_r2_max": round(float(np.max(null_arr)), 6),
            "null_r2_p95": round(float(np.quantile(null_arr, 0.95)), 6),
            "p_value": round(p_val, 6),
        },
    }
    with open(receipt_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)
    print(f"[SCORED] {ctrl_name} -> {receipt_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=DEFAULT_CFG)
    ap.add_argument("--check-wall", action="store_true", help="Verify DOI wall blocks before seal.")
    ap.add_argument("--control", choices=["C1_Cepheid_Leavitt", "C2_SPARC_BTFR_TrainOnly", "C3_Kepler_Exoplanets"])
    args = ap.parse_args()

    cfg = Config.load(args.config)
    if args.check_wall:
        try:
            assert_am_vlm_02_sealed(cfg)
            raise SystemExit("ERROR: DOI wall did NOT block!")
        except ConfigError as exc:
            print("[DOI WALL PASS — EXPECTED BLOCK]", exc)
            return

    if not args.control:
        raise SystemExit("Pass --check-wall or --control <name>.")
    run_control(cfg, args.control)


if __name__ == "__main__":
    main()