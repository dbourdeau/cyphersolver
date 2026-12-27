#!/usr/bin/env python3
"""Apply key.tsv to the telegram sheets of transcription.txt. Usage: python3 decode.py > decryption.txt"""
import csv, pathlib, re

here = pathlib.Path(__file__).resolve().parent
key = {r["code"]: r for r in csv.DictReader(open(here / "key.tsv", encoding="utf-8"), delimiter="\t")}


def sub(m):
    r = key.get(m.group())
    if r is None:
        return f"⟦{m.group()}=no value⟧"
    return f"⟦{m.group()}={r['value']}{' ?' if r['status'] == 'open' else ''}⟧"


show = False
for line in (here / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if line.startswith("=="):
        show = "copy (view" in line or "sheet" in line or "repetition" in line
        if show:
            print(line)
    elif show and line and not line.startswith("#"):
        print(re.sub(r"\b\d{4}\b", sub, line) + "\n")
