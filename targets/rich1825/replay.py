"""Rich to Clay, August 1825: the numbers of transcription.txt looked up in key.tsv (the State Department sheet, the = 1385).
<> adds s; + under a number doubles a letter (key.tsv has the doubled form as its own row). Run: python replay.py"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}

def read(name):
    return (HERE / name).read_text(encoding="utf-8")

def key():
    k = {r["cipher"]: r["plain"].lower() for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}
    k["<>"] = "s"
    return k

def mechanical():
    k, res = key(), {"body": [], "addition": []}
    for l in read("transcription.txt").splitlines():
        if l and not l.startswith("#"):
            a, _, g = l.split(" ", 2)
            res["body" if a[0] == "r" else "addition"].append([(t, k.get(t)) for t in re.findall(r"\d+\+?|<>", g)])
    return list(res.items())

def reading():
    return dict(zip(("body", "addition"), (" ".join(s.split()) for s in re.findall(r"⟦([^⟧]+)⟧", read("reading.md")))))

if __name__ == "__main__":
    for lab, words in mechanical():
        print(lab, " ".join("".join("#" if v is None else v for _, v in w) for w in words))
