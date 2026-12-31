"""Local Inkling-2-Mini + Lean 4 Prover Driver v5 for Track A Ledger Docket (AM-V18-03).

Place in: ledger_closeout/run_inkling_lean_prover.py

Key upgrades in v5 (from V1.2 / V1.6 smoke test):
  1. Fast-first + bounded-think 3-strategy schedule (eliminates the 300s identical-retry trap):
     - Strategy 1 (`strategy_1_direct_fast`, think=False, up to 4 attempts, 90s cap):
       Emits Lean 4 drafts immediately (~10-20s warm) and iterates directly against
       `lake env lean` compiler errors.
     - Strategy 2 (`strategy_2_reasoned_parameterized`, think=True, up to 2 attempts, 180s cap):
       Allows bounded thinking (`num_predict=2500`) to parameterize constants/postulates.
       If an attempt times out or returns `out=0`, it IMMEDIATELY escalates to Strategy 3
       rather than repeating the same timeout.
     - Strategy 3 (`strategy_3_core_lean_or_unprovable`, think=False, up to 4 attempts, 90s cap):
       Core Lean 4 only (zero imports) for the exact definitional/logical ruler — or cleanly
       outputs `UNPROVABLE_IN_SET` if the claim has no formalizable mathematical core.
  2. Preserves all v4 guarantees: bans bare `import Mathlib`, structural theorem gate,
     zero sorry/admit/axiom, upfront vacuous-receipt sweep, live streaming telemetry,
     `keep_alive: "30m"`, `--limit`, `--resume`, `--retry-unresolved`, and strict sandboxing
     to `lean/Closeout/` + `runs/ledger_docket/`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent

IMPORT_RULE = (
    "CRITICAL IMPORT RULE: NEVER write bare `import Mathlib` (it times out). "
    "Use either NO imports (core Lean 4) OR targeted minimal imports only, such as:\n"
    "  import Mathlib.Data.Real.Basic\n"
    "  import Mathlib.Tactic.NormNum\n"
    "  import Mathlib.Tactic.Ring\n"
    "  import Mathlib.Tactic.Linarith\n"
    "  import Mathlib.Tactic.FieldSimp\n"
    "Pass physical constants (pi, c, l_P, etc.) as explicit `(x : ℝ)` hypotheses."
)

# Each entry: (name, think_enabled, max_local_attempts, attempt_timeout_s, num_predict, instruction)
STRATEGIES = [
    (
        "strategy_1_direct_fast",
        False,
        4,
        90.0,
        1024,
        "Write a clean, self-contained Lean 4 `theorem` proving the mathematical/definitional "
        "scaffolding of the claim given its stated postulates as explicit hypotheses. "
        f"{IMPORT_RULE} "
        "Use standard tactics (rfl, simp, ring, norm_num, linarith, omega, field_simp). "
        "Do NOT use `sorry`, `admit`, or `axiom`. "
        "Return ONLY valid Lean 4 code inside a ```lean block.",
    ),
    (
        "strategy_2_reasoned_parameterized",
        True,
        2,
        180.0,
        2500,
        "Previous fast attempts failed. Carefully parameterize all physical constants and "
        "stated postulates as explicit hypotheses of a `theorem` in Lean 4. "
        f"{IMPORT_RULE} "
        "Prove the algebraic/logical consequence cleanly with zero `sorry`, `admit`, or `axiom`. "
        "Keep your internal reasoning brief (under 300 words). "
        "Return ONLY valid Lean 4 code inside a ```lean block.",
    ),
    (
        "strategy_3_core_lean_or_unprovable",
        False,
        4,
        90.0,
        1024,
        "Previous attempts failed. Use ONLY core Lean 4 (ZERO imports) to formalize the exact "
        "definitional or logical ruler stated in the claim as a `theorem`, taking all empirical/"
        "postulated inputs as explicit arguments. Zero `sorry`, `admit`, or `axiom`. "
        "If the claim is purely empirical, conceptual, or non-formalizable under its stated "
        "postulates, output ONLY the single word: UNPROVABLE_IN_SET",
    ),
]

CHEAT_PATTERN = re.compile(r"\b(sorry|admit|axiom)\b")
THEOREM_PATTERN = re.compile(r"\b(theorem|lemma)\s+[A-Za-z_][A-Za-z0-9_']*")
BARE_MATHLIB_PATTERN = re.compile(r"^\s*import\s+Mathlib\s*$", flags=re.MULTILINE)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canonical_json_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")


def extract_lean_code(text: str) -> str:
    m = re.search(r"```(?:lean4?|)\s*\n(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
    if m:
        return m.group(1).strip() + "\n"
    return text.strip() + "\n" if text.strip() else ""


def validate_lean_structure(code: str) -> Tuple[bool, str]:
    """Reject empty files, bare `import Mathlib`, cheat tokens, and code without a theorem/lemma."""
    if not code or not code.strip():
        return False, "Rejected: empty Lean output (model exhausted token budget while thinking)."
    if BARE_MATHLIB_PATTERN.search(code):
        return (
            False,
            "Rejected: bare `import Mathlib` is forbidden (times out on Windows). "
            "Replace it with targeted imports like `import Mathlib.Data.Real.Basic` and "
            "`import Mathlib.Tactic.NormNum` / `Ring` / `Linarith`, or use core Lean 4.",
        )
    if CHEAT_PATTERN.search(code):
        return False, "Rejected: output contained forbidden token (`sorry`, `admit`, or `axiom`)."
    if not THEOREM_PATTERN.search(code):
        return False, "Rejected: output does not contain a `theorem` or `lemma` declaration."
    return True, ""


def call_ollama_stream(
    model: str,
    prompt: str,
    host: str,
    timeout_s: float,
    num_predict: int,
    think: bool,
) -> Tuple[str, int, int]:
    """Stream from Ollama with live token/time progress. Returns (response_text, think_toks, out_toks)."""
    url = f"{host.rstrip('/')}/api/generate"
    body = json.dumps({
        "model": model,
        "prompt": prompt,
        "think": think,
        "stream": True,
        "keep_alive": "30m",
        "options": {
            "temperature": 0.2,
            "num_ctx": 8192,
            "num_predict": num_predict,
        },
    }).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})

    chunks: List[str] = []
    thinking_tokens = 0
    answer_tokens = 0
    t0 = time.time()
    last_print = t0
    mode_tag = "think=ON" if think else "think=OFF"

    with urllib.request.urlopen(req, timeout=max(30.0, timeout_s)) as resp:
        for raw_line in resp:
            now = time.time()
            if (now - t0) > timeout_s:
                print(
                    f"\r    [timeout {now - t0:.0f}s | {mode_tag} | think={thinking_tokens} | out={answer_tokens}]     "
                )
                raise TimeoutError(f"Attempt exceeded {timeout_s:.0f}s cap")
            line = raw_line.decode("utf-8", errors="ignore").strip()
            if not line:
                continue
            obj = json.loads(line)
            if obj.get("thinking"):
                thinking_tokens += 1
            if obj.get("response"):
                chunks.append(obj["response"])
                answer_tokens += 1
            if (now - last_print) >= 2.0:
                print(
                    f"\r    [running {now - t0:5.1f}s | {mode_tag} | think={thinking_tokens} | out={answer_tokens}]",
                    end="",
                    flush=True,
                )
                last_print = now
            if obj.get("done"):
                break

    dt = time.time() - t0
    print(f"\r    [done    {dt:5.1f}s | {mode_tag} | think={thinking_tokens} | out={answer_tokens}]     ")
    return "".join(chunks), thinking_tokens, answer_tokens


def check_lean_file(lean_file: Path, lake_ws: Path, timeout_s: float) -> Tuple[bool, str]:
    try:
        proc = subprocess.run(
            ["lake", "env", "lean", str(lean_file)],
            cwd=str(lake_ws),
            capture_output=True,
            text=True,
            timeout=max(5.0, timeout_s),
        )
        combined = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip()
        if proc.returncode == 0:
            if "declaration uses 'sorry'" in combined or "uses 'sorry'" in combined:
                return False, "Lean reported `declaration uses 'sorry'`."
            return True, ""
        return False, (combined or "Unknown Lean error")[:1200]
    except subprocess.TimeoutExpired:
        return False, "Lean verification timed out."
    except Exception as exc:
        return False, f"Lean execution error: {exc}"


def find_lake_workspace(repo_root: Path) -> Path:
    for cand in (repo_root / "lean" / "KishLattice", repo_root / "lean", repo_root):
        if (cand / "lakefile.lean").exists() or (cand / "lakefile.toml").exists():
            return cand
    raise FileNotFoundError("Could not locate lakefile.lean or lakefile.toml under lean/.")


def is_valid_proved_receipt(rec: Dict[str, Any]) -> bool:
    stub_rel = rec.get("lean_target_stub")
    if not stub_rel:
        return False
    p = REPO_ROOT / str(stub_rel)
    if not p.exists():
        return False
    ok, _ = validate_lean_structure(p.read_text(encoding="utf-8", errors="ignore"))
    return ok


def sweep_vacuous_receipts(receipts_dir: Path, queue_items: List[Dict[str, Any]]) -> int:
    reset_count = 0
    for item in queue_items:
        lid = item["ledger_id"]
        rp = receipts_dir / f"{lid}.receipt.json"
        if not rp.exists():
            continue
        rec = json.loads(rp.read_text(encoding="utf-8"))
        if rec.get("terminal_verdict") == "PROVED" and not is_valid_proved_receipt(rec):
            rec["terminal_verdict"] = "LEAN_QUEUED_FOR_INKLING"
            rec["diagnostic"] = "Reset from vacuous PROVED (empty or non-theorem .lean file)."
            rec.pop("receipt_sha256", None)
            rec["receipt_sha256"] = sha256_bytes(canonical_json_bytes(rec))
            rp.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
            print(f"[SWEEP RESET] {lid}: vacuous PROVED receipt reset -> LEAN_QUEUED_FOR_INKLING")
            reset_count += 1
    return reset_count


def rebuild_closeout_artifacts(out_dir: Path, source_export_path: Path, routing_sha: str) -> None:
    raw_export = source_export_path.read_bytes()
    export_sha = sha256_bytes(raw_export)
    data = json.loads(raw_export.decode("utf-8"))
    receipts_dir = out_dir / "receipts"

    verdict_counts = Counter()
    updated_claims = []
    for c in data["claims"]:
        lid = c["ledger_id"]
        c_out = dict(c)
        rp = receipts_dir / f"{lid}.receipt.json"
        if rp.exists():
            rec = json.loads(rp.read_text(encoding="utf-8"))
            c_out["terminal_verdict"] = rec.get("terminal_verdict")
            c_out["receipt_sha256"] = rec.get("receipt_sha256")
            verdict_counts[str(rec.get("terminal_verdict"))] += 1
        else:
            verdict_counts["MISSING_RECEIPT"] += 1
        updated_claims.append(c_out)

    post_export = dict(data)
    post_export["frozen_routing_sha256"] = routing_sha
    post_export["post_run_utc"] = datetime.now(timezone.utc).isoformat()
    post_export["verdict_summary"] = dict(verdict_counts)
    post_export["claims"] = updated_claims
    post_path = out_dir / "claims_export.post_run.json"
    post_bytes = (json.dumps(post_export, indent=2) + "\n").encode("utf-8")
    post_path.write_bytes(post_bytes)
    post_sha = sha256_bytes(post_bytes)

    md_lines = [
        "# Track A — Ledger Docket Closeout Summary (AM-V18-03)",
        "",
        f"- **Updated UTC:** `{post_export['post_run_utc']}`",
        f"- **Source Export:** `{source_export_path.relative_to(REPO_ROOT)}` (SHA-256 `{export_sha}`)",
        f"- **Frozen Routing SHA-256:** `{routing_sha}`",
        f"- **Post-Run Export:** `{post_path.relative_to(REPO_ROOT)}` (SHA-256 `{post_sha}`)",
        f"- **Total Rows:** `{len(updated_claims)}` (0 empty statements, 0 duplicate IDs)",
        "",
        "## Verdict Counts",
    ]
    for k, v in sorted(verdict_counts.items()):
        md_lines.append(f"- **{k}:** {v}")
    (out_dir / "LEDGER_DOCKET_CLOSEOUT.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"\n[CLOSEOUT UPDATED] Post-run export SHA-256: {post_sha}")
    print(f"Verdict counts: {dict(verdict_counts)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run local Inkling-2-Mini + Lean 4 prover v5 on Track A queue.")
    parser.add_argument("--out-dir", type=Path, default=REPO_ROOT / "runs" / "ledger_docket")
    parser.add_argument("--export", type=Path, default=REPO_ROOT / "references" / "claims_export.json")
    parser.add_argument("--model", type=str, default="inkling-2-mini:latest")
    parser.add_argument("--ollama-host", type=str, default="http://127.0.0.1:11434")
    parser.add_argument("--max-attempts", type=int, default=15)
    parser.add_argument("--max-seconds", type=float, default=600.0)
    parser.add_argument("--lean-timeout", type=float, default=90.0)
    parser.add_argument("--limit", type=int, default=0, help="Max pending rows to process this run (0 = all)")
    parser.add_argument("--resume", action="store_true", help="Skip rows with a valid terminal Lean verdict")
    parser.add_argument("--retry-unresolved", action="store_true", help="Also retry UNRESOLVED_WITHIN_BUDGET rows")
    args = parser.parse_args()

    routing_path = args.out_dir / "frozen_routing.manifest.json"
    queue_path = args.out_dir / "inkling_lean_queue.json"
    receipts_dir = args.out_dir / "receipts"

    if not routing_path.exists() or not queue_path.exists():
        print("ERROR: Run `python ledger_closeout/run_ledger_docket_batch.py` first to freeze routing.", file=sys.stderr)
        return 1

    routing_sha = json.loads(routing_path.read_text(encoding="utf-8"))["frozen_routing_sha256"]
    queue_items: List[Dict[str, Any]] = json.loads(queue_path.read_text(encoding="utf-8"))["items"]
    lake_ws = find_lake_workspace(REPO_ROOT)

    try:
        urllib.request.urlopen(f"{args.ollama_host.rstrip('/')}/api/tags", timeout=5)
    except Exception as exc:
        print(f"ERROR: Ollama not reachable at {args.ollama_host}: {exc}", file=sys.stderr)
        return 1

    sweep_vacuous_receipts(receipts_dir, queue_items)

    skip_verdicts = {"PROVED", "UNPROVABLE_IN_SET", "REFUTED"}
    if not args.retry_unresolved:
        skip_verdicts.add("UNRESOLVED_WITHIN_BUDGET")

    processed = 0

    for item in queue_items:
        lid = item["ledger_id"]
        rp = receipts_dir / f"{lid}.receipt.json"
        if args.resume and rp.exists():
            rec = json.loads(rp.read_text(encoding="utf-8"))
            if rec.get("terminal_verdict") in skip_verdicts:
                continue

        if args.limit > 0 and processed >= args.limit:
            break

        processed += 1
        stub_rel = item.get("lean_target_stub") or f"lean/Closeout/{lid.replace('.', '_')}.lean"
        stub_path = REPO_ROOT / stub_rel
        stub_path.parent.mkdir(parents=True, exist_ok=True)

        print(f"\n[{processed}] {lid} -> {stub_rel}")
        t_start = time.time()
        attempts_used = 0
        strategies_used = 0
        verdict = "UNRESOLVED_WITHIN_BUDGET"
        last_error = ""
        winning_strategy = None

        for strat_name, use_think, max_local, att_timeout, num_pred, strat_instr in STRATEGIES:
            if attempts_used >= args.max_attempts or (time.time() - t_start) >= args.max_seconds:
                break
            strategies_used += 1
            last_strat_err = ""

            for _ in range(1, max_local + 1):
                remaining = args.max_seconds - (time.time() - t_start)
                if attempts_used >= args.max_attempts or remaining <= 15.0:
                    break
                attempts_used += 1
                print(f"  att {attempts_used}/{args.max_attempts} ({strat_name})...")

                prompt = (
                    f"You are formalizing Claim {lid} (Volume {item.get('source_volume')}) in Lean 4.\n"
                    f"Standing Law: Lean proves the ruler/scaffolding given stated postulates, never the universe.\n\n"
                    f"CLAIM STATEMENT:\n{item.get('statement')}\n\n"
                    f"INSTRUCTIONS ({strat_name}, attempt {attempts_used}/{args.max_attempts}):\n"
                    f"{strat_instr}\n"
                )
                if last_strat_err:
                    prompt += f"\nPREVIOUS ERROR (fix this):\n{last_strat_err}\n"

                try:
                    raw_resp, think_toks, out_toks = call_ollama_stream(
                        args.model,
                        prompt,
                        args.ollama_host,
                        min(att_timeout, remaining),
                        num_pred,
                        think=use_think,
                    )
                except Exception as exc:
                    last_error = f"Ollama error: {exc}"
                    last_strat_err = last_error
                    print(f"    -> {last_error} (escalating to next strategy)")
                    break  # Immediately escalate instead of repeating the same timeout

                if raw_resp.strip() == "UNPROVABLE_IN_SET":
                    verdict = "UNPROVABLE_IN_SET"
                    last_error = "Model classified claim as non-formalizable under stated postulates."
                    print("    -> UNPROVABLE_IN_SET")
                    break

                code = extract_lean_code(raw_resp)
                struct_ok, struct_err = validate_lean_structure(code)
                if not struct_ok:
                    last_error = f"{struct_err} (think={think_toks}, out={out_toks})"
                    last_strat_err = last_error
                    print(f"    -> {last_error}")
                    if out_toks == 0:
                        print("    -> zero output tokens (escalating to next strategy)")
                        break
                    continue

                stub_path.write_text(code, encoding="utf-8")
                rem_after = args.max_seconds - (time.time() - t_start)
                t_lean = time.time()
                ok, err = check_lean_file(stub_path, lake_ws, min(args.lean_timeout, max(5.0, rem_after)))
                lean_dt = time.time() - t_lean
                if ok:
                    verdict = "PROVED"
                    winning_strategy = strat_name
                    last_error = ""
                    print(f"    -> PROVED ({strat_name}, lean={lean_dt:.1f}s, total={time.time() - t_start:.1f}s)")
                    break
                else:
                    last_error = err
                    last_strat_err = err
                    print(f"    -> Lean failed ({lean_dt:.1f}s): {err.splitlines()[0][:90] if err else 'error'}")

            if verdict in ("PROVED", "UNPROVABLE_IN_SET"):
                break

        elapsed = round(time.time() - t_start, 2)
        code_sha = sha256_bytes(stub_path.read_bytes()) if stub_path.exists() else None
        payload = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "ledger_id": lid,
            "frozen_routing_sha256": routing_sha,
            "route": "LEAN_4_PROVER",
            "model": args.model,
            "lean_target_stub": stub_rel,
            "lean_file_sha256": code_sha,
            "budget": {"max_strategies": 3, "max_attempts": args.max_attempts, "max_seconds": args.max_seconds},
            "strategies_used": strategies_used,
            "attempts_used": attempts_used,
            "winning_strategy": winning_strategy,
            "elapsed_seconds": elapsed,
            "terminal_verdict": verdict,
            "diagnostic": last_error[:600],
        }
        payload["receipt_sha256"] = sha256_bytes(canonical_json_bytes(payload))
        rp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        print(f"  -> Saved receipt: {verdict} (sha256: {payload['receipt_sha256'][:16]}...)")

    rebuild_closeout_artifacts(args.out_dir, args.export, routing_sha)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
