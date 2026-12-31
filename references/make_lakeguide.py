#!/usr/bin/env python3
"""
make_lakeguide.py - Build references/LAKEGUIDE.md and references/lakeguide.json,
a reproducible, recursive, read-only index of all CSV and JSONL data lakes.

Upgrades over v1:
- Recursive directory walk with relative paths (disable with --no-recursive).
- Single-pass binary SHA-256 + line count + byte size (fast on multi-million-row lakes).
- UTF-8 safe on Windows (encoding="utf-8", errors="replace").
- Firewall enforcement: SEALED / PROTECTED lakes never emit head rows.
- Nested JSONL key peeking (_raw_payload / geometry_payload) + sample domain/lake_id.
- Cross-volume duplicate SHA-256 summary.

Usage:
  python -I references/make_lakeguide.py <path\\to\\repo_or_lakes> ^
         --out references\\LAKEGUIDE.md --json references\\lakeguide.json
"""
import argparse
import csv
import hashlib
import json
import os
import re
from collections import defaultdict

SKIP_DIRS = {
    ".git", ".lake", "__pycache__", ".venv", "venv", "env",
    "node_modules", ".pytest_cache", ".mypy_cache", ".ruff_cache",
}

# Sealed facts from the Vol 17 pre-registration geobox. Override/extend via --meta.
DEFAULT_META = {
    "c1_cepheid": {
        "role": "C1 - Cepheid/Leavitt control (primary, arm-isolation)",
        "features_target": "[log10P, nuis] -> abs W_G",
        "class": "independent Gaia Cepheid lake",
        "programme": "current",
        "expected_sha": "36b7bb160d7c422888c8fa2008618788bd719143c480833bf433d95f415b770f",
    },
    "c2_sparc_btfr": {
        "role": "C2 - Baryonic Tully-Fisher control",
        "features_target": "[log10 v_flat, nuis] -> log10 M_bar",
        "class": "SPARC train split (test-47 disjoint)",
        "programme": "current",
        "expected_sha": "f5d0db018af168589889004bf813fc91f806524065c5690ca591b721c439b4ca",
    },
    "c3_kepler": {
        "role": "C3 - Kepler third-law control (two-feature)",
        "features_target": "[log10 a, log10 M_star, nuis] -> log10 T",
        "class": "NASA Exoplanet Archive",
        "programme": "current",
        "expected_sha": "e763bb2c08b5abd75954cb579b766710276fa076cdadace1eff7f03d4099119e",
    },
    "c4_sparc_planted": {
        "role": "C4 - planted-law capacity control (d=6)",
        "features_target": "[log10 g_bar, r_norm, log10 SB, gas_frac, +2 nuis] -> y",
        "class": "SPARC, test-47 excluded",
        "programme": "current",
        "expected_sha": "f2a78d854fab842f292034ba9fd8e150a1821731db944c1bb36bc3b5c90c626b",
    },
    "p2_sparc": {
        "role": "Part II - SPARC RAR residual (THE UNKNOWN)",
        "firewall": "SEALED - do NOT read or score ahead of the DOI lock",
        "features_target": "residual r = g_obs - g_baseline",
        "class": "SPARC sealed lake",
        "programme": "current",
        "expected_sha": "866bac2c01cd6458679f448e792f9d6c00e6312908f926960ef39a67b42d3d55",
    },
    "test-47": {
        "role": "SPARC RAR test fold",
        "firewall": "PROTECTED - single-use forever; never split, never re-scored",
        "class": "SPARC",
        "programme": "current",
    },
    "train-102": {
        "role": "SPARC RAR train split",
        "class": "SPARC",
        "programme": "current",
    },
}


def sha256_and_lines(path, buf=1 << 20):
    """Single binary pass: returns (sha256_hex, total_lines, size_bytes)."""
    h = hashlib.sha256()
    newlines = 0
    size = 0
    last_byte = b""
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(buf), b""):
            h.update(chunk)
            newlines += chunk.count(b"\n")
            size += len(chunk)
            last_byte = chunk[-1:]
    total_lines = newlines + (1 if size > 0 and last_byte != b"\n" else 0)
    return h.hexdigest(), total_lines, size


