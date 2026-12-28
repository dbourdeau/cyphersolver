#!/usr/bin/env python3
"""Mechanical decoder for Belgian Legation Book L telegram #12351 (PAAA RZ 201/18497, images 533-537)."""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent


def load_values():
    vals = {}
    with (HERE / "book_l_values.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            vals[row["unit"]] = row["primary_value"]
    return vals


def load_tokens():
    toks = []
    for line in (HERE / "transcription_533.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split())
    return toks


def decode():
    vals = load_values()
    toks = load_tokens()
    out = []
    decoded_units = 0
    total_units = 0
    for t in toks:
        if re.fullmatch(r"\d{4}", t):
            total_units += 1
            if t in vals:
                decoded_units += 1
                out.append(f"{t}\t{vals[t]}")
            else:
                out.append(f"{t}\t[...]")
        else:
            out.append(f"CLEAR\t{t}")
    header = (
        f"# Mechanical output of Book L key on PAAA RZ 201/18497, images 533-537 (#12351)\n"
        f"# Decoded 4-digit units: {decoded_units}/{total_units} ({decoded_units/total_units*100:.1f}%)\n"
    )
    return header + "\n".join(out) + "\n"


if __name__ == "__main__":
    text = decode()
    (HERE / "decryption_533.txt").write_bytes(text.encode("utf-8"))
    print(text.splitlines()[1])
