"""Recounts the two measurements from the word lists: python targets/eckert1862/addition_2026-12-27/test/recount.py"""
import csv, pathlib, collections
H = pathlib.Path(__file__).resolve().parent
for f in ("lot1_words.tsv", "held_back_words.tsv"):
    c = collections.defaultdict(collections.Counter)
    for r in csv.DictReader(open(H / f, encoding="utf-8"), delimiter="\t"):
        if r["result"]: c[r["book"]][r["result"]] += 1; c["all"][r["result"]] += 1
    for b, x in sorted(c.items()): print(f, "book", b, dict(x), "right %.3f" % (x["RIGHT"] / max(1, x["RIGHT"] + x["WRONG"])))

