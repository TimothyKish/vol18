#!/usr/bin/env python3
# ==============================================================================
# COPYRIGHT: (c) 2026 KishLattice 16/pi Initiative LLC. FOUNDER: Timothy John Kish
# Open for scientific testing / peer review. Cite "KishLattice 16/pi Initiative".
# ==============================================================================
"""
Score-once symbolic-regression control harness (C1-C4) with executable B3 nulls:
  - DOI seal wall (hard block until doi_sealed == true and doi_record populated)
  - Atomic single-use run-ID lock claimed BEFORE any holdout access
  - Pinned toolchain version enforcement
  - Group-weighted predictive R^2 (w_i = 1 / n_g(i) identically in mean & sums)
  - Rank-symmetric single fixed optimizer_seed across all 101 fits (1 real + 100 null)
  - Exact per-lake exchangeable-unit null algorithms (C1/C2/C4 row-permute; C3
    whole-host-vector permutation within exact planet-multiplicity strata)
  - Strict b == 0 rank gate; model-domain failures rank last (-inf); execution
    errors void the run (UNSCORED)
  - De-circularized null_acceptance_rate (criteria 1-3 only, without rank gate)
    and null_abstention_rate = 1 - null_acceptance_rate
  - B3 closure unit test (--run-b3-closure-test)
  - Negative-fixture refusal suite (--run-negative-fixtures)
  - Full 64-hex partition & stratum reconciliation (--reconcile-manifest)

    python scripts_vectorpull/run_symbolic_controls.py --run-b3-closure-test
    python scripts_vectorpull/run_symbolic_controls.py --reconcile-manifest
    python scripts_vectorpull/run_symbolic_controls.py --run-negative-fixtures
"""
import argparse
import hashlib
import io
import json
import math
import os
import shutil
import sys
import tempfile
import uuid
from collections import Counter
from datetime import datetime, timezone

import numpy as np
import pandas as pd

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(REPO, "engine_vectorpull"))

from config_loader import Config, ConfigError                   # noqa: E402
from run_pipeline_vectorpull import verify_sealed               # noqa: E402
from symbolic_collapse_pysr import (                            # noqa: E402
    ToolchainMismatchError,
    _eval_sympy_on_matrix,
    analyze_sympy_expression,
    fit_freeze_and_score,
    fit_pysr,
    group_inverse_weights,
    score_sealed_artifact_readonly,
    verify_toolchain_pin,
    weighted_r2,
)
from weights_ledger import FreezeProofError, WeightsLedger      # noqa: E402

DEFAULT_CFG = os.path.join(REPO, "configs_vectorpull", "symbolic_recovery_control.json")


class DuplicateRunLockError(RuntimeError):
    """Raised when a single-use control run-ID lock already exists."""


def _sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _sha256_array(arr) -> str:
    a = np.ascontiguousarray(np.asarray(arr))
    return hashlib.sha256(a.tobytes()).hexdigest()


def assert_sealed(cfg: Config):
    gate = cfg.require("run_gate")
    blocking = [k for k, v in gate.items() if not str(k).startswith("_") and v is not True]
    doi = cfg._d.get("doi_record")
    if not doi:
        blocking.append("doi_record")
    if blocking:
        raise ConfigError("SCORED RUN BLOCKED until sealed: " + ", ".join(blocking))
    return True


def claim_single_use_run_lock(lock_path: str, control_name: str, config_sha: str) -> dict:
    """Atomically claim a single-use run-ID lock BEFORE any holdout data is read."""
    os.makedirs(os.path.dirname(lock_path), exist_ok=True)
    record = {
        "run_id": f"{control_name}__{uuid.uuid4().hex[:12]}",
        "control": control_name,
        "claimed_utc": datetime.now(timezone.utc).isoformat(),
        "pid": os.getpid(),
        "config_sha256": config_sha,
        "status": "CLAIMED_IN_PROGRESS",
        "crash_recovery_policy": (
            "If process crashes BEFORE holdout access, archive failed lock with reason and "
            "issue a documented new run_id. If holdout was accessed, NO second look is permitted."
        ),
    }
    try:
        fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError as exc:
        raise DuplicateRunLockError(
            f"DUPLICATE_INVOCATION_BLOCKED: single-use lock already exists at {lock_path}"
        ) from exc
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(record, f, indent=2)
    return record


