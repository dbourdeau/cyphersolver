#!/usr/bin/env python3
"""Decode cipher.txt with key.tsv and check against decrypt.txt."""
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
    out_lines = []
    tot = 0
    read = 0
    for ref, toks in lines():
        dec = "".join(value(t) if t != "/" else " " for t in toks)
        for t in toks:
            if t != "/":
                tot += 1
                if value(t) != "?":
                    read += 1
        out_lines.append(f"{ref}\t{dec}")
    if "--check" in sys.argv:
        expected = rows("decrypt.txt")
        if out_lines != expected:
            print("MISMATCH between decode.py output and decrypt.txt", file=sys.stderr)
            for a, b in zip(out_lines, expected):
                if a != b:
                    print(f"  got:      {a}", file=sys.stderr)
                    print(f"  expected: {b}", file=sys.stderr)
            sys.exit(1)
        print(f"OK: decrypt.txt matches ({read}/{tot} tokens, {100.0*read/tot:.1f}%)")
    else:
        for ln in out_lines:
            print(ln)
        print(f"Total decoded tokens: {read}/{tot} ({100.0*read/tot:.1f}%)")
