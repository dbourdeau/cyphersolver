"""Standalone replay script for targets/reyes1885 (catalogue ID 1446).
Decodes the five target documents using key_1885.tsv, key_cervantes_2digit.tsv,
and (where present) targets/diaz1886/KEY_FROZEN.tsv (for 1886 DLI.4.649.1).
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

k2d = {}
with open(os.path.join(ROOT, "key_cervantes_2digit.tsv"), encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        k2d[int(r["code"].strip())] = (r["plain"].strip(), r["confidence"].strip())

frozen = {}
frozen_path = os.path.join(ROOT, "..", "diaz1886", "KEY_FROZEN.tsv")
if os.path.exists(frozen_path):
    with open(frozen_path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            frozen[r["code"].strip()] = r["plain"].strip()

def decode_codebook(txt, tiers=("high", "medium")):
    txt_norm = txt.replace("257-262-332", "@MENTE@")
    toks = re.findall(r"@MENTE@|\b\d{3,5}\b", txt_norm)
    known = 0
    unknown = []
    for t in toks:
        if t == "@MENTE@":
            ok = True
        else:
            ok = (t in k1885 and k1885[t][1] in tiers) or (t in frozen)
        if ok:
            known += 1
        else:
            unknown.append(t)
    return len(toks), known, unknown

for fn in ["DLI.2.283.1.txt", "DLI.2.292.1.txt", "DLI.2.299.1.txt", "DLI.4.649.1.txt"]:
    txt = open(os.path.join(ROOT, "texts", fn), encoding="utf-8").read()
    tot_hm, kn_hm, unk_hm = decode_codebook(txt, ("high", "medium"))
    tot_all, kn_all, unk_all = decode_codebook(txt, ("high", "medium", "inferred"))
    print(f"{fn}: high+med={kn_hm}/{tot_hm} ({100*kn_hm/tot_hm:.1f}%) | +inferred={kn_all}/{tot_all} ({100*kn_all/tot_all:.1f}%)")

txt333 = open(os.path.join(ROOT, "texts", "DLI.2.333.1.txt"), encoding="utf-8").read()
groups = re.findall(r"\b\d+(?:\.\d+)+\b", txt333)
tot_d = sum(len(g.split(".")) for g in groups)
kn_d = sum(1 for g in groups for x in g.split(".") if int(x) in k2d)
print(f"DLI.2.333.1 (2-digit): {kn_d}/{tot_d} ({100*kn_d/tot_d:.1f}%) across {len(groups)} groups")
