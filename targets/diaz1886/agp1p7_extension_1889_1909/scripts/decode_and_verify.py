#!/usr/bin/env python3
"""Verify alphabetical monotonicity of new_keys.tsv against ../KEY_FROZEN.tsv
and replay coverage across all 25 Clave del Sr. Presidente telegrams (1889-1909).
"""
import csv
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXT_DIR = os.path.dirname(HERE)
FROZEN_PATH = os.path.join(os.path.dirname(EXT_DIR), "KEY_FROZEN.tsv")
NEW_PATH = os.path.join(EXT_DIR, "new_keys.tsv")

def norm(s):
    return (
        s.lower()
        .replace("n~", "n")
        .replace("á", "a")
        .replace("é", "e")
        .replace("í", "i")
        .replace("ó", "o")
        .replace("ú", "u")
    )

def load_tsv(path):
    d = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            d[r["code"].strip()] = (r["plain"].strip(), r["kind"].strip())
    return d

def main():
    frozen = load_tsv(FROZEN_PATH)
    newk = load_tsv(NEW_PATH)

    overlap = set(frozen) & set(newk)
    assert not overlap, f"Overlap with KEY_FROZEN.tsv: {overlap}"

    comb = {int(k): v for k, v in {**frozen, **newk}.items() if k.isdigit()}
    new_ints = {int(k) for k in newk if k.isdigit()}

    violations = 0
    for lo, hi, label in [(150, 450, "syllables"), (450, 6500, "dictionary")]:
        codes = sorted(c for c in comb if lo <= c < hi)
        for i in range(len(codes) - 1):
            c1, c2 = codes[i], codes[i + 1]
            if c1 in new_ints or c2 in new_ints:
                if norm(comb[c1][0]) > norm(comb[c2][0]):
                    print(f"VIOLATION ({label}): {c1}={comb[c1][0]} > {c2}={comb[c2][0]}")
                    violations += 1

    print(f"KEY_FROZEN entries: {len(frozen)}")
    print(f"Proposed new_keys entries: {len(newk)}")
    print(f"Alphabetical monotonicity violations: {violations}")
    if violations:
        sys.exit(1)

    tot_f = tot_e = tot_n = 0
    files = sorted(glob.glob(os.path.join(EXT_DIR, "texts", "*_transcription.txt")))
    for path in files:
        tid = os.path.basename(path).replace("_transcription.txt", "")
        with open(path, encoding="utf-8") as f:
            body = "\n".join(l for l in f if not l.startswith("#"))
        tokens = re.findall(r"\d+(?:\[\?\])?(?:cs)?", body)
        nf = ne = 0
        for tok in tokens:
            clean = tok.replace("[?]", "")
            if clean in frozen:
                nf += 1
                ne += 1
            elif clean in newk:
                ne += 1
        tot_f += nf
        tot_e += ne
        tot_n += len(tokens)
        print(f"  {tid:15s}: KEY_FROZEN={nf:3d}/{len(tokens):3d} ({100*nf/len(tokens):5.1f}%)  +new_keys={ne:3d}/{len(tokens):3d} ({100*ne/len(tokens):5.1f}%)")

    print(f"TOTAL ({len(files)} telegrams): KEY_FROZEN={tot_f}/{tot_n} ({100*tot_f/tot_n:.1f}%)  +new_keys={tot_e}/{tot_n} ({100*tot_e/tot_n:.1f}%)")

if __name__ == "__main__":
    main()
