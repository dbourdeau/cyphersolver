"""Odd Fellows ritual captions (catalogue 3643): a first-letter code. Each letter stands for the first letter of a word.
Apply key.tsv to transcription.txt and compare with reading.md, where the letters the key does not give are in brackets.
Run: python replay.py [--write]"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True       # each typed letter is one word of the plain text
POLYPHONY = {}
LABEL = "captions"


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    return {r["cipher"]: r["plain"] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}


def lines():
    return [s.split(" ", 1) for s in read("transcription.txt").splitlines() if s.strip() and not s.startswith("#")]


def mechanical():
    k = key()
    return [(LABEL, [[(c, k[c])] for ln, text in lines() for c in text.split()])]


def reading():
    return {LABEL: " ".join(re.findall(r"⟦([^⟧]+)⟧", read("reading.md"))[0].split())}


def check(write=False):
    (label, words), = mechanical()
    rw = reading()[label].split()
    assert len(rw) == len(words), (len(rw), len(words))
    for (u, v), r in zip((w[0] for w in words), rw):
        assert re.sub(r"[\[\]]", "", r)[0] == v, (u, v, r)
    if write:
        rows = [f"{ln}\t{t}\t{' '.join(key()[c] for c in t.split())}" for ln, t in lines()]
        (HERE / "decryption.txt").write_text("# line\ttranscription\tkey output (first letters)\n" + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"{len(words)} letters, each the first letter of a word of the reading; all read")


if __name__ == "__main__":
    check("--write" in sys.argv)