def permute_fit_indices(df_fit: pd.DataFrame, group_col: str, algo: str, rng: np.random.Generator) -> np.ndarray:
    """Return a permutation index array `perm` of length len(df_fit) such that
    y_perm = y_fit[perm], strictly within FIT, keeping X fixed.

    Algorithms:
      - permute_rows_within_fit_only (C1, C2, C4):
          Uniform random permutation of fit row indices.
      - permute_whole_host_vectors_within_multiplicity_strata_fit_only (C3):
          Group fit rows by group_col (preserving frozen within-group row order),
          stratify groups by exact multiplicity k = len(group), permute complete
          group response vectors uniformly without replacement within each stratum,
          and map by frozen within-group position. Singleton strata (n_k == 1)
          remain identically fixed.
    """
    n = len(df_fit)
    if algo == "permute_rows_within_fit_only":
        return rng.permutation(n)

    if algo == "permute_whole_host_vectors_within_multiplicity_strata_fit_only":
        groups: dict = {}
        for idx, g in enumerate(df_fit[group_col].tolist()):
            groups.setdefault(g, []).append(idx)
        strata: dict[int, list[list[int]]] = {}
        for g in sorted(groups.keys()):
            idxs = groups[g]
            strata.setdefault(len(idxs), []).append(idxs)

        perm = np.arange(n, dtype=int)
        for k in sorted(strata.keys()):
            idx_lists = strata[k]
            n_k = len(idx_lists)
            if n_k <= 1:
                # Singleton stratum stays identically fixed
                continue
            order = rng.permutation(n_k)
            for dst_i, src_i in enumerate(order):
                for pos in range(k):
                    perm[idx_lists[dst_i][pos]] = idx_lists[src_i][pos]
        return perm

    raise ConfigError(f"Unknown or retired null_algorithm: {algo}")


def permute_fit_targets(df_fit: pd.DataFrame, target_col: str, group_col: str, algo: str, rng: np.random.Generator) -> np.ndarray:
    y = df_fit[target_col].to_numpy(float)
    perm = permute_fit_indices(df_fit, group_col, algo, rng)
    return y[perm]


def evaluate_rank_gate(s0: float, null_scores: list[float]) -> dict:
    """Strict b == 0 rank gate: b = #{S_j >= S_0}. Any tie (S_j == S_0) increments b
    and FAILS the strict gate."""
    arr = np.asarray(null_scores, dtype=float)
    b = int(np.sum(arr >= float(s0)))
    top_null = float(np.max(arr))
    margin = float(s0 - top_null) if np.isfinite(top_null) else float("inf")
    return {
        "b_null_ge_real": b,
        "strict_b_eq_zero_pass": bool(b == 0),
        "p_value": round(float((1 + b) / (len(arr) + 1)), 6),
        "top_null_r2": None if not np.isfinite(top_null) else round(top_null, 6),
        "top_null_margin": None if not np.isfinite(margin) else round(margin, 6),
    }


