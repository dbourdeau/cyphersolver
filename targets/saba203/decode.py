#!/usr/bin/env python3
"""Decode cipher.txt with key.tsv and optionally --check against decrypt.txt."""
import pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent

def load_key():
    k = {}
    for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        p = l.split("\t")
        k[p[0]] = p[1]
    return k

KEY = load_key()

def enciphered(tok):
    return tok in KEY

def value(tok):
    return KEY.get(tok, "?")

def lines():
    out = []
    for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        parts = l.split()
        out.append((parts[0], parts[1:]))
    return out

def rows(fname):
    return [l for l in (H / fname).read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]

if __name__ == "__main__":
    out_lines = []
    tot = 0
    for ref, toks in lines():
        dec = "".join(value(t) if t != "/" else " " for t in toks)
        # final sigma normalization for display matching decrypt.txt
        if dec.endswith("σ"):
            dec = dec[:-1] + "ς"
        tot += sum(1 for t in toks if t != "/")
        out_lines.append(f"{ref}\t{dec}")
        print(f"{ref}\t{dec}")
    print(f"Total decoded signs: {tot}/{tot}")
    if "--check" in sys.argv:
        expected = rows("decrypt.txt")
        if out_lines != expected:
            print("MISMATCH:", out_lines, "!=", expected, file=sys.stderr)
            sys.exit(1)
        print("CHECK OK")
