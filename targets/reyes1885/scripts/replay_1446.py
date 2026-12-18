"""Standalone replay script for targets/reyes1885 (catalogue ID 1446).
Strictly separates:
  - 1885 Reyes-Diaz codebook (key_1885.tsv only; NO 1886 KEY_FROZEN leakage)
  - Cervantes 2-digit homophonic key (DLI.2.333.1: words read and held-out digits)
Note: DLI.4.649.1 (15 Apr 1886) uses the 1886 codebook and already has a clear
draft in DLI.4.648.1 (used as training data in targets/diaz1886/KEY_FROZEN.tsv);
it is excluded from reyes1885 counts.
Date-header years (1885, 1886) are excluded from cipher-group counts.
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

k1885 = {}
with open(os.path.join(ROOT, "key_1885.tsv"), encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        k1885[r["code"].strip()] = (r["plain"].strip(), r["confidence"].strip())

k285 = {}
k2all = {}
with open(os.path.join(ROOT, "key_cervantes_2digit.tsv"), encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        c = int(r["code"].strip())
        k2all[c] = r["plain"].strip()
        if "2.285.1" in r["evidence"]:
            k285[c] = r["plain"].strip()

def body_tokens(txt):
    body = "\n".join(txt.splitlines()[1:])
    return re.findall(r"\b\d{3,5}\b", body)

for fn in ["DLI.2.283.1.txt", "DLI.2.292.1.txt", "DLI.2.299.1.txt"]:
    txt = open(os.path.join(ROOT, "texts", fn), encoding="utf-8").read()
    toks = body_tokens(txt)
    hm = [t for t in toks if t in k1885 and k1885[t][1] in ("high", "medium")]
    inf = [t for t in toks if t in k1885 and k1885[t][1] in ("high", "medium", "inferred")]
    print(f"{fn} (1885 key only): high+med={len(hm)}/{len(toks)} ({100*len(hm)/len(toks):.1f}%) | +inferred={len(inf)}/{len(toks)} ({100*len(inf)/len(toks):.1f}%)")

txt333 = open(os.path.join(ROOT, "texts", "DLI.2.333.1.txt"), encoding="utf-8").read()
groups = re.findall(r"\b\d+(?:\.\d+)+\b", txt333)
tot_d = sum(len(g.split(".")) for g in groups)
ho_d = sum(1 for g in groups for x in g.split(".") if int(x) in k285)
print(f"DLI.2.333.1 (Cervantes 2-digit, separate key): 2 cipher words read (aprehendasele, aprehenderlo) across {len(groups)} groups; held-out digits (2.285.1 only)={ho_d}/{tot_d} ({100*ho_d/tot_d:.1f}%)")
print("DLI.4.649.1: excluded from reyes1885 counts (1886 codebook; clear draft DLI.4.648.1 in targets/diaz1886).")
