#!/usr/bin/env python3
"""Deterministic decoder for DECODE R5490 (Cyphersolver #2637).

Applies key.tsv strictly to transcription.txt without any ad-hoc overrides or
post-hoc edits. Also optionally writes validation.tsv for Cyphersolver's
docs/_validate.py.

Usage:
    python3 decode.py key.tsv transcription.txt [decryption.txt] [--validation validation.tsv]
"""
import csv
import sys


def read_key(path):
    key = {}
    kinds = {}
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            sign = row["sign"].strip()
            key[sign] = row["value"].strip()
            kinds[sign] = row["kind"].strip()
    return key, kinds


def decode_line(rest, key, kinds, val_pairs=None):
    words = [w.strip() for w in rest.split("|")]
    out_words = []
    for w in words:
        if not w:
            continue
        if w.startswith("{") and w.endswith("}"):
            out_words.append(w)
            continue
        if w.startswith("[") and w.endswith("]"):
            out_words.append(w)
            continue
        toks = w.split()
        pieces = []
        for t in toks:
            if t in (".", ":"):
                pieces.append(t)
                continue
            if t.startswith("[") and t.endswith("]"):
                pieces.append("[..]")
                if val_pairs is not None:
                    val_pairs.append(("[hole]", "?"))
                continue
            if t not in key:
                raise KeyError(f"Unknown sign in transcription: {t!r}")
            v = key[t]
            k = kinds[t]
            if k == "nomenclator":
                pieces.append(f"[{v}]")
            elif v != "-":
                pieces.append(v)
            if val_pairs is not None:
                if k == "code":
                    val_pairs.append((t, "?"))
                elif k == "null" or v == "-":
                    val_pairs.append((t, "-"))
                else:
                    val_pairs.append((t, v))
        if pieces:
            out_words.append("".join(pieces))
    return " ".join(out_words)


def main(argv):
    args = list(argv)
    val_out = None
    if "--validation" in args:
        idx = args.index("--validation")
        val_out = args[idx + 1]
        del args[idx : idx + 2]

    if len(args) < 2:
        sys.exit("Usage: python3 decode.py key.tsv transcription.txt [decryption.txt] [--validation validation.tsv]")

    key_path, trans_path = args[0], args[1]
    out_path = args[2] if len(args) > 2 else None

    key, kinds = read_key(key_path)
    val_pairs = [] if val_out else None
    out_lines = []

    with open(trans_path, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            ln, rest = line.split(" ", 1)
            dec = decode_line(rest, key, kinds, val_pairs=val_pairs)
            out_lines.append(f"{ln} {dec}")

    text = "\n".join(out_lines) + "\n"
    if out_path:
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    else:
        sys.stdout.write(text)

    if val_out:
        with open(val_out, "w", encoding="utf-8", newline="\n") as f:
            f.write("# model: it-cinquecento\n")
            f.write("# source: transcription.txt with key.tsv (DECODE R5490 / Cyphersolver #2637; confirmed by R2663)\n")
            f.write("# note: clear text ({Cifre.}, {ut fertur}) and scribal deletions excluded; open code b-s. and paper burn [hole] marked ?; L25 nulls 5., 6. marked -\n")
            for tok, val in val_pairs:
                f.write(f"{tok}\t{val}\n")


if __name__ == "__main__":
    main(sys.argv[1:])
