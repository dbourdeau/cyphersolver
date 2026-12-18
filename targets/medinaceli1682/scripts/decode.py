#!/usr/bin/env python3
"""Deterministic decoder for medinaceli-1682 ciphertexts."""

import argparse
import csv
import re
from collections import Counter
from pathlib import Path


SKIP_TOKENS = {".", ",", "[clipped]", "[gutter]", "[left-edge]", "[?]"}


def load_table(path: Path, mode: str = "full"):
    table = {}
    meta = {}
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            val = row["value"].strip()
            status = row["status"].strip()
            cls = row["class"].strip()
            if val == "?" or status == "unresolved":
                continue
            if mode == "recurring" and status != "recurring":
                continue
            table[sign] = val
            meta[sign] = (cls, status)
    return table, meta


def normalize_token(tok: str) -> str:
    # For candidate readings A|B, use the primary (first) reading
    if "|" in tok:
        tok = tok.split("|", 1)[0]
    if tok.endswith("?") and len(tok) > 1:
        tok = tok[:-1]
    return tok


def decode_file(table, meta, cipher_path: Path, show_nulls: bool = False):
    total = 0
    assigned = 0
    nulls = 0
    unknown_counts = Counter()
    lines_out = []

    for raw in cipher_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not re.match(r"^\d{3}[RL] L\d+:", line):
            continue
        prefix, body = line.split(":", 1)
        # Preserve inline clear markers in readable output, strip from token count
        body_clean = re.sub(r"<del:[^>]*>", "", body)
        # Tokenize keeping {clear: ...} blocks intact
        parts = re.findall(r"\{clear:[^}]*\}|\S+", body_clean)
        decoded_parts = []
        for p in parts:
            if p.startswith("{clear:"):
                decoded_parts.append(p)
                continue
            if p in SKIP_TOKENS:
                if p in (".", ","):
                    decoded_parts.append(p)
                else:
                    decoded_parts.append(p)
                continue
            total += 1
            norm = normalize_token(p)
            if norm in table:
                assigned += 1
                val = table[norm]
                cls, status = meta[norm]
                if cls == "null":
                    nulls += 1
                    if show_nulls:
                        decoded_parts.append(f"(null:{norm})")
                else:
                    suffix = "*" if status == "single" else ""
                    decoded_parts.append(f"{val}{suffix}")
            else:
                unknown_counts[norm] += 1
                decoded_parts.append(f"[{p}]")
        lines_out.append(f"{prefix}: " + " ".join(decoded_parts))

    cov = (100.0 * assigned / total) if total else 0.0
    non_null = assigned - nulls
    return {
        "lines": lines_out,
        "total": total,
        "assigned": assigned,
        "nulls": nulls,
        "non_null": non_null,
        "coverage": cov,
        "unknown": unknown_counts,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--table", required=True, type=Path)
    ap.add_argument("--input", required=True, type=Path)
    ap.add_argument("--mode", choices=["full", "recurring"], default="full")
    ap.add_argument("--show-nulls", action="store_true")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    table, meta = load_table(args.table, args.mode)
    res = decode_file(table, meta, args.input, show_nulls=args.show_nulls)

    header = (
        f"# Decoded {args.input.name} using {args.table.name} (mode={args.mode})\n"
        f"# Tokens: {res['assigned']}/{res['total']} assigned ({res['coverage']:.2f}%), "
        f"nulls={res['nulls']}, non-null={res['non_null']}, "
        f"unknown_tokens={res['total'] - res['assigned']} ({len(res['unknown'])} unique)\n"
        f"# Note: `*` marks singleton (1x training) values; `[SIGN]` marks unknown/unresolved signs.\n"
    )
    unknown_str = (
        "# Unknown signs: "
        + ", ".join(f"{k}({v})" for k, v in res["unknown"].most_common())
        + "\n"
    )
    output_text = header + unknown_str + "\n" + "\n".join(res["lines"]) + "\n"

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output_text, encoding="utf-8")
    print(output_text)


if __name__ == "__main__":
    main()
