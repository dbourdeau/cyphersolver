#!/usr/bin/env python3
"""Decode the CENTAURO 8-column block transposition telegrams (UNM fapecft 5824 and 5825).

Usage:
    python3 decode.py           # print decoded blocks and streams
    python3 decode.py --write   # write decryption/*.txt
    python3 decode.py --check   # verify decryption/*.txt and word counts
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_order():
    with open(HERE / "key.tsv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    return [int(r["cipher_group_in_block"]) for r in rows]


def load_groups(path: Path):
    groups = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("@"):
            continue
        groups.extend(s.split())
    return groups


def decode_centauro(groups, order):
    n = len(order)
    if len(groups) % n != 0:
        raise ValueError(f"Expected multiple of {n} groups, got {len(groups)}")
    blocks = []
    for start in range(0, len(groups), n):
        cols = groups[start : start + n]
        rows = []
        for r in range(5):
            rows.append("".join(cols[k - 1][r] if r < len(cols[k - 1]) else "?" for k in order))
        blocks.append("".join(rows))
    return blocks


DOCS = [
    ("vargas_1921-03-14", "transcription/vargas_1921-03-14.txt", "decryption/vargas_1921-03-14.txt", 1),
    ("gaxiola_no382_1921-03-21", "transcription/gaxiola_no382_1921-03-21.txt", "decryption/gaxiola_no382_1921-03-21.txt", 26),
    ("gaxiola_no1_1921-04-02", "transcription/gaxiola_no1_1921-04-02.txt", "decryption/gaxiola_no1_1921-04-02.txt", 0),
]


def format_decryption(doc_id, groups, blocks, pad_x):
    stream = "".join(blocks)
    body = stream[:-pad_x] if pad_x else stream
    lines = [
        f"# {doc_id}: CENTAURO block transposition (order 2 3 4 7 1 8 6 5)",
        f"# {len(groups)} groups ({len(blocks)} blocks of 8x5 = {len(stream)} letters; {pad_x} trailing X padding)",
        "",
    ]
    for i, blk in enumerate(blocks, 1):
        lines.append(f"# B{i:02d}  " + " ".join(blk[j : j + 8] for j in range(0, 40, 8)))
    lines.append("")
    lines.append(body)
    return "\n".join(lines) + "\n"


def main():
    order = load_order()
    assert order == [2, 3, 4, 7, 1, 8, 6, 5], f"Unexpected order {order}"
    write_mode = "--write" in sys.argv
    check_mode = "--check" in sys.argv
    for doc_id, tr_rel, dec_rel, pad_x in DOCS:
        groups = load_groups(HERE / tr_rel)
        blocks = decode_centauro(groups, order)
        out_text = format_decryption(doc_id, groups, blocks, pad_x)
        dec_path = HERE / dec_rel
        if write_mode:
            dec_path.parent.mkdir(parents=True, exist_ok=True)
            dec_path.write_text(out_text, encoding="utf-8")
        elif check_mode:
            cur = dec_path.read_text(encoding="utf-8")
            if cur != out_text:
                sys.exit(f"MISMATCH in {dec_rel}")
            print(f"OK {doc_id}: {len(groups)} groups, {len(''.join(blocks)) - pad_x} body letters (+ {pad_x} X pad)")
        else:
            print(out_text)


if __name__ == "__main__":
    main()
