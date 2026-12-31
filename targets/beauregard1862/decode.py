#!/usr/bin/env python3
"""Decode Beauregard's 10 December 1862 Charleston monoalphabetic cipher (beauregard1862).

Applies key.tsv mechanically to transcription/charleston-1862-12-10.txt and verifies
decryption/charleston-1862-12-10.txt.

Run from repository root or target folder:
    python3 targets/beauregard1862/decode.py --check
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DOC_ID = "charleston-1862-12-10"


def load_key():
    mp = {}
    with (HERE / "key.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            mp[row["cipher"].strip().lower()] = row["plain"].strip().lower()
    return mp


def load_groups():
    groups = []
    for raw in (HERE / "transcription" / f"{DOC_ID}.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        groups.extend(s.split())
    return groups


def decrypt_groups(groups, mp):
    out = []
    for g in groups:
        pairs = []
        pt = []
        for ch in g.lower():
            if "a" <= ch <= "z":
                val = mp.get(ch)
                pairs.append((ch, val))
                pt.append(val if val else "?")
        out.append((g, "".join(pt), pairs))
    return out


def render_decryption(groups, mp):
    dec = decrypt_groups(groups, mp)
    lines = [
        "# Mechanical decode of charleston-1862-12-10 using key.tsv (Beauregard 10 Dec 1862 monoalphabetic substitution)",
        "# Format: group_id  cipher_group  mechanical_plaintext",
    ]
    for i, (g, pt, _) in enumerate(dec, 1):
        lines.append(f"G{i:02d}\t{g}\t{pt}")
    lines.append("")
    lines.append("MECHANICAL: " + " ".join(pt for _, pt, _ in dec))
    return "\n".join(lines) + "\n"


def main():
    mp = load_key()
    groups = load_groups()
    rendered = render_decryption(groups, mp)
    out_path = HERE / "decryption" / f"{DOC_ID}.txt"
    if "--write" in sys.argv:
        out_path.write_text(rendered, encoding="utf-8")
        print(f"Wrote {out_path}")
        return 0
    if "--check" in sys.argv:
        if not out_path.exists():
            print(f"FAIL: missing {out_path}", file=sys.stderr)
            return 1
        cur = out_path.read_text(encoding="utf-8")
        if cur != rendered:
            print("FAIL: decryption/charleston-1862-12-10.txt out of date", file=sys.stderr)
            return 1
        total_letters = sum(len(g) for g in groups)
        print(f"PASS: {len(groups)} cipher groups, {total_letters} ink letters, {len(mp)} mapped signs")
        return 0
    print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
