"""Filippo Torniello to Francesco Guicciardini, 1526 (catalogue 4145): one place name of 11 signs in a clear letter.
Apply key.tsv to transcription.txt and compare with reading.md. Run: python replay.py [--write]"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True       # a single cipher word between clear words
POLYPHONY = {}       # one value per sign
LABEL = "f578r"


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    return {r["cipher"]: r["plain"] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}


def lines():
    return [s.split(" ", 1) for s in read("transcription.txt").splitlines() if s.strip() and not s.startswith("#")]


def mechanical():
    k = key()
    words = [[(c, k[c]) for c in w] for ln, text in lines() for w in text.split()]
    return [(LABEL, words)]


def reading():
    return {LABEL: " ".join(re.findall(r"⟦([^⟧]+)⟧", read("reading.md")))}


def check(write=False):
    (label, words), = mechanical()
    rw = reading()[label].split()
    assert len(rw) == len(words), (len(rw), len(words))
    for us, r in zip(words, rw):
        out = "".join(v for u, v in us)
        assert out == r, (out, r)
    if write:
        rows = [f"{ln}\t{t}\t{' '.join(''.join(v for u, v in [(c, key()[c]) for c in w]) for w in t.split())}" for ln, t in lines()]
        (HERE / "decryption.txt").write_text("# line\ttranscription\tkey output\n" + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"{len(words)} word(s), {sum(len(w) for w in words)} signs, all read")


if __name__ == "__main__":
    check("--write" in sys.argv)
