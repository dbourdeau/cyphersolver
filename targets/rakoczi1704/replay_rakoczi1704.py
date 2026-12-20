#!/usr/bin/env python3
"""Replay the T.Rak.100 decode of Catalogue 10708 (Láng C.Rah.02, Rákóczi 25 Apr 1704).

License: MIT (may be published under the dbourdeau/cyphersolver repository MIT License).
Zero third-party dependencies; standard library Python 3 only.
"""
from __future__ import annotations

import argparse
import csv
import json
import pathlib
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent


def load_table(path: pathlib.Path) -> dict[str, tuple[str, str]]:
    table: dict[str, tuple[str, str]] = {}
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            table[row["glyph_id"]] = (row["value"], row["description"])
    return table


def load_slots(path: pathlib.Path) -> list[dict]:
    slots: list[dict] = []
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            slots.append({
                "line": int(row["line"]),
                "pos": int(row["pos"]),
                "glyph_id": row["glyph_id"],
                "trak100_val": row["trak100_val"] or None,
                "certain": row["certain"].lower() == "true",
                "note": row["note"],
            })
    return slots


def replay(slots: list[dict], table: dict[str, tuple[str, str]]) -> dict:
    lines: dict[int, list[str]] = {1: [], 2: [], 3: []}
    strict_seq: list[tuple[str, str]] = []
    unamb_counts: Counter[str] = Counter()
    flag_counts: Counter[str] = Counter()
    line_counts: Counter[int] = Counter()
    flagged_slots: list[dict] = []

    for s in slots:
        ln = s["line"]
        gid = s["glyph_id"]
        cert = s["certain"]
        line_counts[ln] += 1
        if gid in table:
            val = table[gid][0]
            # Assert consistency with stored column if present
            if s["trak100_val"] is not None and s["trak100_val"] != val:
                raise ValueError(f"L{ln}.{s['pos']:02d} value mismatch: {s['trak100_val']} != {val}")
            if cert:
                lines[ln].append(val)
                strict_seq.append((gid, val))
                unamb_counts[gid] += 1
            else:
                lines[ln].append(f"[{val}?]")
                flag_counts[gid] += 1
                flagged_slots.append(s)
        else:
            lines[ln].append("[?]")
            flagged_slots.append(s)

    # Exact forward round-trip check on all unambiguous attested slots
    inv = {v[0]: k for k, v in table.items()}
    reenc_ok = sum(1 for gid, val in strict_seq if inv[val] == gid)

    multi = sorted(table[g][0] for g, c in unamb_counts.items() if c >= 2)
    singletons = sorted(table[g][0] for g, c in unamb_counts.items() if c == 1)
    return {
        "total_slots": len(slots),
        "line_counts": {f"L{k}": line_counts[k] for k in (1, 2, 3)},
        "unambiguous_attested": len(strict_seq),
        "unique_trak100_attested": len(unamb_counts),
        "trak100_table_size": len(table),
        "repeated_ge2": multi,
        "singletons": singletons,
        "roundtrip_exact": reenc_ok,
        "roundtrip_total": len(strict_seq),
        "raw_lines": {str(k): "".join(lines[k]) for k in (1, 2, 3)},
        "flagged_slots": [
            {
                "slot": f"L{s['line']}.{s['pos']:02d}",
                "glyph_id": s["glyph_id"],
                "tentative_val": s["trak100_val"],
                "note": s["note"],
            }
            for s in flagged_slots
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Replay T.Rak.100 decode of Catalogue 10708.")
    ap.add_argument("--table", type=pathlib.Path, default=HERE / "trak100_table.tsv")
    ap.add_argument("--slots", type=pathlib.Path, default=HERE / "transcription.tsv")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    table = load_table(args.table)
    slots = load_slots(args.slots)
    out = replay(slots, table)

    if args.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0

    print("=== RAW MECHANICAL DECODE (T.Rak.100, Catalogue 10708) ===")
    for k in ("1", "2", "3"):
        print(f"  L{k}: {out['raw_lines'][k]}")
    print(f"\nTotal slots: {out['total_slots']} {out['line_counts']}")
    print(f"Unambiguous T.Rak.100-attested slots: {out['unambiguous_attested']}/{out['total_slots']}")
    print(
        f"Active attested signs: {out['unique_trak100_attested']}/{out['trak100_table_size']} "
        f"({len(out['repeated_ge2'])} >=2x: {','.join(out['repeated_ge2'])}; "
        f"{len(out['singletons'])} singletons: {','.join(out['singletons'])})"
    )
    print(f"Round-trip re-encryption check: {out['roundtrip_exact']}/{out['roundtrip_total']}")
    print(f"\nFlagged slots ({len(out['flagged_slots'])}):")
    for fs in out["flagged_slots"]:
        tv = f" [tentative: {fs['tentative_val']}?]" if fs["tentative_val"] else ""
        print(f"  {fs['slot']} {fs['glyph_id']}{tv} -- {fs['note']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
