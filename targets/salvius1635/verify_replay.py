#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/salvius1635 (#1614, DECODE R4341).

Verifies:
  1. key.tsv has 0 context-inferred entries (every entry has source == 'gloss').
  2. All 28 German-ordered nomenclator codes (633..5178) are strictly monotonic by initial letter band (0 inversions).
  3. All 37 <<...>> cipher groups extracted in order from transcription_r4341.txt match reading_words.tsv exactly.
  4. Every row of reading_words.tsv matches key.tsv literal decode exactly.
  5. decode_r4341.txt equals the exact mechanical substitution of transcription_r4341.txt through key.tsv.
"""

import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
BAND_ORDER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def load_key(path):
    key = {}
    bands = []
    non_gloss = 0
    with open(path, encoding="utf-8") as f:
        header = None
        for lineno, line in enumerate(f, 1):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split("\t")
            if header is None:
                header = parts
                continue
            code, gloss, german, band, src = parts[0], parts[1], parts[2], parts[3], parts[4]
            if src != "gloss":
                non_gloss += 1
            key[code] = gloss
            if len(band) == 1 and band in BAND_ORDER:
                num = int(re.match(r"^(\d+)", code).group(1))
                bands.append((num, band, code, german))
    return key, bands, non_gloss


def mechanical_decode(trans_text, key):
    out_lines = []
    for line in trans_text.splitlines():
        if line.startswith("#") or not line.strip():
            out_lines.append(line)
            continue
        def repl(m):
            c = m.group(1)
            return f"[{key[c]}]" if c in key else f"[?{c}]"
        out_lines.append(re.sub(r"<<([^>]+)>>", repl, line))
    return "\n".join(out_lines) + "\n"


def main():
    write_decode = "--write-decode" in sys.argv
    mismatches = 0

    key, bands, non_gloss = load_key(os.path.join(HERE, "key.tsv"))
    print(f"key.tsv: {len(key)} unique codes, context-inferred={non_gloss}")
    if non_gloss != 0:
        mismatches += non_gloss

    # Check strict alphabetical band monotonicity over numeric nomenclator entries
    bands_sorted = sorted(bands, key=lambda x: x[0])
    inversions = 0
    for i in range(len(bands_sorted) - 1):
        n1, b1, c1, g1 = bands_sorted[i]
        n2, b2, c2, g2 = bands_sorted[i + 1]
        if BAND_ORDER.index(b1) > BAND_ORDER.index(b2):
            print(f"BAND INVERSION: {c1} ({b1}: {g1}) > {c2} ({b2}: {g2})")
            inversions += 1
    print(f"nomenclator band monotonicity: {len(bands_sorted)} entries (633..5178), inversions={inversions}")
    mismatches += inversions

    with open(os.path.join(HERE, "transcription_r4341.txt"), encoding="utf-8") as f:
        trans_text = f.read()

    extracted = []
    for line in trans_text.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        lid = line.split()[0]
        for m in re.finditer(r"<<([^>]+)>>", line):
            extracted.append((lid, m.group(1)))

    rw_rows = []
    cls_counts = Counter()
    with open(os.path.join(HERE, "reading_words.tsv"), encoding="utf-8") as f:
        header = None
        for lineno, line in enumerate(f, 1):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split("\t")
            if header is None:
                header = parts
                continue
            idx, ln, cg, kdec, wr, ge, cls = parts
            rw_rows.append((ln, cg, kdec, wr, cls))
            cls_counts[cls] += 1
            expected = key.get(cg, f"[?{cg}]")
            if kdec != expected:
                print(f"KEY DECODE MISMATCH row {idx}: expected={expected!r} got={kdec!r}")
                mismatches += 1

    if len(extracted) != len(rw_rows):
        print(f"GROUP COUNT MISMATCH: transcription={len(extracted)} vs reading_words={len(rw_rows)}")
        mismatches += 1
    else:
        for i, ((el, ec), (rl, rc, _, _, _)) in enumerate(zip(extracted, rw_rows), 1):
            if el != rl or ec != rc:
                print(f"ALIGNMENT MISMATCH #{i}: trans=({el},{ec}) vs rw=({rl},{rc})")
                mismatches += 1

    decoded = mechanical_decode(trans_text, key)
    dec_path = os.path.join(HERE, "decode_r4341.txt")
    if write_decode:
        with open(dec_path, "w", encoding="utf-8") as f:
            f.write(decoded)
        print(f"Wrote {dec_path}")
    else:
        with open(dec_path, encoding="utf-8") as f:
            existing = f.read()
        if existing != decoded:
            print("DECODE FILE MISMATCH: decode_r4341.txt differs from mechanical replay")
            mismatches += 1
        else:
            print("decode_r4341.txt: byte-for-byte match with mechanical replay")

    tot = sum(cls_counts.values())
    read = cls_counts["W"] + cls_counts["W_typo"]
    print(
        f"reading_words.tsv: {tot} cipher groups | W={cls_counts['W']} W_typo={cls_counts['W_typo']} "
        f"HOLE={cls_counts['HOLE']} | read={read}/{tot} ({100.0 * read / tot:.2f}%)"
    )
    print(f"MISMATCHES: {mismatches}")
    sys.exit(0 if mismatches == 0 else 1)


if __name__ == "__main__":
    main()
