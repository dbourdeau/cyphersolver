#!/usr/bin/env python3
"""Decode cipher.txt with key.tsv and check against decrypt.txt."""
import pathlib
import sys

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


def enciphered(ch):
    return ch in KEY or ch == "?"


def value(ch):
    return KEY.get(ch, "?")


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
    tot_tok = 0
    dec_tok = 0
    out_lines = ["# Mechanical sign-by-sign decryption of cipher.txt using key.tsv (56 cipher words)."]
    for ref, toks in lines():
        dec = "".join(value(t) if t != "/" else " " for t in toks)
        for t in toks:
            if t != "/":
                tot_tok += 1
                if t in KEY:
                    dec_tok += 1
        out_lines.append(f"{ref}\t{dec}")
        print(f"{ref}\t{dec}")
    print(f"Total decoded cipher signs: {dec_tok}/{tot_tok}")
    if "--check" in sys.argv:
        expected = "\n".join(out_lines) + "\n"
        actual = (H / "decrypt.txt").read_text(encoding="utf-8")
        if actual != expected:
            print("ERROR: decrypt.txt differs from mechanical key.tsv output", file=sys.stderr)
            sys.exit(1)
        print("CHECK OK: decrypt.txt matches mechanical key.tsv output byte-for-byte.")
