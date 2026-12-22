#!/usr/bin/env python3
"""Deterministic replay for targets/kassel1719 (Riksarkivet K 238 / A0073642, June 1719).

Replays two strictly separated key layers across all 5 bare June 1719 dispatches
(L42 Stanhope, L43 Carl 29 Jun, L41 Peace Propositions, L44 Carl P.S. 1mum,
L46 Carl Weissenstein; 2,226 numeric cipher tokens across 13 adjudicated pages):
  1. key_june1719_dg.tsv (96 entries): extracted strictly from the 4 glossed June 1719
     pages (119, 151-153) with zero peeking at L41-L44, L46 or any clear copy.
  2. key_june1719.tsv (171 entries): adds 75 purely alphabetical-monotonicity + blind
     context deductions (still zero peeking at any separate clear copy).
"""

from __future__ import annotations

import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TR_PATH = HERE / "transcription_june1719.txt"
KEY_DG = HERE / "key_june1719_dg.tsv"
KEY_ALL = HERE / "key_june1719.tsv"
OUT_DG = HERE / "decryption_june1719_dg.txt"
OUT_ALL = HERE / "decryption_june1719.txt"


def load_key(path: pathlib.Path) -> dict[str, str]:
    out: dict[str, str] = {}
    with path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            out[row["code"]] = row["value"]
    return out


def parse_transcription(path: pathlib.Path):
    sections = []
    cur_header = None
    cur_lines = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        if raw.startswith("== ") and raw.endswith(" =="):
            if cur_header is not None:
                sections.append((cur_header, cur_lines))
            cur_header = raw[3:-3].strip()
            cur_lines = []
            continue
        lid, body = raw.split("\t", 1)
        items = []
        pos = 0
        for cm in re.finditer(r"⟨([^⟩]*)⟩", body):
            pre = body[pos : cm.start()].strip()
            if pre:
                for tok in pre.split():
                    items.append((False, tok))
            items.append((True, cm.group(1)))
            pos = cm.end()
        tail = body[pos:].strip()
        if tail:
            for tok in tail.split():
                items.append((False, tok))
        cur_lines.append((lid, items))
    if cur_header is not None:
        sections.append((cur_header, cur_lines))
    return sections


def replay(sections, key: dict[str, str]):
    out_lines = []
    stats = {}
    tot_all = 0
    known_all = 0
    distinct = set()

    for header, lines in sections:
        code_id = header.split(":")[0].strip()
        k_sec = 0
        t_sec = 0
        out_lines.append(f"== {header} ==")
        for lid, items in lines:
            parts = []
            buf = []

            def flush():
                if buf:
                    parts.append("".join(buf))
                    buf.clear()

            for is_clear, tok in items:
                if is_clear:
                    flush()
                    parts.append(f"⟨{tok}⟩")
                    continue
                clean = tok.rstrip("?")
                if not clean.isdigit():
                    buf.append(f"[{tok}]")
                    continue
                t_sec += 1
                tot_all += 1
                distinct.add(clean)
                val = key.get(clean)
                if val is not None:
                    k_sec += 1
                    known_all += 1
                    buf.append(val)
                else:
                    buf.append(f"[{tok}]")
            flush()
            out_lines.append(f"{lid}\t" + " ".join(parts))
        out_lines.append("")
        stats[code_id] = (k_sec, t_sec)
    return {
        "text": "\n".join(out_lines),
        "stats": stats,
        "known": known_all,
        "total": tot_all,
        "distinct": len(distinct),
    }


def main() -> int:
    write_mode = "--write" in sys.argv[1:]
    sections = parse_transcription(TR_PATH)
    k_dg = load_key(KEY_DG)
    k_all = load_key(KEY_ALL)

    r_dg = replay(sections, k_dg)
    r_all = replay(sections, k_all)

    print(
        f"Dg-only baseline ({len(k_dg)} entries): {r_dg['known']}/{r_dg['total']} "
        f"({r_dg['known']/r_dg['total']*100:.2f}%) | distinct={r_dg['distinct']}"
    )
    for sid, (k, t) in r_dg["stats"].items():
        print(f"  {sid}: {k}/{t} ({k/t*100:.2f}%)")

    print(
        f"Complete blind key ({len(k_all)} entries): {r_all['known']}/{r_all['total']} "
        f"({r_all['known']/r_all['total']*100:.2f}%)"
    )
    for sid, (k, t) in r_all["stats"].items():
        print(f"  {sid}: {k}/{t} ({k/t*100:.2f}%)")

    if write_mode:
        OUT_DG.write_text(r_dg["text"], encoding="utf-8")
        OUT_ALL.write_text(r_all["text"], encoding="utf-8")
        print("Wrote decryption_june1719_dg.txt and decryption_june1719.txt.")
    else:
        assert OUT_DG.read_text(encoding="utf-8") == r_dg["text"], "decryption_june1719_dg.txt drift!"
        assert OUT_ALL.read_text(encoding="utf-8") == r_all["text"], "decryption_june1719.txt drift!"
        print("Replay matches decryption_june1719_dg.txt and decryption_june1719.txt byte-for-byte.")

    assert r_all["total"] == 2231, f"unexpected total {r_all['total']}"
    assert r_dg["known"] / r_dg["total"] >= 0.85, "Dg-only baseline below 85%"
    assert r_all["known"] / r_all["total"] >= 0.97, "Complete key below 97%"
    print("OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