def profile_csv(path, head_n, redact_head=False):
    with open(path, "r", encoding="utf-8", errors="replace", newline="") as f:
        r = csv.reader(f)
        try:
            fields = next(r)
        except StopIteration:
            return [], [], {}, {}
        if redact_head:
            return fields, [], {}, {}
        rows = [row for _, row in zip(range(head_n), r)]
    return fields, rows, {}, {}


def profile_jsonl(path, head_n, redact_head=False):
    fields, rows = [], []
    nested_fields = defaultdict(list)
    sample_tags = {}
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(obj, dict):
                continue
            for k in obj:
                if k not in fields:
                    fields.append(k)
            for container in ("_raw_payload", "geometry_payload"):
                sub = obj.get(container)
                if isinstance(sub, dict):
                    for sk in sub:
                        if sk not in nested_fields[container]:
                            nested_fields[container].append(sk)
            for tag in ("domain", "lake_id", "volume"):
                if tag in obj and tag not in sample_tags and obj[tag] is not None:
                    sample_tags[tag] = obj[tag]
            if not redact_head:
                rows.append(obj)
            if len(rows) >= head_n or (redact_head and fields):
                break
    return fields, rows, dict(nested_fields), sample_tags


def infer_programme(rel_path):
    p = rel_path.replace("\\", "/").lower()
    if re.search(r"(^|/)vol1[5-9]($|/)|vectorpull|reach0[12]|symbolic_control", p):
        return "current"
    if re.search(r"(^|/)vol([1-9]|1[0-4])($|/)|sister_papers|kishlattice star|inputs_promoted|scalarized|unified_master", p):
        return "old-16pi (firewalled from current programme)"
    return "unclassified"


def discover_files(root, recursive=True, skip_dirs=SKIP_DIRS):
    found = []
    if not recursive:
        for name in sorted(os.listdir(root)):
            full = os.path.join(root, name)
            if os.path.isfile(full) and os.path.splitext(name)[1].lower() in (".csv", ".jsonl"):
                found.append(full)
        return found
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in skip_dirs)
        for name in sorted(filenames):
            if os.path.splitext(name)[1].lower() in (".csv", ".jsonl"):
                found.append(os.path.join(dirpath, name))
    return found


def fmt_size(n_bytes):
    for unit in ("B", "KB", "MB", "GB"):
        if n_bytes < 1024 or unit == "GB":
            return f"{n_bytes:.1f} {unit}" if unit != "B" else f"{n_bytes} B"
        n_bytes /= 1024.0
    return f"{n_bytes} B"


def clip(s, max_chars):
    s = str(s)
    return s if len(s) <= max_chars else s[: max_chars - 3] + "..."


