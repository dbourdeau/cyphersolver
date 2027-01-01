#!/usr/bin/env python3
"""Mechanical decoder for chernec1953 (ЦДВР f. 10, acdvr-10-0-004.pdf; avr.org.ua 11128).

Applies key.tsv verbatim to transcription.txt without editorial emendation.
Run with --check to verify that decryption.txt matches mechanical output verbatim.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Four passages of the postscript, about a private relative: read, but not printed.
MASKED = {"C215", "C216", "C217", "C218"}


def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sign\t"):
                continue
            parts = s.split("\t")
            key[parts[0]] = None if parts[1] == "?" else parts[1]
    return key


def decode_doc(key):
    out = [
        "# Mechanical decryption of chernec1953 — avr.org.ua record 11128 (ЦДВР f. 10, acdvr-10-0-004.pdf, June 1953)",
        "# Produced verbatim by decode.py from transcription.txt + key.tsv (open signs shown as [line/col]).",
        "",
    ]
    total = 0
    valued = 0
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, pg, toks_s = s.split("\t")
            toks = toks_s.split()
            total += len(toks)
            dec = []
            for t in toks:
                v = key.get(t)
                if v is None:
                    dec.append(f"[{t}]")
                else:
                    valued += 1
                    dec.append(v)
            text = "(private, left out)" if sid in MASKED else "".join(dec)
            out.append(f"{sid}\t{pg}\t{text}")
    out.append("")
    out.append(f"# Total: {total} fraction tokens, {valued} valued ({valued/total:.2%}), {total - valued} open.")
    return "\n".join(out) + "\n"


def main():
    key = load_key()
    rendered = decode_doc(key)
    dec_path = os.path.join(HERE, "decryption.txt")
    if "--check" in sys.argv:
        with open(dec_path, encoding="utf-8") as fh:
            existing = fh.read()
        if existing != rendered:
            sys.exit("MISMATCH: decryption.txt differs from decode.py output")
        print("OK: decryption.txt matches decode.py verbatim.")
    else:
        with open(dec_path, "w", encoding="utf-8") as fh:
            fh.write(rendered)
        print(f"Wrote {dec_path}")


if __name__ == "__main__":
    main()
