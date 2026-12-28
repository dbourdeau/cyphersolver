#!/usr/bin/env python3
"""Mechanical decoder for the 10 new Book L table mappings on #12351 (PAAA RZ 201/18497, images 533-537).

Applies ONLY the 10 newly recovered Book L table mappings in book_l_values.tsv (15 distinct units:
4 verified multi-line tables = 10 occurrences; 6 probable single-line tables = 13 occurrences;
total 23/293 four-digit units = 7.8%). The 33 tables reconstructed by George Lasry are not copied
here; see https://www.ww1ciphers.com/message/paaa-rz201-18497-img533.
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent


def load_values():
    vals = {}
    status = {}
    with (HERE / "book_l_values.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            vals[row["unit"]] = row["primary_value"]
            status[row["unit"]] = row["status"]
    return vals, status


def load_tokens():
    toks = []
    for line in (HERE / "transcription_533.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split())
    return toks


def decode():
    vals, status = load_values()
    toks = load_tokens()
    out = []
    decoded_all = 0
    decoded_verified = 0
    total_units = 0
    for t in toks:
        if re.fullmatch(r"\d{4}", t):
            total_units += 1
            if t in vals:
                decoded_all += 1
                if status[t] == "verified":
                    decoded_verified += 1
                out.append(f"{t}\t{vals[t]}")
            else:
                out.append(f"{t}\t[...]")
        else:
            out.append(f"CLEAR\t{t}")
    header = (
        f"# Mechanical output of the 10 new Book L tables on PAAA RZ 201/18497, images 533-537 (#12351)\n"
        f"# Decoded 4-digit units: {decoded_all}/{total_units} ({decoded_all/total_units*100:.1f}%) "
        f"with 6 probable tables; {decoded_verified}/{total_units} ({decoded_verified/total_units*100:.1f}%) "
        f"verified-only (4 multi-line tables)\n"
    )
    return header + "\n".join(out) + "\n"


if __name__ == "__main__":
    text = decode()
    (HERE / "decryption_533.txt").write_bytes(text.encode("utf-8"))
    print(text.splitlines()[1])
