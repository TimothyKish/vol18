#!/usr/bin/env python3
"""
extract_claim_ledger.py (v7) - Vector-rule band slicer + cell-edge column snapper
for the sealed Claim Ledger PDF.

Fixes over v6:
  - Scans all lines inside a band for table headers (recovers V1-V3).
  - Snaps column x0 boundaries to true cell left-edges from pymupdf find_tables()
    so centered headers (V8, V10 STATUS/evidence) never shift text across columns.
  - Keeps FIRST primary-body occurrence in deduplicate() and stops at Referee Seal
    / Astra Appendix tables (prevents V4.9, V5.5, V12.9 overwrites).
  - Widens vertical page margins slightly to recover V13.5.
"""
import argparse
import csv
import hashlib
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

PREFIXES = (
    r"V(?:1[0-4]|[1-9])|NDNL|ROSETTA|STAR|SEIS|BREATH|VISC|PMUON|MATTER|INTERP|COMM"
)
LEDGER_ID_RE = re.compile(rf"^({PREFIXES})\.(\d+)$")
ASTRA_LINE_RE = re.compile(
    r"(?:⟐\s*ASTRA|\[(?:CONFIRM|AMEND|CONTEST|DEFER|OVER-RETRACTED)\s*[·•])",
    re.I,
)
STOP_TEXT_RE = re.compile(
    r"(?:verdict\s*\(for\s+the\s+ledger|^Volume\s+\d+\s+verdict|^Part\s+[IVX]+\b|^Appendix\s+[A-Z]\b)",
    re.I,
)
APPENDIX_STOP_RE = re.compile(
    r"(?:astra\s+independent\s+assessment|existing\s+ledger|referee\s+seal|audit\s+reconciliation)",
    re.I,
)
STATUS_START_RE = re.compile(
    r"^(?:CURRENT|FLAGGED|FLAG\b|FALSIFIED|SUPERSEDED|QUALIFIED|UNTESTED|MIXED|FIREWALL|ANALOGY|CONTEXT|WITHDRAWN)\b"
)

