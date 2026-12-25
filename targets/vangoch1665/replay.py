"""Michiel van Goch (Chelsea) to Johan de Witt, 22 May 1665 N.S. (NL-HaNA 3.01.17 inv. 1703:0054R; Scheurleer Vol. IV p. 464).
Run: python replay.py [--write]"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    rows = csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")
    return {r["cipher"].strip(): r["plain"].strip() for r in rows}


def groups():
    out = []
    for s in read("transcription.txt").splitlines():
        s = s.strip()
        if s and not s.startswith("#"):
            lab, ind, rest = s.split(" ", 2)
            out.append((lab.split(".")[0], ind, re.findall(r"\d+", rest)))
    return out


LABELS = list(dict.fromkeys(doc for doc, _, _ in groups()))


def mechanical():
    table = key()
    res = {lab: [] for lab in LABELS}
    for lab, ind, toks in groups():
        res[lab].append([(f"{ind}.{t}", table.get(f"{ind}.{t}")) for t in toks])
    return [(lab, res[lab]) for lab in LABELS]


def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", read("reading.md"))
    return {LABELS[0]: " ".join(" ".join(s.split()) for s in spans)}


if __name__ == "__main__":
    rows = []
    for lab, words in mechanical():
        out = " ".join("".join("#" if v is None else v for _, v in w) for w in words)
        rows.append(f"{lab}\t{out}")
        print(lab, out)
    if "--write" in sys.argv:
        (HERE / "decryption_by_letter.txt").write_text("# key output\n" + "\n".join(rows) + "\n", encoding="utf-8")
