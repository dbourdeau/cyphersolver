#!/usr/bin/env python3
"""Standalone replay decoder for lilliecrona1657 (round of 14 Dec 2026; replay/decode.py, the blind baseline, is unchanged).
Applies targets/lilliecrona1657/key.tsv to targets/lilliecrona1657/transcription.txt
in run order (page|row labels from reading.txt).
Usage:
  python3 replay/decode_v3.py       # print decoded runs to stdout
  python3 replay/decode_v3.py --write  # regenerate replay/runs.txt
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def load_key(path):
    key = {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("code"):
            continue
        c, v = line.split("\t")
        key[int(c)] = v
    return key

def dec_tok(tok, key):
    t = tok.strip()
    if t == "m":
        return "m"  # literal cleartext 'm' in 089|20 chmielnici
    d = re.sub(r"[^0-9]", "", t)
    if not d:
        return "_"
    v = key.get(int(d))
    if v is None:
        return f"[{d}]"
    if v == "NULL":
        return ""
    return v

def main():
    key = load_key(os.path.join(ROOT, "key.tsv"))
    trans = [l.strip().split() for l in open(os.path.join(ROOT, "transcription.txt"), encoding="utf-8") if l.strip()]
    rd_meta = [l.rstrip("\n").split("|")[:2] for l in open(os.path.join(ROOT, "reading.txt"), encoding="utf-8") if l.strip() and not l.startswith("#")]
    assert len(trans) == len(rd_meta), (len(trans), len(rd_meta))

    out_runs = []
    for (p, r), toks in zip(rd_meta, trans):
        s = "".join(dec_tok(t, key) for t in toks)
        out_runs.append((p, r, len(toks), s))

    if "--write" in sys.argv:
        with open(os.path.join(HERE, "runs.txt"), "w", encoding="utf-8") as f:
            for p, r, _, s in out_runs:
                f.write(f"{p}|{r}|{s}\n")
        print(f"Wrote {len(out_runs)} runs to replay/runs.txt")
    else:
        for p, r, n, s in out_runs:
            print(f"{p} r{r} n={n}")
            print(f"  D: {s}")

if __name__ == "__main__":
    main()