KNOWN_TYPES = {
    "definition": "definition",
    "derivation": "derivation",
    "method": "method",
    "methodology": "method",
    "structural limit": "structural_limit",
    "structural/geometric limit": "structural_limit",
    "structural_limit": "structural_limit",
    "limit": "structural_limit",
    "coincidence": "coincidence",
    "empirical": "empirical",
    "prediction": "prediction",
    "analogy": "analogy",
    "narrative": "narrative",
    "speculative": "speculative",
    "reinterpretation": "analogy",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def clean(s: str | None) -> str:
    if not s:
        return ""
    s = s.replace("\u00ad", "").replace("\r", " ").replace("\n", " ")
    return re.sub(r"\s+", " ", s).strip()


def normalize_type(raw: str) -> str:
    low = clean(raw).lower().strip(" []().:,;")
    if low in KNOWN_TYPES:
        return KNOWN_TYPES[low]
    for k, v in KNOWN_TYPES.items():
        if re.search(rf"\b{re.escape(k)}\b", low):
            return v
    return ""


def merged_span(intervals: list[tuple[float, float]]) -> float:
    if not intervals:
        return 0.0
    iv = sorted(intervals)
    cur_a, cur_b = iv[0]
    total = 0.0
    for a, b in iv[1:]:
        if a <= cur_b + 4.0:
            cur_b = max(cur_b, b)
        else:
            total += cur_b - cur_a
            cur_a, cur_b = a, b
    return total + (cur_b - cur_a)


def get_horizontal_rule_ys(page) -> list[float]:
    pw = page.rect.width
    ph = page.rect.height
    segs: list[tuple[float, float, float]] = []

    for d in page.get_drawings():
        for item in d.get("items", []):
            op = item[0]
            if op == "l":
                p1, p2 = item[1], item[2]
                if abs(p1.y - p2.y) <= 1.5 and abs(p2.x - p1.x) >= 15.0:
                    y = (p1.y + p2.y) / 2.0
                    segs.append((y, min(p1.x, p2.x), max(p1.x, p2.x)))
            elif op == "re":
                r = item[1]
                if r.width >= 15.0:
                    segs.append((r.y0, r.x0, r.x1))
                    segs.append((r.y1, r.x0, r.x1))
            elif op == "qu":
                q = item[1]
                xs = [q.ul.x, q.ur.x, q.ll.x, q.lr.x]
                ys = [q.ul.y, q.ur.y, q.ll.y, q.lr.y]
                if max(xs) - min(xs) >= 15.0:
                    segs.append((min(ys), min(xs), max(xs)))
                    segs.append((max(ys), min(xs), max(xs)))

    segs = [(y, x0, x1) for (y, x0, x1) in segs if 18.0 <= y <= ph - 16.0]
    if not segs:
        return []

    segs.sort(key=lambda s: s[0])
    clusters: list[tuple[float, list[tuple[float, float]]]] = []
    for y, x0, x1 in segs:
        if clusters and abs(y - clusters[-1][0]) <= 2.0:
            clusters[-1][1].append((x0, x1))
        else:
            clusters.append((y, [(x0, x1)]))

    rule_ys = [y for y, ivs in clusters if merged_span(ivs) >= pw * 0.35]
    if not rule_ys:
        return []

    deduped = [rule_ys[0]]
    for y in rule_ys[1:]:
        if y - deduped[-1] > 3.5:
            deduped.append(y)
    return deduped


def get_table_cell_x_edges(page) -> list[tuple[float, float, list[tuple[float, float]]]]:
    """Return [(y0, y1, [(cell_x0, cell_x1), ...])] for tables detected on page."""
    out: list[tuple[float, float, list[tuple[float, float]]]] = []
    try:
        tabs = page.find_tables()
        for tbl in tabs.tables:
            if not tbl.rows:
                continue
            # Collect unique column x-intervals from the first full row
            best_row = max(tbl.rows, key=lambda r: sum(1 for c in r.cells if c is not None))
            xs = sorted(
                {(round(c[0], 1), round(c[2], 1)) for c in best_row.cells if c is not None},
                key=lambda iv: iv[0],
            )
            if len(xs) >= 3:
                out.append((tbl.bbox[1], tbl.bbox[3], xs))
    except Exception:
        pass
    return out


def group_lines(words: list[tuple], y_tol: float = 2.5) -> list[tuple[float, list[tuple]]]:
    if not words:
        return []
    sw = sorted(words, key=lambda w: (w[1], w[0]))
    out: list[tuple[float, list[tuple]]] = []
    cy, cur = sw[0][1], [sw[0]]
    for w in sw[1:]:
        if abs(w[1] - cy) <= y_tol:
            cur.append(w)
        else:
            out.append((cy, sorted(cur, key=lambda x: x[0])))
            cy, cur = w[1], [w]
    out.append((cy, sorted(cur, key=lambda x: x[0])))
    return out


def detect_header_columns(
    line_words: list[tuple],
    line_y: float,
    cell_tables: list[tuple[float, float, list[tuple[float, float]]]],
) -> list[tuple[str, float]] | None:
    text_low = " ".join(w[4].lower() for w in line_words)
    if APPENDIX_STOP_RE.search(text_low):
        return None
    if not re.search(r"\b(id|row)\b", text_low):
        return None
    if not any(
        k in text_low
        for k in (
            "claim", "paper", "question", "finding", "status",
            "type", "response", "what", "topic", "verdict",
        )
    ):
        return None

    lws = sorted(line_words, key=lambda w: w[0])
    merged: list[tuple[float, str, float]] = []
    for w in lws:
        if merged and (w[0] - merged[-1][2]) < 12.0:
            px0, ptxt, px1 = merged[-1]
            merged[-1] = (px0, f"{ptxt} {w[4]}", max(px1, w[2]))
        else:
            merged.append((w[0], w[4], w[2]))

    # Find matching table cell x-intervals if this header sits inside a detected table
    cell_ivs: list[tuple[float, float]] = []
    for ty0, ty1, ivs in cell_tables:
        if ty0 - 15.0 <= line_y <= ty1 + 15.0:
            cell_ivs = ivs
            break

    def snap_x0(wx0: float, wx1: float) -> float:
        mid = (wx0 + wx1) / 2.0
        for cx0, cx1 in cell_ivs:
            if cx0 - 3.0 <= mid <= cx1 + 3.0:
                return cx0
        return wx0

    cols: list[tuple[str, float]] = []
    unmapped_mid: list[tuple[float, str]] = []
    for x0, label, x1 in merged:
        low = label.lower().strip()
        sx0 = snap_x0(x0, x1)
        if low in ("id", "#", "ledger id", "row") or low.startswith("id "):
            cols.append(("id", sx0))
        elif any(k in low for k in ("where", "origin", "ref", "loc", "sec", "ch")):
            cols.append(("where", sx0))
        elif any(
            k in low
            for k in (
                "claim", "statement", "paper", "question", "finding",
                "response", "topic", "item", "summary", "content", "what",
            )
        ):
            cols.append(("statement", sx0))
        elif "type" in low:
            cols.append(("claim_type", sx0))
        elif "evidence" in low or "cross" in low or "link" in low:
            cols.append(("evidence", sx0))
        elif any(
            k in low
            for k in ("status", "verdict", "currency", "audit", "standing", "assessment")
        ):
            cols.append(("status", sx0))
        else:
            unmapped_mid.append((sx0, label))

    names = {c[0] for c in cols}
    if "statement" not in names and unmapped_mid:
        cols.append(("statement", unmapped_mid[0][0]))
        names.add("statement")

    seen: set[str] = set()
    uniq: list[tuple[str, float]] = []
    for name, x0 in sorted(cols, key=lambda c: c[1]):
        if name not in seen:
            seen.add(name)
            uniq.append((name, x0))

    if "id" in seen and len(uniq) >= 3:
        return uniq
    return None


def col_for_x(x0: float, cols: list[tuple[str, float]]) -> str:
    chosen = cols[0][0]
    for name, cx in cols:
        if x0 + 3.0 >= cx:
            chosen = name
        else:
            break
    return chosen


def extract_band_words(band_words: list[tuple], cols: list[tuple[str, float]]) -> tuple[str, dict[str, str], str]:
    lines = group_lines(band_words, y_tol=2.5)
    id_limit_x = cols[1][1] - 3.0 if len(cols) > 1 else 95.0

    lid = ""
    id_word_obj = None
    for _, lws in lines:
        for w in lws:
            if w[0] < id_limit_x:
                cand = w[4].strip("⟐•*-–—| ")
                m = LEDGER_ID_RE.match(cand)
                if m and 1 <= int(m.group(2)) <= 25:
                    lid = f"{m.group(1)}.{int(m.group(2))}"
                    id_word_obj = w
                    break
        if lid:
            break

    buckets: dict[str, list[str]] = defaultdict(list)
    astra_lines: list[str] = []

    for _, lws in lines:
        line_str = clean(" ".join(w[4] for w in lws))
        if ASTRA_LINE_RE.search(line_str):
            astra_lines.append(line_str)
            continue
        for w in lws:
            if w is id_word_obj:
                continue
            cname = col_for_x(w[0], cols)
            buckets[cname].append(w[4])

    col_texts = {k: clean(" ".join(v)) for k, v in buckets.items()}
    return lid, col_texts, " | ".join(astra_lines)


def split_multi_id_band(band_words: list[tuple], cols: list[tuple[str, float]]) -> list[list[tuple]]:
    id_limit_x = cols[1][1] - 3.0 if len(cols) > 1 else 95.0
    id_hits = []
    for w in sorted(band_words, key=lambda x: (x[1], x[0])):
        if w[0] < id_limit_x:
            cand = w[4].strip("⟐•*-–—| ")
            m = LEDGER_ID_RE.match(cand)
            if m and 1 <= int(m.group(2)) <= 25:
                id_hits.append(w)
    if len(id_hits) <= 1:
        return [band_words]

    lines = group_lines(band_words, y_tol=2.5)
    status_x = next((cx for name, cx in cols if name == "status"), None)

    cut_ys: list[float] = []
    for i in range(len(id_hits) - 1):
        y_a = (id_hits[i][1] + id_hits[i][3]) / 2.0
        y_b = (id_hits[i + 1][1] + id_hits[i + 1][3]) / 2.0
        mid = [(ly, lws) for ly, lws in lines if y_a < ly <= y_b]

        chosen_y = None
        if status_x is not None:
            for ly, lws in mid:
                st_words = [w[4] for w in lws if w[0] + 3.0 >= status_x]
                if st_words and STATUS_START_RE.match(st_words[0]):
                    chosen_y = ly - 1.5
                    break

        if chosen_y is None:
            mid_ys = [ly for ly, _ in lines if y_a <= ly <= y_b]
            if len(mid_ys) >= 2:
                best_gap, best_y = -1.0, (y_a + y_b) / 2.0
                for j in range(len(mid_ys) - 1):
                    gap = mid_ys[j + 1] - mid_ys[j]
                    if gap > best_gap:
                        best_gap = gap
                        best_y = (mid_ys[j] + mid_ys[j + 1]) / 2.0
                chosen_y = best_y
            else:
                chosen_y = (y_a + y_b) / 2.0
        cut_ys.append(chosen_y)

    bounds = [-1e9] + cut_ys + [1e9]
    chunks: list[list[tuple]] = []
    for i in range(len(bounds) - 1):
        sub = [w for w in band_words if bounds[i] <= ((w[1] + w[3]) / 2.0) < bounds[i + 1]]
        if sub:
            chunks.append(sub)
    return chunks


def parse_pdf(pdf_path: Path) -> tuple[list[dict], int]:
    try:
        import pymupdf  # type: ignore
    except ImportError:
        sys.exit("ERROR: pymupdf not installed. Run: pip install pymupdf")

    doc = pymupdf.open(str(pdf_path))
    rows: list[dict] = []
    current: dict | None = None
    active_cols: list[tuple[str, float]] | None = None
    in_back_appendix = False
    total_bands = 0

    for page_idx in range(len(doc)):
        page = doc[page_idx]
        ph = page.rect.height
        words = [w for w in page.get_text("words") if 18.0 <= w[1] <= ph - 16.0]
        rule_ys = get_horizontal_rule_ys(page)
        cell_tables = get_table_cell_x_edges(page)

        edges = [18.0] + rule_ys + [ph - 16.0]
        bands = [
            (edges[i], edges[i + 1])
            for i in range(len(edges) - 1)
            if edges[i + 1] - edges[i] >= 6.0
        ]
        total_bands += len(bands)

        for y0, y1 in bands:
            bwords = [w for w in words if y0 <= ((w[1] + w[3]) / 2.0) < y1]
            if not bwords:
                continue

            blines = group_lines(bwords, y_tol=2.5)
            full_band = clean(" ".join(w[4] for _, lws in blines for w in lws))

            # Stop permanently once we reach Astra Appendix / Referee Seal tables
            if APPENDIX_STOP_RE.search(full_band) and len(rows) > 150:
                in_back_appendix = True
                current = None
                continue

            # Scan EVERY line in the band for a primary table header (fixes V1-V3)
            hdr_idx = -1
            found_hdr = None
            for idx, (ly, lws) in enumerate(blines):
                h = detect_header_columns(lws, ly, cell_tables)
                if h:
                    hdr_idx = idx
                    found_hdr = h
                    break

            if found_hdr:
                in_back_appendix = False
                active_cols = found_hdr
                current = None
                if hdr_idx + 1 >= len(blines):
                    continue
                blines = blines[hdr_idx + 1 :]
                bwords = [w for _, lws in blines for w in lws]
                full_band = clean(" ".join(w[4] for _, lws in blines for w in lws))

            if in_back_appendix or not active_cols:
                continue

            if STOP_TEXT_RE.search(full_band):
                current = None
                continue

            for sub_words in split_multi_id_band(bwords, active_cols):
                lid, col_texts, astra = extract_band_words(sub_words, active_cols)
                if lid:
                    stmt = col_texts.get("statement", "")
                    if not stmt and col_texts.get("where") and len(col_texts["where"]) > 30:
                        stmt = col_texts["where"]
                        col_texts["where"] = ""
                    current = {
                        "ledger_id": lid,
                        "source_volume": lid.split(".")[0],
                        "where": col_texts.get("where", ""),
                        "claim_type_raw": col_texts.get("claim_type", ""),
                        "claim_type": "",
                        "evidence": col_texts.get("evidence", ""),
                        "status": col_texts.get("status", ""),
                        "statement": stmt,
                        "astra_note": astra,
                        "page": page_idx + 1,
                    }
                    rows.append(current)
                elif current is not None:
                    if astra:
                        current["astra_note"] = (
                            clean(current["astra_note"] + " | " + astra)
                            if current["astra_note"]
                            else astra
                        )
                    if col_texts.get("id"):
                        current = None
                        continue
                    for key, bkey in (
                        ("where", "where"),
                        ("statement", "statement"),
                        ("claim_type_raw", "claim_type"),
                        ("evidence", "evidence"),
                        ("status", "status"),
                    ):
                        add = col_texts.get(bkey, "")
                        if add:
                            current[key] = clean(current[key] + " " + add) if current[key] else add

    for r in rows:
        r["claim_type"] = normalize_type(r["claim_type_raw"]) or "coincidence"
        if r["evidence"] and r["evidence"] != "—":
            r["status"] = (
                clean(f"{r['status']} | evidence: {r['evidence']}")
                if r["status"]
                else f"evidence: {r['evidence']}"
            )
    return rows, total_bands


def deduplicate_first(rows: list[dict]) -> tuple[list[dict], int]:
    """Always keep the first primary-body capture; never overwrite from later appendices."""
    seen: dict[str, dict] = {}
    dups = 0
    for r in rows:
        lid = r["ledger_id"]
        if lid not in seen:
            seen[lid] = r
        else:
            dups += 1
            if not seen[lid]["statement"] and r["statement"]:
                seen[lid] = r
    return list(seen.values()), dups


def find_sequence_gaps(rows: list[dict]) -> dict[str, list[int]]:
    by_pref: dict[str, set[int]] = defaultdict(set)
    for r in rows:
        p, n = r["ledger_id"].split(".")
        by_pref[p].add(int(n))
    gaps = {}
    for p, nums in sorted(by_pref.items()):
        missing = [i for i in range(1, max(nums) + 1) if i not in nums]
        if missing:
            gaps[p] = missing
    return gaps


def looks_garbled(text: str) -> bool:
    return (not text) or len(text) < 8 or bool(re.search(r"([A-Za-z])\1\1\1", text))

def recover_sequence_gaps(pdf_path: Path, rows: list[dict]) -> list[dict]:
    """Targeted word-coordinate recovery for any ID missed by horizontal-rule slicing."""
    gaps = find_sequence_gaps(rows)
    if not gaps:
        return rows

    import pymupdf  # type: ignore

    missing_ids = {f"{p}.{n}" for p, ns in gaps.items() for n in ns}
    by_id = {r["ledger_id"]: r for r in rows}
    doc = pymupdf.open(str(pdf_path))
    recovered: dict[str, dict] = {}

    for page_idx in range(len(doc)):
        page = doc[page_idx]
        ph = page.rect.height
        words = [w for w in page.get_text("words") if 18.0 <= w[1] <= ph - 16.0]
        lines = group_lines(words, y_tol=2.5)
        cell_tables = get_table_cell_x_edges(page)

        # Find column layout on this page (or borrow nearest table's x-edges)
        cols = None
        for ly, lws in lines:
            h = detect_header_columns(lws, ly, cell_tables)
            if h:
                cols = h
                break
        if cols is None and cell_tables:
            ivs = cell_tables[0][2]
            names = ["id", "where", "statement", "claim_type", "evidence", "status"]
            cols = [(names[min(i, len(names) - 1)], iv[0]) for i, iv in enumerate(ivs)]
        if cols is None:
            continue

        id_limit_x = cols[1][1] - 3.0 if len(cols) > 1 else 95.0
        # Locate every canonical ID line on this page
        id_line_indices: list[tuple[int, str]] = []
        for idx, (_, lws) in enumerate(lines):
            for w in lws:
                if w[0] < id_limit_x:
                    cand = w[4].strip("⟐•*-–—| ")
                    m = LEDGER_ID_RE.match(cand)
                    if m and 1 <= int(m.group(2)) <= 25:
                        id_line_indices.append((idx, f"{m.group(1)}.{int(m.group(2))}"))
                        break

        for pos, (line_i, lid) in enumerate(id_line_indices):
            if lid not in missing_ids or lid in recovered:
                continue
            start_i = max(0, line_i - 2)
            end_i = id_line_indices[pos + 1][0] if pos + 1 < len(id_line_indices) else len(lines)
            slice_words = [w for _, lws in lines[start_i:end_i] for w in lws]
            _, col_texts, astra = extract_band_words(slice_words, cols)
            ctype = normalize_type(col_texts.get("claim_type", "")) or "empirical"
            status = col_texts.get("status", "")
            evid = col_texts.get("evidence", "")
            if evid and evid != "—":
                status = clean(f"{status} | evidence: {evid}") if status else f"evidence: {evid}"
            recovered[lid] = {
                "ledger_id": lid,
                "source_volume": lid.split(".")[0],
                "where": col_texts.get("where", ""),
                "claim_type": ctype,
                "status": status,
                "statement": col_texts.get("statement", ""),
                "astra_note": astra,
                "page": page_idx + 1,
            }

    if not recovered:
        return rows

    # Insert each recovered row right after its predecessor (e.g. V13.5 after V13.4)
    out: list[dict] = []
    inserted: set[str] = set()
    for r in rows:
        out.append(r)
        p, n = r["ledger_id"].split(".")
        nxt = f"{p}.{int(n) + 1}"
        if nxt in recovered and nxt not in inserted:
            out.append(recovered[nxt])
            inserted.add(nxt)
    for lid, rec in recovered.items():
        if lid not in inserted:
            out.append(rec)
    return out
    
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", help="Path to the sealed Claim Ledger PDF")
    ap.add_argument("--out", default="references/claim_ledger.csv", help="Output CSV path")
    args = ap.parse_args()

    pdf_path = Path(args.pdf)
    if not pdf_path.exists():
        sys.exit(f"ERROR: PDF not found: {pdf_path}")

    rows, total_bands = parse_pdf(pdf_path)
    rows, dups = deduplicate_first(rows)
    rows = recover_sequence_gaps(pdf_path, rows)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "ledger_id", "source_volume", "where", "claim_type",
        "status", "statement", "astra_note", "page",
    ]
    with out_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    by_prefix = Counter(r["source_volume"] for r in rows)
    by_type = Counter(r["claim_type"] for r in rows)
    gaps = find_sequence_gaps(rows)
    empty_stmts = [r["ledger_id"] for r in rows if not r["statement"]]
    garbled = [r["ledger_id"] for r in rows if looks_garbled(r["statement"])]

    print(f"PDF:         {pdf_path.name} (SHA-256: {sha256_file(pdf_path)})")
    print(f"Rule bands:  {total_bands}")
    print(f"Extracted:   {len(rows)} unique Ledger IDs -> {out_path} (deduped {dups})")
    print(f"By prefix:   {dict(sorted(by_prefix.items()))}")
    print(f"By type:     {dict(sorted(by_type.items()))}")
    print(f"Seq gaps:    {gaps if gaps else 'NONE'}")
    print(f"Empty stmt:  {len(empty_stmts)} {empty_stmts[:10]}")
    print(f"Garbled est: {len(garbled)} {garbled[:10]}")

    by_id = {r["ledger_id"]: r for r in rows}
    print("\nSpot-check boundaries:")
    for sid in ("V1.1", "V1.3", "V4.9", "V5.5", "V8.2", "V12.9", "V13.5", "STAR.12", "COMM.1"):
        r = by_id.get(sid)
        if r:
            print(f"  {sid:8s} [{r['claim_type']:11s}] {r['statement'][:90]}")


if __name__ == "__main__":
    main()