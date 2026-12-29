#!/usr/bin/env python3
"""Mechanical decoder for usmikh1953 (ЦДВР acdvr-10-0-002 + acdvr-10-0-003; avr.org.ua 11129 + 11130).

Applies key.tsv verbatim to transcription_11129.txt and transcription_11130.txt without editorial emendation.
Run with --check to verify that decryption_11129.txt and decryption_11130.txt match mechanical output verbatim.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

DOCS = [
    ("transcription_11129.txt", "decryption_11129.txt", "avr.org.ua record 11129 (ЦДВР acdvr-10-0-002, June-July 1953)"),
    ("transcription_11130.txt", "decryption_11130.txt", "avr.org.ua record 11130 (ЦДВР acdvr-10-0-003, August 1953)"),
]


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


def decode_doc(tr_name, label, key):
    out = [
        f"# Mechanical decryption of usmikh1953 — {label}",
        f"# Produced verbatim by decode.py from {tr_name} + key.tsv (open signs shown as [line/col]).",
        "",
    ]
    total = 0
    valued = 0
    with open(os.path.join(HERE, tr_name), encoding="utf-8") as fh:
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
            out.append(f"{sid}\t{pg}\t{''.join(dec)}")
    out.append("")
    out.append(f"# Total: {total} fraction tokens, {valued} valued ({valued/total:.2%}), {total - valued} open.")
    return "\n".join(out) + "\n"


def main():
    key = load_key()
    check_mode = "--check" in sys.argv
    for tr_name, dec_name, label in DOCS:
        rendered = decode_doc(tr_name, label, key)
        dec_path = os.path.join(HERE, dec_name)
        if check_mode:
            with open(dec_path, encoding="utf-8") as fh:
                existing = fh.read()
            if existing != rendered:
                sys.exit(f"MISMATCH: {dec_name} differs from decode.py output")
            print(f"OK: {dec_name} matches decode.py verbatim.")
        else:
            with open(dec_path, "w", encoding="utf-8") as fh:
                fh.write(rendered)
            print(f"Wrote {dec_path}")


if __name__ == "__main__":
    main()
