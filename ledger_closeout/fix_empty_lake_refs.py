"""One-shot fix for the 18 non-Lean rows that had empty lake_refs."""
import hashlib, json
from collections import Counter
from pathlib import Path

out_dir = Path("runs/ledger_docket")
receipts_dir = out_dir / "receipts"
export_path = Path("references/claims_export.json")
data = json.loads(export_path.read_text(encoding="utf-8"))
routing_sha = json.loads((out_dir / "frozen_routing.manifest.json").read_text(encoding="utf-8"))["frozen_routing_sha256"]

fixed = 0
verdict_counts = Counter()
updated = []
for c in data["claims"]:
    lid = c["ledger_id"]
    rp = receipts_dir / f"{lid}.receipt.json"
    rec = json.loads(rp.read_text(encoding="utf-8"))
    if rec.get("terminal_verdict") == "LAKE_REF_MISSING" and not rec.get("lake_refs_missing"):
        rec["terminal_verdict"] = "NON_LAKE_CONTRACT_OR_ALGEBRA_AUDIT"
        rec["note"] = "Non-Lean row with no external lake_refs declared; routed to algebraic/contract audit (0 missing lake files)."
        rec.pop("receipt_sha256", None)
        rec["receipt_sha256"] = hashlib.sha256(json.dumps(rec, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
        rp.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
        fixed += 1
    c_out = dict(c)
    c_out["terminal_verdict"] = rec.get("terminal_verdict")
    c_out["receipt_sha256"] = rec.get("receipt_sha256")
    verdict_counts[str(c_out["terminal_verdict"])] += 1
    updated.append(c_out)

post = dict(data)
post["frozen_routing_sha256"] = routing_sha
post["verdict_summary"] = dict(verdict_counts)
post["claims"] = updated
post_bytes = (json.dumps(post, indent=2) + "\n").encode("utf-8")
(out_dir / "claims_export.post_run.json").write_bytes(post_bytes)
print(f"Reclassified {fixed} empty-lake_refs rows (0 missing lake files on disk).")
print("Updated verdicts:", dict(verdict_counts))
print("Post-run export SHA-256:", hashlib.sha256(post_bytes).hexdigest())
