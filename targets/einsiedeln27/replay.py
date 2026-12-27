"""Einsiedeln 27, f. 49: dots for vowels. Numbers of dots are looked up in key.tsv, consonants stay. Run: python replay.py"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}

def read(name):
    return (HERE / name).read_text(encoding="utf-8")

def mechanical():
    k = {r["cipher"]: r["plain"] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}
    res = {}
    for l in read("transcription.txt").splitlines():
        if l and not l.startswith("#"):
            a, _, g = l.split(" ", 2)
            res.setdefault(a.split(".")[0], []).append([(t, k.get(t, t)) for t in g.split()])
    return list(res.items())

def reading():
    return dict(zip(("r49", "v49a", "v49b"), (" ".join(s.split()) for s in re.findall(r"⟦([^⟧]+)⟧", read("reading.md")))))

if __name__ == "__main__":
    for lab, words in mechanical():
        print(lab, " ".join("".join(v for _, v in w) for w in words))