def meta_for(path, rel_path, meta):
    stem = os.path.splitext(os.path.basename(path))[0].lower()
    rel_key = rel_path.replace("\\", "/").lower()
    m = dict(meta.get(rel_key, meta.get(stem, {})))
    if "programme" not in m:
        m["programme"] = infer_programme(rel_path)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lakes_dir", nargs="?", default=".")
    ap.add_argument("--out", default="LAKEGUIDE.md")
    ap.add_argument("--json", default="lakeguide.json")
    ap.add_argument("--head", type=int, default=5)
    ap.add_argument("--max-line-chars", type=int, default=240)
    ap.add_argument("--meta", default=None)
    ap.add_argument("--no-recursive", action="store_true", help="Scan top-level directory only")
    ap.add_argument("--exclude", action="append", default=[], help="Extra directory names to skip")
    a = ap.parse_args()

    meta = dict(DEFAULT_META)
    if a.meta and os.path.exists(a.meta):
        with open(a.meta, "r", encoding="utf-8") as f:
            meta.update({k.lower(): v for k, v in json.load(f).items()})

    skip_dirs = set(SKIP_DIRS) | set(a.exclude)
    root_abs = os.path.abspath(a.lakes_dir)
    files = discover_files(root_abs, recursive=not a.no_recursive, skip_dirs=skip_dirs)

    index = []
    sha_map = defaultdict(list)
    for path in files:
        rel_path = os.path.relpath(path, root_abs).replace("\\", "/")
        ext = os.path.splitext(path)[1].lower()
        m = meta_for(path, rel_path, meta)
        redact = bool(m.get("firewall"))

        sha, total_lines, size_bytes = sha256_and_lines(path)
        data_rows = max(total_lines - (1 if ext == ".csv" else 0), 0)
        fields, rows, nested_fields, sample_tags = (
            profile_csv(path, a.head, redact_head=redact)
            if ext == ".csv"
            else profile_jsonl(path, a.head, redact_head=redact)
        )

        exp = m.get("expected_sha")
        verdict = "n/a" if not exp else ("MATCH" if exp == sha else "MISMATCH")
        sha_map[sha].append(rel_path)

        index.append({
            "rel_path": rel_path,
            "file": os.path.basename(path),
            "format": ext.lstrip("."),
            "size_bytes": size_bytes,
            "rows": data_rows,
            "fields": fields,
            "nested_fields": nested_fields,
            "sample_tags": sample_tags,
            "sha256": sha,
            "sha_check": verdict,
            "head_redacted": redact,
            "meta": m,
            "head": rows,
        })

    duplicates = {sha: paths for sha, paths in sha_map.items() if len(paths) > 1}

    os.makedirs(os.path.dirname(os.path.abspath(a.json)), exist_ok=True)
    with open(a.json, "w", encoding="utf-8") as f:
        json.dump(
            {"root": root_abs, "lake_count": len(index), "duplicate_shas": duplicates, "lakes": index},
            f,
            indent=2,
            default=str,
        )
    json_sha, _, _ = sha256_and_lines(a.json)

    L = [
        "# LAKEGUIDE - Data Lake Index",
        "",
        f"_Auto-generated by `make_lakeguide.py` from `{root_abs}` ({len(index)} lakes)._",
        f"_Machine copy `{a.json}` (SHA-256 `{json_sha[:16]}...`). Read-only on lakes; "
        "SHA checked against sealed hashes where known._",
        "",
        "> **Firewalls:** Lakes marked SEALED/PROTECTED are hashed and counted, but their "
        "data rows are **redacted** so nothing is read ahead of the DOI lock. Old-programme "
        "(16/pi) lakes are tagged and stay firewalled from current-programme work.",
        "",
    ]

    if duplicates:
        L += [f"## Duplicate SHA-256 Groups ({len(duplicates)})", ""]
        for sha, paths in sorted(duplicates.items(), key=lambda kv: kv[1][0]):
            L.append(f"- `{sha[:16]}...` ({len(paths)} copies): " + ", ".join(f"`{p}`" for p in paths))
        L += ["", "---", ""]
    else:
        L += ["---", ""]

    for e in index:
        m = e["meta"]
        L.append(f"## `{e['rel_path']}`")
        if m.get("programme"):
            L.append(f"- **Programme:** {m['programme']}")
        if m.get("role"):
            L.append(f"- **Role:** {m['role']}")
        if m.get("firewall"):
            L.append(f"- **FIREWALL:** {m['firewall']}")
        if m.get("features_target"):
            L.append(f"- **Features -> target:** {m['features_target']}")
        if m.get("class"):
            L.append(f"- **Acquisition class:** {m['class']}")
        if m.get("ledger_ids"):
            L.append(f"- **Claim Ledger IDs:** {', '.join(f'`{x}`' for x in m['ledger_ids'])}")
        if e["sample_tags"]:
            tags_str = ", ".join(f"{k}=`{v}`" for k, v in e["sample_tags"].items())
            L.append(f"- **Detected tags:** {tags_str}")
        L.append(f"- **Format / rows / size:** {e['format']}, {e['rows']:,} data rows, {fmt_size(e['size_bytes'])}")
        L.append(f"- **SHA-256:** `{e['sha256']}`  (sealed-hash check: **{e['sha_check']}**)")
        L.append(f"- **Fields ({len(e['fields'])}):** {', '.join(map(str, e['fields'])) or '(none detected)'}")
        for container, subkeys in e["nested_fields"].items():
            L.append(f"- **Nested `{container}` ({len(subkeys)}):** {', '.join(map(str, subkeys))}")
        if e["head_redacted"]:
            L += ["", "_Head rows redacted (firewalled lake)._", ""]
        else:
            L += ["", "```", *[clip(r, a.max_line_chars) for r in e["head"]], "```", ""]

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("\n".join(L))

    n_mismatch = sum(1 for e in index if e["sha_check"] == "MISMATCH")
    print(f"Wrote {a.out} and {a.json}: {len(index)} lakes, {len(duplicates)} duplicate SHA group(s), {n_mismatch} SHA mismatch(es).")
    print(f"lakeguide.json SHA-256: {json_sha}")


if __name__ == "__main__":
    main()