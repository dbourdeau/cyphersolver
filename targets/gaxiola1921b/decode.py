#!/usr/bin/env python3
"""Decode the HIJODEPUTA 10-column block transposition telegrams (UNM fapecft 5825, nos. 2-4).

Usage:
    python3 decode.py           # print decoded blocks and combined transmissions
    python3 decode.py --write   # write decryption/*.txt
    python3 decode.py --check   # verify decryption/*.txt and transmission comparisons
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


def decode_hijodeputa(groups, order):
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


# For each message, combine tx1 and tx2 at the few single-character cable disagreements using the
# Galveston repeat-back slips (pp. 13-15) and the duplicate transmission. Positions are 0-based in the decoded stream.
DOCS = [
    (
        "no2_1921-04-02",
        "transcription/no2_tx1_p12.txt",
        "transcription/no2_tx2_p05.txt",
        "decryption/no2_1921-04-02.txt",
        2,
        # tx1 vs tx2 disagreements: pick tx1 at 12,13,22,38,110,178,181,326 (also confirmed by p.13 RYOCL), tx2 at 256,265,295
        {256: 2, 265: 2, 295: 2},
    ),
    (
        "no3_1921-04-02",
        "transcription/no3_tx1_p03.txt",
        "transcription/no3_tx2_p16.txt",
        "decryption/no3_1921-04-02.txt",
        0,
        # tx1 vs tx2 disagreements: pick tx2 at 49,178,203,280,327; tx1 at 35,345 (also confirmed by p.15 DPROU); 242-243 both corrupt (MS vs TI)
        {49: 2, 178: 2, 203: 2, 280: 2, 327: 2},
    ),
    (
        "no4_1921-04-02",
        "transcription/no4_tx1_p07.txt",
        "transcription/no4_tx2_p08.txt",
        "decryption/no4_1921-04-02.txt",
        2,
        # tx1 vs tx2 disagreements: pick tx1 at 34,62 (both confirmed by p.14 AAIOO/EODTE),130,140; tx2 at 97,174,179,185,189
        {97: 2, 174: 2, 179: 2, 185: 2, 189: 2},
    ),
]


def combine(s1: str, s2: str, pick_tx2: dict):
    out = []
    diffs = []
    for i, (a, b) in enumerate(zip(s1, s2)):
        if a == b:
            out.append(a)
        else:
            chosen = b if pick_tx2.get(i) == 2 else a
            out.append(chosen)
            diffs.append((i, a, b, chosen))
    return "".join(out), diffs


def format_decryption(doc_id, g1, g2, s1, s2, cons, diffs, pad_x):
    body = cons[:-pad_x] if pad_x else cons
    lines = [
        f"# {doc_id}: HIJODEPUTA 10-column block transposition (order 4 5 6 7 2 3 8 10 9 1)",
        f"# {len(g1)} groups ({len(g1)//10} blocks of 10x5 = {len(cons)} letters; {pad_x} trailing X padding; {len(diffs)} single-letter disagreements between tx1 and tx2)",
        f"# tx1: {s1}",
        f"# tx2: {s2}",
        "",
        body,
    ]
    return "\n".join(lines) + "\n"


def main():
    order = load_order()
    assert order == [4, 5, 6, 7, 2, 3, 8, 10, 9, 1], f"Unexpected order {order}"
    write_mode = "--write" in sys.argv
    check_mode = "--check" in sys.argv
    for doc_id, f1, f2, dec_rel, pad_x, pick_tx2 in DOCS:
        g1 = load_groups(HERE / f1)
        g2 = load_groups(HERE / f2)
        s1 = "".join(decode_hijodeputa(g1, order))
        s2 = "".join(decode_hijodeputa(g2, order))
        cons, diffs = combine(s1, s2, pick_tx2)
        out_text = format_decryption(doc_id, g1, g2, s1, s2, cons, diffs, pad_x)
        dec_path = HERE / dec_rel
        if write_mode:
            dec_path.parent.mkdir(parents=True, exist_ok=True)
            dec_path.write_text(out_text, encoding="utf-8")
        elif check_mode:
            cur = dec_path.read_text(encoding="utf-8")
            if cur != out_text:
                sys.exit(f"MISMATCH in {dec_rel}")
            print(f"OK {doc_id}: {len(g1)} groups, {len(diffs)} tx1/tx2 diffs, {len(cons) - pad_x} body letters (+ {pad_x} X pad)")
        else:
            print(out_text)


if __name__ == "__main__":
    main()