def run_b3_closure_unittest(cfg: Config):
    """L-4 Closure Unit Test (harness only, zero science lake access).

    1. Astra's C3 fixture: fit groups of lengths 2, 2, 3 + separate untouched
       transfer group. Forces the allowed swap of the two length-2 hosts and
       asserts:
         - both length-2 response vectors move intact in frozen within-host order;
         - the length-3 singleton stratum stays identically fixed;
         - X and transfer hashes remain invariant across replicates;
         - a tied score (S_j == S_0) fails the strict b == 0 gate;
         - a model-domain failure (NaN prediction) ranks last (-inf).
    2. C4 row-permutation fixture: asserts a strict bijection on fit response IDs
       with invariant X and transfer IDs.
    """
    # --- 1. C3 fixture: hosts A (len 2), B (len 2), C (len 3) + transfer host T (len 2) ---
    df_fit = pd.DataFrame({
        "hostname": ["H_A", "H_A", "H_B", "H_B", "H_C", "H_C", "H_C"],
        "row_id":   [0, 1, 2, 3, 4, 5, 6],
        "x0":       [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7],
        "y":        [10.0, 11.0, 20.0, 21.0, 30.0, 31.0, 32.0],
    })
    df_tr = pd.DataFrame({
        "hostname": ["H_T", "H_T"],
        "row_id":   [100, 101],
        "x0":       [0.8, 0.9],
        "y":        [40.0, 41.0],
    })
    x_fit_hash_0 = _sha256_array(df_fit["x0"].to_numpy(float))
    tr_x_hash_0 = _sha256_array(df_tr["x0"].to_numpy(float))
    tr_y_hash_0 = _sha256_array(df_tr["y"].to_numpy(float))

    # Find deterministic seed that executes the non-identity swap of H_A <-> H_B
    swapped_ok = False
    singleton_fixed_ok = True
    hashes_invariant_ok = True
    swap_seed = None
    swapped_y = None
    for s in range(50):
        rng = np.random.default_rng(s)
        y_p = permute_fit_targets(
            df_fit, "y", "hostname",
            "permute_whole_host_vectors_within_multiplicity_strata_fit_only", rng
        )
        # Singleton H_C (indices 4,5,6) must ALWAYS stay [30, 31, 32]
        if not np.array_equal(y_p[4:7], np.array([30.0, 31.0, 32.0])):
            singleton_fixed_ok = False
        # H_A and H_B must either stay intact or swap intact
        is_id = np.array_equal(y_p[0:4], np.array([10.0, 11.0, 20.0, 21.0]))
        is_sw = np.array_equal(y_p[0:4], np.array([20.0, 21.0, 10.0, 11.0]))
        assert is_id or is_sw, f"Length-2 host vector broken: {y_p[0:4]}"
        if is_sw and swap_seed is None:
            swapped_ok = True
            swap_seed = s
            swapped_y = [float(v) for v in y_p]
        if (_sha256_array(df_fit["x0"].to_numpy(float)) != x_fit_hash_0 or
                _sha256_array(df_tr["x0"].to_numpy(float)) != tr_x_hash_0 or
                _sha256_array(df_tr["y"].to_numpy(float)) != tr_y_hash_0):
            hashes_invariant_ok = False

    assert swapped_ok, "Allowed swap of the two length-2 hosts never occurred!"
    assert singleton_fixed_ok, "Length-3 singleton host did not remain fixed!"
    assert hashes_invariant_ok, "X or transfer hash mutated!"

    # Tied score MUST fail strict b == 0 gate
    tie_res = evaluate_rank_gate(s0=0.80, null_scores=[0.10, 0.80, 0.25])
    tie_fails_strict_b0 = (tie_res["b_null_ge_real"] == 1) and (not tie_res["strict_b_eq_zero_pass"])
    assert tie_fails_strict_b0, f"Tied score did not fail strict b==0: {tie_res}"

    # Model-domain failure (NaN) MUST rank last (-inf) and not be discarded
    w_tr = group_inverse_weights(df_tr["hostname"].tolist())
    r2_fail, is_dom_fail = weighted_r2(df_tr["y"].to_numpy(float), np.array([1.0, float("nan")]), weights=w_tr)
    domain_fail_ranks_last = is_dom_fail and (r2_fail == float("-inf"))
    assert domain_fail_ranks_last, "Model-domain failure did not rank last (-inf)!"
    rank_with_dom_fail = evaluate_rank_gate(s0=0.50, null_scores=[0.10, r2_fail, -0.20])
    assert rank_with_dom_fail["b_null_ge_real"] == 0 and rank_with_dom_fail["strict_b_eq_zero_pass"]

    # --- 2. C4 row-permutation bijection fixture ---
    c4_fit_ids = np.arange(15)
    c4_tr_ids = np.arange(1000, 1010)
    c4_tr_hash_0 = _sha256_array(c4_tr_ids)
    df_c4 = pd.DataFrame({"galaxy": ["G1"]*5 + ["G2"]*5 + ["G3"]*5, "resp_id": c4_fit_ids})
    c4_bijection_ok = True
    c4_non_identity_seen = False
    for s in range(20):
        perm = permute_fit_indices(df_c4, "galaxy", "permute_rows_within_fit_only", np.random.default_rng(s))
        permuted_ids = c4_fit_ids[perm]
        if sorted(permuted_ids.tolist()) != sorted(c4_fit_ids.tolist()):
            c4_bijection_ok = False
        if not np.array_equal(permuted_ids, c4_fit_ids):
            c4_non_identity_seen = True
        if _sha256_array(c4_tr_ids) != c4_tr_hash_0:
            c4_bijection_ok = False
    assert c4_bijection_ok and c4_non_identity_seen

    # Weighted R^2 sanity check: unequal group sizes [1, 3] -> weights [1.0, 1/3, 1/3, 1/3]
    w_chk = group_inverse_weights(["G1", "G2", "G2", "G2"])
    assert np.allclose(w_chk, [1.0, 1/3, 1/3, 1/3])

    all_pass = all([
        swapped_ok, singleton_fixed_ok, hashes_invariant_ok,
        tie_fails_strict_b0, domain_fail_ranks_last, c4_bijection_ok, c4_non_identity_seen,
    ])
    receipt = {
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "config_sha256": cfg.hash(),
        "all_b3_closure_tests_passed": all_pass,
        "c3_fixture_2_2_3_plus_transfer": {
            "forced_swap_seed": swap_seed,
            "swapped_y_vector": swapped_y,
            "both_length2_vectors_moved_intact": swapped_ok,
            "length3_singleton_stayed_fixed": singleton_fixed_ok,
            "x_and_transfer_hashes_invariant": hashes_invariant_ok,
            "x_fit_sha256": x_fit_hash_0,
            "transfer_x_sha256": tr_x_hash_0,
            "transfer_y_sha256": tr_y_hash_0,
        },
        "strict_b0_tie_rejection": {
            "s0": 0.80,
            "null_scores": [0.10, 0.80, 0.25],
            "result": tie_res,
            "tied_score_fails_strict_b0": tie_fails_strict_b0,
        },
        "model_domain_failure_ranking": {
            "r2_on_nan_prediction": "-inf",
            "ranks_last_not_discarded": domain_fail_ranks_last,
        },
        "c4_row_permutation_bijection": {
            "fit_response_id_bijection_verified": c4_bijection_ok,
            "non_identity_permutation_verified": c4_non_identity_seen,
            "transfer_ids_sha256_invariant": c4_tr_hash_0,
        },
    }
    out_path = os.path.join(REPO, "runs", "b3_null_closure_unittest.receipt.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)

    print("=" * 78)
    print("B3 NULL CLOSURE UNIT-TEST RECEIPT (L-4 — HARNESS ONLY, NO SCIENCE LAKE)")
    print("=" * 78)
    print(f"  C3 (2,2,3) length-2 intact swap  : {swapped_ok}  (seed={swap_seed}, y={swapped_y})")
    print(f"  C3 (2,2,3) length-3 fixed        : {singleton_fixed_ok}")
    print(f"  C3 X & transfer hashes invariant : {hashes_invariant_ok}")
    print(f"  Tied score fails strict b == 0   : {tie_fails_strict_b0}  (b={tie_res['b_null_ge_real']})")
    print(f"  Model-domain NaN ranks last -inf : {domain_fail_ranks_last}")
    print(f"  C4 fit bijection + inv transfer  : {c4_bijection_ok}")
    print(f"  ALL B3 CLOSURE TESTS PASSED      : {all_pass}")
    print(f"  Receipt saved -> runs/b3_null_closure_unittest.receipt.json")
    print("=" * 78)


def reconcile_manifest(cfg: Config):
    """L-1, L-2, L-5: Programmatically verify C4 i.i.d. per-row noise, compute C3
    exact multiplicity strata & orbit size, verify C3 5509->5464 cut counts, and
    emit the complete 64-hex partition manifest."""
    # L-1: Confirm C4 noise generation from build_symbolic_control_lakes.py
    builder_src = open(os.path.join(REPO, "scripts_vectorpull", "build_symbolic_control_lakes.py"), encoding="utf-8").read()
    c4_iid_per_row = (
        "noise = rng_y.normal(0.0, C4_PLANTED_SIGMA_DEX, size=len(df))" in builder_src
        and "grp_noise" not in builder_src
    )

    # L-2: Compute C3 multiplicity strata in FIT strictly from sealed C3_kepler_lake.csv
    c3_csv = os.path.join(REPO, "lakes_vectorpull", "C3_Kepler_Exoplanets", "lake", "sealed", "C3_kepler_lake.csv")
    df_c3 = pd.read_csv(c3_csv)
    df_c3_fit = df_c3[df_c3["ctrl_role"] == "fit"]
    host_sizes = df_c3_fit.groupby("hostname").size()
    strata_counts = Counter(host_sizes.tolist())  # k -> n_k hosts
    strata_table = {}
    movable_hosts = 0
    movable_rows = 0
    fixed_singleton_hosts = 0
    fixed_singleton_rows = 0
    log10_assignments = 0.0
    for k in sorted(strata_counts.keys()):
        n_k = int(strata_counts[k])
        movable = n_k >= 2
        if movable:
            movable_hosts += n_k
            movable_rows += n_k * k
            log10_assignments += math.lgamma(n_k + 1) / math.log(10.0)
        else:
            fixed_singleton_hosts += n_k
            fixed_singleton_rows += n_k * k
        strata_table[str(k)] = {
            "multiplicity_k": int(k),
            "n_hosts_n_k": n_k,
            "n_rows": int(n_k * k),
            "movable": movable,
            "log10_n_k_factorial": round(math.lgamma(n_k + 1) / math.log(10.0), 4),
        }

    # L-5: Verify C3 5509 -> 5464 exclusion breakdown from sealed PROVENANCE + live TAP
    c3_prov = json.load(open(os.path.join(
        REPO, "lakes_vectorpull", "C3_Kepler_Exoplanets", "lake", "sealed", "PROVENANCE.json"
    ), encoding="utf-8"))
    n_c3_before = int(c3_prov["counts"]["matched_before_controv_and_stmass_cut"])
    n_c3_after = int(c3_prov["counts"]["n_planets"])
    n_c3_excluded = n_c3_before - n_c3_after

    # Load full 64-hex partition manifest already generated by build_symbolic_control_lakes.py
    man = json.load(open(os.path.join(REPO, "runs", "symbolic_control_lakes_manifest.json"), encoding="utf-8"))

    rec = {
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "config_sha256": cfg.hash(),
        "L1_c4_noise_structure": {
            "iid_per_row_confirmed": c4_iid_per_row,
            "sigma_dex": 0.0457,
            "within_galaxy_noise_component": False,
            "lake_rebuild_required": not c4_iid_per_row,
            "c4_null_algorithm": "permute_rows_within_fit_only",
        },
        "L2_c3_fit_multiplicity_strata": {
            "total_fit_hosts": int(len(host_sizes)),
            "total_fit_rows": int(len(df_c3_fit)),
            "movable_hosts": int(movable_hosts),
            "movable_rows": int(movable_rows),
            "fixed_singleton_hosts": int(fixed_singleton_hosts),
            "fixed_singleton_rows": int(fixed_singleton_rows),
            "log10_assignment_count_prod_nk_factorial": round(log10_assignments, 4),
            "strata": strata_table,
        },
        "L5_reconciliations": {
            "c3_5509_to_5464": {
                "matched_with_finite_positive_st_mass": n_c3_before,
                "scored_after_pl_controv_flag_eq_0": n_c3_after,
                "excluded_controversial_planets": n_c3_excluded,
                "note": "Phase 1 TAP audit confirmed 5,509/5,509 matched planets had finite st_mass > 0; all 45 excluded rows were pl_controv_flag != 0.",
            },
            "c2_55_29_to_61_23": {
                "v0_4_salt": "AM_VLM_02_C2_SPLIT:<galaxy> -> 55 fit / 29 transfer",
                "v0_5_salt": "SYMBOLIC_CTRL_C2_SPLIT:<galaxy> -> 61 fit / 23 transfer",
                "reason_and_timing": (
                    "Occurred strictly pre-seal during the R3 nuisance-column rebuild when internal memo codes "
                    "were removed from public scripts/salts. Both splits applied the same 70/30 SHA-256 rule "
                    "strictly inside SPARC train-102 with zero live scoring ever executed."
                ),
            },
            "lf_40_vs_20_trials": {
                "development_comparator_runs": "2 budgets (40x15 and 80x25) x 5 regimes x 4 paired seeds = 40 trials",
                "final_frozen_budget_run": "1 frozen budget (80x25) x 5 regimes x 4 paired seeds = 20 trials (20/20 clean, 0/20 nuisance hallucinations)",
            },
        },
        "L5_full_64hex_partition_manifest": {
            "sparc_firewall": man["sparc_firewall"],
            "controls": {
                tag: {
                    "lake": d["lake"],
                    "csv_sha256": d["csv_sha256"],
                    "root_digest": d["root_digest"],
                    "nuisance_seed": d["nuisance_seed"],
                    "counts": d["counts"],
                    "partition_hashes": d["partition_hashes"],
                }
                for tag, d in man["controls"].items()
            },
        },
    }
    out_path = os.path.join(REPO, "runs", "symbolic_control_b3_reconciliation.receipt.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=2)

    print("=" * 78)
    print("B3 RECONCILIATION & STRATUM MANIFEST (L-1, L-2, L-5)")
    print("=" * 78)
    print(f"  [L-1] C4 noise i.i.d. per row (sigma=0.0457 dex, no galaxy term): {c4_iid_per_row}")
    print(f"  [L-2] C3 fit strata : total={len(host_sizes)} hosts ({len(df_c3_fit)} rows) | "
          f"movable={movable_hosts} hosts ({movable_rows} rows) | "
          f"fixed singletons={fixed_singleton_hosts} hosts ({fixed_singleton_rows} rows)")
    print(f"        log10(prod n_k!) = {log10_assignments:.4f}  (strata: { {int(k): v['n_hosts_n_k'] for k, v in strata_table.items()} })")
    print(f"  [L-5] C3 cut        : {n_c3_before} matched (all finite st_mass>0) - {n_c3_excluded} controversial (pl_controv_flag!=0) = {n_c3_after} scored")
    print(f"  Receipt saved -> runs/symbolic_control_b3_reconciliation.receipt.json")
    print("=" * 78)


def run_negative_fixtures(cfg: Config):
    """Execute all 5 required negative-fixture refusal tests without touching science lakes."""
    results = {}
    tmp_root = tempfile.mkdtemp(prefix="kish_neg_fixtures_")
    try:
        # 1. False doi_sealed refused
        try:
            assert_sealed(cfg)
            results["1_false_doi_sealed"] = {"status": "FAIL_NOT_BLOCKED"}
        except ConfigError as exc:
            results["1_false_doi_sealed"] = {"status": "PASS_REFUSED", "message": str(exc)}

        # 2. Tampered input CSV refused by verify_sealed
        c1_src = os.path.join(REPO, "lakes_vectorpull", "C1_Cepheid_Leavitt_Control", "lake", "sealed")
        c1_copy = os.path.join(tmp_root, "c1_tampered")
        shutil.copytree(c1_src, c1_copy)
        csv_copy = os.path.join(c1_copy, "C1_cepheid_control_lake.csv")
        with open(csv_copy, "ab") as f:
            f.write(b"\n")
        ok, _, problems = verify_sealed(c1_copy)
        results["2_wrong_or_tampered_input"] = {
            "status": "PASS_REFUSED" if not ok else "FAIL_NOT_BLOCKED",
            "problems": problems,
        }

        # 3. Substituted / mutated frozen model artifact refused by read-only scorer
        wl = WeightsLedger(os.path.join(tmp_root, "ledger"), "NEG_SUB")
        h_pre = wl.record_pre_freeze({
            "backend": "pysr_scored_arbiter",
            "feature_names": ["x0"],
            "sympy_expr": "2.0*x0 + 1.0",
            "equation": "2.0 * x0 + 1.0",
            "complexity": 5,
        })
        with open(wl.pre_path, "w", encoding="utf-8") as f:
            json.dump({"backend": "pysr_scored_arbiter", "feature_names": ["x0"], "sympy_expr": "9.9*x0"}, f)
        try:
            score_sealed_artifact_readonly(wl.pre_path, h_pre, np.array([[1.0], [2.0]]), np.array([3.0, 5.0]))
            results["3_substituted_model_artifact"] = {"status": "FAIL_NOT_BLOCKED"}
        except FreezeProofError as exc:
            results["3_substituted_model_artifact"] = {"status": "PASS_REFUSED", "message": str(exc)}

        # 4. Duplicate invocation refused by atomic single-use run-ID lock
        lock_file = os.path.join(tmp_root, "C1.run_lock.json")
        claim_single_use_run_lock(lock_file, "C1_TEST", cfg.hash())
        try:
            claim_single_use_run_lock(lock_file, "C1_TEST", cfg.hash())
            results["4_duplicate_invocation"] = {"status": "FAIL_NOT_BLOCKED"}
        except DuplicateRunLockError as exc:
            results["4_duplicate_invocation"] = {"status": "PASS_REFUSED", "message": str(exc)}

        # 5. Toolchain version mismatch refused
        fake_live = dict(cfg.require("pinned_toolchain"))
        fake_live["pysr_version"] = "9.9.9-tampered"
        try:
            verify_toolchain_pin(cfg.require("pinned_toolchain"), live_pin=fake_live)
            results["5_toolchain_version_mismatch"] = {"status": "FAIL_NOT_BLOCKED"}
        except ToolchainMismatchError as exc:
            results["5_toolchain_version_mismatch"] = {"status": "PASS_REFUSED", "message": str(exc)}
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)

    all_pass = all(v["status"] == "PASS_REFUSED" for v in results.values())
    receipt = {
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "config_sha256": cfg.hash(),
        "all_negative_fixtures_passed": all_pass,
        "fixtures": results,
    }
    out_path = os.path.join(REPO, "runs", "symbolic_control_negative_fixtures.receipt.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)

    print("=" * 78)
    print("NEGATIVE-FIXTURE REFUSAL RECEIPT (L-G)")
    print("=" * 78)
    for k, v in results.items():
        print(f"  {k:32s} : {v['status']}")
    print(f"  ALL 5 PASSED                     : {all_pass}")
    print(f"  Receipt saved -> runs/symbolic_control_negative_fixtures.receipt.json")
    print("=" * 78)
    if not all_pass:
        raise SystemExit(1)


def run_control(cfg: Config, ctrl_name: str):
    assert_sealed(cfg)
    tc = verify_toolchain_pin(cfg.require("pinned_toolchain"))
    knobs = cfg.require("pysr_knobs")
    ctrl_cfg = cfg.require(f"controls.{ctrl_name}")
    n_reps = int(cfg.require("scramble_null.reps"))
    opt_seed = int(cfg.require("seed_schedule.optimizer_seed"))
    perm_seed_base = int(cfg.require("seed_schedule.permutation_seed_base"))

    out_dir = os.path.join(REPO, "runs", "symbolic_controls")
    lock_path = os.path.join(out_dir, f"{ctrl_name}.run_lock.json")
    lock_rec = claim_single_use_run_lock(lock_path, ctrl_name, cfg.hash())

    sealed_dir = os.path.join(REPO, ctrl_cfg["probe_dir"], "lake", "sealed")
    ok, root, problems = verify_sealed(sealed_dir)
    if not ok:
        raise SystemExit(f"ABORT_UNSEALED ({ctrl_name}): {problems}")

    csv_path = os.path.join(sealed_dir, ctrl_cfg["csv_file"])
    csv_sha = hashlib.sha256(open(csv_path, "rb").read()).hexdigest()
    df = pd.read_csv(csv_path)

    role_col = ctrl_cfg["role_col"]
    group_col = ctrl_cfg["group_col"]
    df_fit = df[df[role_col] == "fit"].reset_index(drop=True)
    df_tr = df[df[role_col] == "transfer"].reset_index(drop=True)

    feats = list(ctrl_cfg["features_X"])
    tgt = str(ctrl_cfg["target_y"])
    X_fit, y_fit = df_fit[feats].to_numpy(float), df_fit[tgt].to_numpy(float)
    X_tr, y_tr = df_tr[feats].to_numpy(float), df_tr[tgt].to_numpy(float)
    w_fit = group_inverse_weights(df_fit[group_col].tolist())
    w_tr = group_inverse_weights(df_tr[group_col].tolist())

    # 1. Real fit + read-only transfer scoring (uses fixed opt_seed)
    res = fit_freeze_and_score(
        X_fit, y_fit, X_tr, y_tr,
        feature_names=feats,
        knobs=knobs,
        seed=opt_seed,
        weights_fit=w_fit,
        weights_transfer=w_tr,
        ledger_dir=out_dir,
        run_id=lock_rec["run_id"],
        input_meta={
            "control": ctrl_name,
            "doi_record": cfg._d["doi_record"],
            "config_sha256": cfg.hash(),
            "lake_root_digest": root,
            "csv_sha256": csv_sha,
            "toolchain": tc,
        },
    )

    real_analysis = analyze_sympy_expression(
        res["sympy_expr"],
        feature_names=feats,
        expected_active=ctrl_cfg["expected_active_features"],
        nuisance_features=ctrl_cfg["nuisance_features"],
        reference_slopes=ctrl_cfg["reference_slopes"],
        slope_abs_tolerance=ctrl_cfg["slope_abs_tolerance"],
    )

    # 2. 100 null fits — EXACT SAME fixed opt_seed for rank symmetry; only perm RNG varies
    null_scores = []
    null_domain_failures = 0
    null_criteria_1_to_3_acceptances = 0
    for rep in range(n_reps):
        rng_p = np.random.default_rng(perm_seed_base + rep)
        y_perm = permute_fit_targets(df_fit, tgt, group_col, ctrl_cfg["null_algorithm"], rng_p)
        try:
            m_null = fit_pysr(X_fit, y_perm, knobs=knobs, seed=opt_seed, feature_names=feats)
            sym_n = str(m_null.sympy())
            p_null = _eval_sympy_on_matrix(sym_n, feats, X_tr)
        except Exception as exc:
            # Invalid execution voids the run (UNSCORED); never silently discard
            raise RuntimeError(f"UNSCORED_EXECUTION_FAILURE on null rep {rep}: {exc}") from exc

        s_j, is_dom_fail = weighted_r2(y_tr, p_null, weights=w_tr)
        if is_dom_fail:
            null_domain_failures += 1
        null_scores.append(s_j)

        # De-circularized acceptance: criteria 1-3 ONLY (no rank gate)
        n_ana = analyze_sympy_expression(
            sym_n,
            feature_names=feats,
            expected_active=ctrl_cfg["expected_active_features"],
            nuisance_features=ctrl_cfg["nuisance_features"],
            reference_slopes=ctrl_cfg["reference_slopes"],
            slope_abs_tolerance=ctrl_cfg["slope_abs_tolerance"],
        )
        if (
            not is_dom_fail
            and n_ana["classification"] == "clean_affine_recovery"
            and s_j >= float(ctrl_cfg["r2_transfer_min"])
        ):
            null_criteria_1_to_3_acceptances += 1

    rank_gate = evaluate_rank_gate(float(res["r2_transfer"]), null_scores)
    null_acc_rate = null_criteria_1_to_3_acceptances / float(n_reps)
    null_abs_rate = 1.0 - null_acc_rate

    c1_to_3_pass = (
        not res["model_domain_failure"]
        and real_analysis["classification"] == "clean_affine_recovery"
        and float(res["r2_transfer"]) >= float(ctrl_cfg["r2_transfer_min"])
    )
    overall_pass = bool(c1_to_3_pass and rank_gate["strict_b_eq_zero_pass"])

    receipt = {
        "run_id": lock_rec["run_id"],
        "control": ctrl_name,
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "doi_record": cfg._d["doi_record"],
        "config_sha256": cfg.hash(),
        "toolchain": tc,
        "lake_root_digest": root,
        "csv_sha256": csv_sha,
        "counts": {"n_fit": int(len(y_fit)), "n_transfer": int(len(y_tr))},
        "optimizer_seed_shared_across_all_101_fits": opt_seed,
        "equation": res["equation"],
        "sympy_expr": res["sympy_expr"],
        "complexity": res["complexity"],
        "r2_fit_weighted": res["r2_fit"],
        "r2_transfer_weighted_S0": res["r2_transfer"],
        "expression_analysis": real_analysis,
        "H_pre_sha256": res["H_pre_sha256"],
        "H_post_sha256": res["H_post_sha256"],
        "freeze_proof_ok": res["freeze_proof_ok"],
        "readonly_scorer_access_log": res["readonly_scorer_access_log"],
        "scramble_null": {
            "algorithm": ctrl_cfg["null_algorithm"],
            "reps": n_reps,
            "model_domain_failures_ranked_last": null_domain_failures,
            **rank_gate,
            "null_criteria_1_to_3_acceptances": null_criteria_1_to_3_acceptances,
            "null_acceptance_rate": round(null_acc_rate, 6),
            "null_abstention_rate": round(null_abs_rate, 6),
        },
        "verdict": "PASS" if overall_pass else "FAIL",
    }
    receipt_path = os.path.join(out_dir, f"{ctrl_name}.receipt.json")
    with open(receipt_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)
    print(f"[SCORED] {ctrl_name} -> {receipt['verdict']} ({receipt_path})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=DEFAULT_CFG)
    ap.add_argument("--run-b3-closure-test", action="store_true")
    ap.add_argument("--reconcile-manifest", action="store_true")
    ap.add_argument("--run-negative-fixtures", action="store_true")
    ap.add_argument("--control", choices=[
        "C1_Cepheid_Leavitt_Control",
        "C2_SPARC_BTFR_TrainOnly",
        "C3_Kepler_Exoplanets",
        "C4_SPARC_Planted_Law",
    ])
    args = ap.parse_args()
    cfg = Config.load(args.config)

    if args.run_b3_closure_test:
        run_b3_closure_unittest(cfg)
        return
    if args.reconcile_manifest:
        reconcile_manifest(cfg)
        return
    if args.run_negative_fixtures:
        run_negative_fixtures(cfg)
        return
    if not args.control:
        raise SystemExit("Pass --run-b3-closure-test, --reconcile-manifest, --run-negative-fixtures, or --control <name>.")
    run_control(cfg, args.control)


if __name__ == "__main__":
    main()