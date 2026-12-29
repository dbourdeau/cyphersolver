#!/usr/bin/env python3
"""Decode the Amgueddfa Cymru twelve-stave peithynen (PCW 576972, Frederic Evans Collection)."""
from collections import defaultdict
import csv
import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def load_key():
    key = {}
    with (HERE / "coelbren_hybrid.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            key[row["glyph"]] = row["value"]
    return key


def load_transcription():
    with (HERE / "transcription.tsv").open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def decode_lines():
    key = load_key()
    rows = load_transcription()
    by_face = defaultdict(lambda: defaultdict(list))
    meta = {}
    for r in rows:
        f = int(r["face_idx"])
        meta[f] = (r["photo_stave"], r["pip_mark"])
        by_face[f][int(r["word_idx"])].append(key[r["glyph"]])
    out = []
    for f in sorted(by_face):
        stave, pip = meta[f]
        words = ["".join(by_face[f][wi]) for wi in sorted(by_face[f])]
        out.append(f"Face {f:02d} ({stave}, pips={pip}): " + " ".join(words))
    return out, rows


def check():
    lines, rows = decode_lines()
    rendered = "\n".join(lines) + "\n"
    literal_path = HERE / "literal.txt"
    expected = literal_path.read_text(encoding="utf-8")
    if rendered != expected:
        raise SystemExit("FAIL: decoded output differs from literal.txt")
    words = sum(len(l.split(": ", 1)[1].split()) for l in lines)
    distinct = len({r["glyph"] for r in rows})
    doubtful = sum(1 for r in rows if "doubtful" in r["image_note"].lower())
    sha_t = hashlib.sha256((HERE / "transcription.tsv").read_bytes()).hexdigest()[:16]
    sha_l = hashlib.sha256(literal_path.read_bytes()).hexdigest()[:16]
    print(f"PASS: {len(lines)} faces, {words} entries, {len(rows)} glyphs ({distinct} distinct), {doubtful} image doubt")
    print(f"SHA256(transcription.tsv)={sha_t}...  SHA256(literal.txt)={sha_l}...")


def main():
    if "--check" in sys.argv:
        check()
    else:
        lines, _ = decode_lines()
        print("\n".join(lines))


if __name__ == "__main__":
    main()
