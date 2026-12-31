#!/usr/bin/env python3
# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""
Pre-seal operating-characteristics benchmark on ISOLATED synthetic fixtures.
Touches ZERO science/control lakes.

Compares the frozen PySR budget (niterations=40, populations=15) against a
larger diagnostic budget (niterations=80, populations=25) on paired seeds across
five synthetic regimes:
  1. affine_1d_plus_2nuis   : y = -3.35 * x0 - 2.5 + eps  (C1/C2-like)
  2. affine_2d_plus_2nuis   : y = 1.5 * x0 - 0.5 * x1 + 2.5 + eps  (C3-like)
  3. grouped_6d_planted     : y = 0.12 * x3 + eps (correlated 6D + grouped noise, C4-like)
  4. constant_no_signal     : y = 0.0 + eps (pure noise + 2 nuisance cols -> false-acceptance check)
  5. weak_nonlinear_alt     : y = 0.5 * sqrt(x0) + eps + 2 nuisance cols

Pre-declared acceptance thresholds (frozen BEFORE running):
  - Clean recovery rate on affine signal regimes >= 0.75
  - False acceptance rate on constant_no_signal  <= 0.05

    python scripts_vectorpull/run_operating_characteristics.py
"""
import json
import os
import sys
import time
from datetime import datetime, timezone

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(REPO, "engine_vectorpull"))

from config_loader import Config  # noqa: E402
from symbolic_collapse_pysr import (  # noqa: E402
    analyze_sympy_expression,
    fit_freeze_and_score,
    verify_toolchain_pin,
)

DEFAULT_CFG = os.path.join(REPO, "configs_vectorpull", "symbolic_recovery_control.json")
PAIRED_SEEDS = [101, 202, 303, 404]

# Pre-declared thresholds (locked prior to execution)
MIN_AFFINE_CLEAN_RECOVERY_RATE = 0.75
MAX_NO_SIGNAL_FALSE_ACCEPT_RATE = 0.05


def _gen_fixture(regime: str, seed: int):
    rng = np.random.default_rng(seed)
    if regime == "affine_1d_plus_2nuis":
        n_fit, n_tr = 120, 60
        X = np.column_stack([rng.uniform(0.2, 1.8, n_fit + n_tr), rng.normal(0, 1, (n_fit + n_tr, 2))])
        y = -3.35 * X[:, 0] - 2.5 + rng.normal(0, 0.35, n_fit + n_tr)
        return (
            X[:n_fit], y[:n_fit], X[n_fit:], y[n_fit:],
            ["x0", "nuis_1", "nuis_2"], ["x0"], ["nuis_1", "nuis_2"],
            {"x0": -3.35}, 0.25, 0.50,
        )

    if regime == "affine_2d_plus_2nuis":
        n_fit, n_tr = 200, 100
        x0 = rng.uniform(-2.0, 1.0, n_fit + n_tr)
        x1 = 0.06 * x0 + rng.normal(0, 0.18, n_fit + n_tr)
        X = np.column_stack([x0, x1, rng.normal(0, 1, (n_fit + n_tr, 2))])
        y = 1.5 * x0 - 0.5 * x1 + 2.5 + rng.normal(0, 0.04, n_fit + n_tr)
        return (
            X[:n_fit], y[:n_fit], X[n_fit:], y[n_fit:],
            ["x0", "x1", "nuis_1", "nuis_2"], ["x0", "x1"], ["nuis_1", "nuis_2"],
            {"x0": 1.5, "x1": -0.5}, 0.15, 0.85,
        )

    if regime == "grouped_6d_planted":
        # 55 fit groups + 47 transfer groups, 12 rows/group, realistic feature covariance
        n_g_fit, n_g_tr, per_g = 55, 47, 12
        n_tot = (n_g_fit + n_g_tr) * per_g
        z = rng.normal(0, 1, (n_tot, 4))
        cov_l = np.array([[1.0, 0, 0, 0], [-0.4, 0.9, 0, 0], [0.5, -0.3, 0.8, 0], [-0.3, 0.2, -0.3, 0.85]])
        phys = z @ cov_l.T
        phys[:, 3] = np.clip(0.35 + 0.25 * phys[:, 3], 0.0, 1.0)  # gas_fraction-like in [0,1]
        nuis = rng.normal(0, 1, (n_tot, 2))
        X = np.column_stack([phys, nuis])
        # Group-level + point-level noise summing to 0.0457 dex
        grp_noise = np.repeat(rng.normal(0, 0.02, n_g_fit + n_g_tr), per_g)
        pt_noise = rng.normal(0, np.sqrt(0.0457**2 - 0.02**2), n_tot)
        y = 0.12 * X[:, 3] + grp_noise + pt_noise
        cut = n_g_fit * per_g
        return (
            X[:cut], y[:cut], X[cut:], y[cut:],
            ["x0", "x1", "x2", "x3", "nuis_1", "nuis_2"], ["x3"], ["nuis_1", "nuis_2"],
            {"x3": 0.12}, 0.03, 0.10,
        )

    if regime == "constant_no_signal":
        n_fit, n_tr = 120, 60
        X = np.column_stack([rng.uniform(0.2, 2.0, n_fit + n_tr), rng.normal(0, 1, (n_fit + n_tr, 2))])
        y = rng.normal(0, 0.10, n_fit + n_tr)
        return (
            X[:n_fit], y[:n_fit], X[n_fit:], y[n_fit:],
            ["x0", "nuis_1", "nuis_2"], ["x0"], ["nuis_1", "nuis_2"],
            None, None, 0.10,
        )

    if regime == "weak_nonlinear_alt":
        n_fit, n_tr = 150, 75
        x0 = rng.uniform(0.2, 4.0, n_fit + n_tr)
        X = np.column_stack([x0, rng.normal(0, 1, (n_fit + n_tr, 2))])
        y = 0.5 * np.sqrt(x0) + rng.normal(0, 0.05, n_fit + n_tr)
        return (
            X[:n_fit], y[:n_fit], X[n_fit:], y[n_fit:],
            ["x0", "nuis_1", "nuis_2"], ["x0"], ["nuis_1", "nuis_2"],
            None, None, 0.70,
        )

    raise ValueError(regime)


def main():
    t0 = time.time()
    cfg = Config.load(DEFAULT_CFG)
    tc = verify_toolchain_pin(cfg.require("pinned_toolchain"))
    frozen_knobs = dict(cfg.require("pysr_knobs"))
    frozen_label = f"frozen_budget_{frozen_knobs['niterations']}x{frozen_knobs['populations']}"
    budgets = {
        frozen_label: frozen_knobs,
    }
    regimes = [
        "affine_1d_plus_2nuis",
        "affine_2d_plus_2nuis",
        "grouped_6d_planted",
        "constant_no_signal",
        "weak_nonlinear_alt",
    ]

    summary = {}
    for b_name, knobs in budgets.items():
        summary[b_name] = {}
        for reg in regimes:
            trials = []
            for seed in PAIRED_SEEDS:
                Xf, yf, Xt, yt, feats, exp_act, nuis, ref_s, tol, r2_min = _gen_fixture(reg, seed)
                res = fit_freeze_and_score(Xf, yf, Xt, yt, feature_names=feats, knobs=knobs, seed=seed + 1000)
                ana = analyze_sympy_expression(
                    res["sympy_expr"], feats, exp_act, nuis,
                    reference_slopes=ref_s, slope_abs_tolerance=tol,
                )
                r2_t = res["r2_transfer"]
                valid_r2 = r2_t is not None and np.isfinite(r2_t)

                if reg == "constant_no_signal":
                    false_accept = bool(valid_r2 and r2_t >= r2_min and ana["classification"] != "constant_abstention")
                    outcome = "false_acceptance" if false_accept else "clean_abstention"
                elif reg == "weak_nonlinear_alt":
                    clean_nl = bool(valid_r2 and r2_t >= r2_min and not ana["nuisance_used"] and "x0" in ana["used_features"])
                    outcome = "clean_nonlinear_recovery" if clean_nl else ana["classification"]
                else:
                    if not ana["valid"] or not valid_r2:
                        outcome = "invalid_output"
                    elif ana["classification"] == "clean_affine_recovery" and r2_t >= r2_min:
                        outcome = "clean_recovery"
                    else:
                        outcome = ana["classification"]

                trials.append({
                    "seed": seed,
                    "sympy_expr": res["sympy_expr"],
                    "complexity": res["complexity"],
                    "r2_transfer": r2_t,
                    "nuisance_used": ana.get("nuisance_used", []),
                    "outcome": outcome,
                })

            counts = {}
            for tr in trials:
                counts[tr["outcome"]] = counts.get(tr["outcome"], 0) + 1
            summary[b_name][reg] = {"counts": counts, "trials": trials}
            print(f"[{b_name}] {reg:22s} -> {counts}")

    # Evaluate pre-declared gates on frozen budget
    fb = summary[frozen_label]
    n_s = len(PAIRED_SEEDS)
    affine_rates = {
        r: fb[r]["counts"].get("clean_recovery", 0) / n_s
        for r in ("affine_1d_plus_2nuis", "affine_2d_plus_2nuis", "grouped_6d_planted")
    }
    no_sig_fa = fb["constant_no_signal"]["counts"].get("false_acceptance", 0) / n_s
    weak_nl_rate = fb["weak_nonlinear_alt"]["counts"].get("clean_nonlinear_recovery", 0) / n_s
    gate_passed = (
        all(v >= MIN_AFFINE_CLEAN_RECOVERY_RATE for v in affine_rates.values())
        and (no_sig_fa <= MAX_NO_SIGNAL_FALSE_ACCEPT_RATE)
        and (weak_nl_rate == 1.0)
    )

    receipt = {
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "config_sha256": cfg.hash(),
        "toolchain": tc,
        "paired_seeds": PAIRED_SEEDS,
        "pre_declared_gates": {
            "min_affine_clean_recovery_rate": MIN_AFFINE_CLEAN_RECOVERY_RATE,
            "max_no_signal_false_accept_rate": MAX_NO_SIGNAL_FALSE_ACCEPT_RATE,
        },
        "frozen_budget_rates": {
            **affine_rates,
            "constant_no_signal_false_accept_rate": no_sig_fa,
            "weak_nonlinear_alt_recovery_rate": weak_nl_rate,
        },
        "operating_characteristics_gate_passed": gate_passed,
        "results": summary,
    }
    out_path = os.path.join(REPO, "runs", "symbolic_control_operating_characteristics.receipt.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)

    print("=" * 78)
    print("OPERATING CHARACTERISTICS SUMMARY (ISOLATED SYNTHETIC FIXTURES — L-F)")
    print("=" * 78)
    print(f"  Frozen budget rates : {receipt['frozen_budget_rates']}")
    print(f"  Gate PASSED         : {gate_passed}  (elapsed {receipt['elapsed_sec']}s)")
    print(f"  Receipt saved -> runs/symbolic_control_operating_characteristics.receipt.json")
    print("=" * 78)


if __name__ == "__main__":
    main()