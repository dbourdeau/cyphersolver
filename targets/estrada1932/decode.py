#!/usr/bin/env python3
"""Decode Genaro Estrada's 2 April 1932 Madrid radiogram (UNM fapecft 8336 p. 27, catalogue 11829).

Usage:
    python3 decode.py           # print decoded groups and stream
    python3 decode.py --write   # write decryption.txt
    python3 decode.py --check   # verify decryption.txt and token counts
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIGRAPHS = ("IE", "II", "IN")


def load_key():
    lines = [l for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    return {r["cipher"].strip(): r["plain"].strip() for r in csv.DictReader(lines, delimiter="\t")}


def load_groups():
    groups = []
    for l in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        groups.extend(s.split())
    return groups


def tokenize(group: str):
    toks = []
    i = 0
    while i < len(group):
        if i + 1 < len(group) and group[i : i + 2] in DIGRAPHS:
            toks.append(group[i : i + 2])
            i += 2
        else:
            toks.append(group[i])
            i += 1
    return toks


def decode_all():
    key = load_key()
    groups = load_groups()
    per_group = []
    stream = []
    for g in groups:
        toks = tokenize(g)
        assert len(toks) == 5, f"Group {g} tokenized to {len(toks)} units: {toks}"
        dec = "".join(key[t] for t in toks)
        per_group.append((g, toks, dec))
        stream.append(dec)
    return per_group, "".join(stream)


def format_decryption(per_group, stream):
    lines = [
        "# estrada1932 (UNM fapecft 8336 PDF p. 27, catalogue 11829): mechanical decode via key.tsv",
        f"# 17 groups (90 raw letters -> 85 cipher tokens, 5 per group; 24 distinct tokens)",
        "# Note: group 3 DCVOP decodes OSUBL under strict O=B (slip for W=P in SUPLICALE).",
        "",
    ]
    for g, toks, dec in per_group:
        lines.append(f"# {g:6s}  {' '.join(f'{t:2s}' for t in toks)}  ->  {dec}")
    lines.append("")
    lines.append(stream)
    return "\n".join(lines) + "\n"


def main():
    per_group, stream = decode_all()
    out = format_decryption(per_group, stream)
    dec_path = HERE / "decryption.txt"
    if "--write" in sys.argv:
        dec_path.write_text(out, encoding="utf-8")
    elif "--check" in sys.argv:
        cur = dec_path.read_text(encoding="utf-8")
        if cur != out:
            sys.exit("MISMATCH in decryption.txt")
        print(f"OK estrada1932: {len(per_group)} groups, {len(stream)} plaintext letters")
        print("  stream:", stream)
    else:
        print(out)


if __name__ == "__main__":
    main()
