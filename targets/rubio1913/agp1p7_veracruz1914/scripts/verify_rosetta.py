#!/usr/bin/env python3
"""Standalone verification script for the 28 April 1914 Veracruz Rosetta pair
(DECODE Catalogue 1468, CEHM-Carso DLXXIII.2.41.1-41 & DLXXIII.2.41.19-41).
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)

def load_key(fn):
    d = {}
    with open(os.path.join(BASE, fn), encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            c = int(r["code"])
            assert c not in d, f"Duplicate code {c} in {fn}"
            d[c] = r["plain"]
    return d

def verify_doc(txt_fn, key):
    text = open(os.path.join(BASE, "texts", txt_fn), encoding="utf-8").read()
    tot = known = 0
    unk = set()
    for line in text.splitlines():
        if line.startswith("#") or line.startswith("[p"):
            continue
        clean = re.sub(r"\[struck:[^\]]+\]-?", "", line)
        for m in re.finditer(r"\b\d+(?:[.\-]\d+)+\b", clean):
            for n in map(int, re.findall(r"\d+", m.group(0))):
                tot += 1
                if n in key:
                    known += 1
                else:
                    unk.add(n)
    return known, tot, sorted(unk)

def main():
    k99 = load_key("clave99_key.tsv")
    h14 = load_key("huerta1914_key.tsv")
    k1, t1, u1 = verify_doc("DLXXIII.2.41.1-41_transcription.txt", k99)
    k2, t2, u2 = verify_doc("DLXXIII.2.41.19-41_transcription.txt", h14)
    print(f"Clave nº 99 key entries:  {len(k99)} | DLXXIII.2.41.1-41:  {k1}/{t1} ({100*k1/t1:.1f}%) | open={u1}")
    print(f"Huerta 1914 key entries:  {len(h14)} | DLXXIII.2.41.19-41: {k2}/{t2} ({100*k2/t2:.1f}%) | open={u2}")

if __name__ == "__main__":
    main()
