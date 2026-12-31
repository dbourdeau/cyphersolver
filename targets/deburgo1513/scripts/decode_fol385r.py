#!/usr/bin/env python3
"""Mechanical decoder for HHStA RK Maximiliana 32-2-6 view 16 using key_fol385r.tsv.
Generates:
  - decryption_fol385r.txt
  - validation.tsv
Supports --check to verify decryption_fol385r.txt reproduces byte-identically.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY_FILE = os.path.join(HERE, "key_fol385r.tsv")
TX_FILE = os.path.join(HERE, "transcription", "32-2-6_view16_fol385r.txt")
OUT_DEC = os.path.join(HERE, "decryption_fol385r.txt")
OUT_VAL = os.path.join(HERE, "validation.tsv")


def load_key(path):
    k = {}
    with open(path, encoding="utf-8") as f:
        f.readline()
        for line in f:
            if not line.strip():
                continue
            p = line.rstrip("\n").split("\t")
            k[p[0]] = p[2].strip()
    return k


def decode_file(path, key):
    lines_out = []
    val_rows = []
    with open(path, encoding="utf-8") as f:
        for raw in f:
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            m = re.match(r"^([A-Za-z0-9_]+):?\s+(.*)$", s)
            if not m:
                continue
            lbl, rest = m.group(1), m.group(2)
            toks = re.findall(r"/[^/]+/|\?\([^)]+\)|~~|\S+", rest)
            row = [lbl + " "]
            for tok in toks:
                if tok in ("|", "."):
                    continue
                if tok.startswith("^"):
                    tok = tok[1:]
                if tok.startswith("/") and tok.endswith("/"):
                    row.append(" " + tok + " ")
                    val_rows.append(("# clear: " + tok, None))
                elif tok == "~~":
                    row.append("[~~]")
                    val_rows.append((tok, "?"))
                elif tok.startswith("?("):
                    row.append("[" + tok + "]")
                    val_rows.append((tok, "?"))
                elif tok in key:
                    v = key[tok]
                    if v == "-":
                        val_rows.append((tok, "-"))
                    else:
                        row.append(v)
                        val_rows.append((tok, v.lower().replace(" ", "")))
                else:
                    row.append("[UNK:" + tok + "]")
                    val_rows.append((tok, "?"))
            lines_out.append("".join(row).strip())
    return lines_out, val_rows


def main():
    key = load_key(KEY_FILE)
    lines_out, val_rows = decode_file(TX_FILE, key)
    out_txt = (
        "## 32-2-6_view16 (transcription/32-2-6_view16_fol385r.txt, mechanical output of key_fol385r.tsv)\n"
        + "\n".join(lines_out)
        + "\n"
    )
    if "--check" in sys.argv:
        cur = open(OUT_DEC, encoding="utf-8").read()
        assert cur == out_txt, "decryption_fol385r.txt mismatch!"
        print("decode_fol385r --check: OK")
        return

    with open(OUT_DEC, "w", encoding="utf-8") as f:
        f.write(out_txt)
    with open(OUT_VAL, "w", encoding="utf-8") as f:
        f.write("# model: la-letters\n")
        f.write("# note: 32-2-6_view16 decoded strictly with key_fol385r.tsv\n")
        for tok, val in val_rows:
            if val is None:
                f.write(tok + "\n")
            else:
                f.write(f"{tok}\t{val}\n")
    print(f"Wrote decryption_fol385r.txt ({len(out_txt):,} bytes) and validation.tsv.")


if __name__ == "__main__":
    main()
