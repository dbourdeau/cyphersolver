#!/usr/bin/env python3
"""Mechanical decoder for all six Andrea de Burgo / Paulus de Laude documents using key_fol385r.tsv.
Generates:
  - decryption_fol385r.txt (all 6 documents)
  - validation_32-2-6_view16.tsv
  - validation_24-4-32.tsv
  - validation_26-4-9_delta.tsv
  - validation_42-1-9-4.tsv
  - validation_42-1-9-5.tsv
  - validation.tsv (combined across the 5 read passages: 32-2-6 view 16 + 24-4-32 pp. 01-05 + 26-4-9 Delta + 42-1-9-4 + 42-1-9-5)
Supports --check to verify decryption_fol385r.txt reproduces byte-identically.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY_FILE = os.path.join(HERE, "key_fol385r.tsv")
OUT_DEC = os.path.join(HERE, "decryption_fol385r.txt")

DOCS = [
    ("32-2-6_view16", "transcription/32-2-6_view16_fol385r.txt", "validation_32-2-6_view16.tsv", True),
    ("24-4-32_p01-05", "transcription/24-4-32_fol385r.txt", "validation_24-4-32.tsv", True),
    ("26-4-9_view4_delta", "transcription/26-4-9_view4_fol385r.txt", "validation_26-4-9_delta.tsv", True),
    ("42-1-9-4_f455v-456r", "transcription/42-1-9-4_fol385r.txt", "validation_42-1-9-4.tsv", True),
    ("42-1-9-5_f459r-v", "transcription/42-1-9-5_fol385r.txt", "validation_42-1-9-5.tsv", True),
    ("29-3-19_v02-15", "transcription/29-3-19_all_fol385r.txt", None, False),
]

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

def write_val(path, header_note, rows):
    with open(path, "w", encoding="utf-8") as f:
        f.write("# model: la-letters\n")
        f.write(f"# note: {header_note}\n")
        for tok, val in rows:
            if val is None:
                f.write(tok + "\n")
            else:
                f.write(f"{tok}\t{val}\n")

def main():
    key = load_key(KEY_FILE)
    sections = []
    combined_val = []
    for tag, rel_tx, rel_val, in_comb in DOCS:
        lines_out, val_rows = decode_file(os.path.join(HERE, rel_tx), key)
        sections.append(f"## {tag} ({rel_tx}, mechanical output of key_fol385r.tsv)\n" + "\n".join(lines_out))
        if rel_val and "--check" not in sys.argv:
            write_val(os.path.join(HERE, rel_val), f"{tag} decoded strictly with key_fol385r.tsv", val_rows)
        if in_comb:
            combined_val.append((f"# === {tag} ===", None))
            combined_val.extend(val_rows)

    out_txt = "\n\n".join(sections) + "\n"
    if "--check" in sys.argv:
        cur = open(OUT_DEC, encoding="utf-8").read()
        assert cur == out_txt, "decryption_fol385r.txt mismatch!"
        print("decode_fol385r --check: OK")
        return

    with open(OUT_DEC, "w", encoding="utf-8") as f:
        f.write(out_txt)
    write_val(
        os.path.join(HERE, "validation.tsv"),
        "Combined read passages (32-2-6 view 16 + 24-4-32 pp. 01-05 + 26-4-9 view 4 Delta + 42-1-9-4 fols. 455v-456r + 42-1-9-5 fols. 459r-v) decoded strictly with key_fol385r.tsv",
        combined_val,
    )
    print(f"Wrote decryption_fol385r.txt ({len(out_txt):,} bytes) and validation files.")

if __name__ == "__main__":
    main()
