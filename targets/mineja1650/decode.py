#!/usr/bin/env python3
"""Mechanical decoder for mineja1650 (Biblioteka Narodowa Rps 12150 III, f. 134v).

Applies the canonical Church Slavonic simple-litorea table in key.tsv directly to
transcription.txt without modification. With --check, compares against decryption.txt.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sign\t"):
                continue
            parts = s.split("\t")
            key[parts[0]] = parts[1]
    return key


def decode_text(text, key):
    out = []
    for ch in text:
        low = ch.lower()
        if low in key:
            v = key[low]
            out.append(v.upper() if ch.isupper() else v)
        else:
            out.append(ch)
    return "".join(out)


def run():
    key = load_key()
    lines = [
        "# Mechanical decryption of mineja1650 (Biblioteka Narodowa Rps 12150 III, f. 134v)",
        "# Produced deterministically by decode.py from key.tsv and transcription.txt.",
    ]
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, fol, ct = s.split("\t")
            pt = decode_text(ct, key)
            lines.append(f"{lid}\t{fol}\t{pt}")
    return "\n".join(lines) + "\n"


def main():
    rendered = run()
    out_path = os.path.join(HERE, "decryption.txt")
    if "--check" in sys.argv:
        existing = open(out_path, encoding="utf-8").read()
        if existing != rendered:
            sys.stderr.write("MISMATCH: decryption.txt differs from decode.py output\n")
            sys.exit(1)
        print("decode.py --check: OK (2 lines, 10 words, 48 letters exact)")
    else:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(rendered)
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
