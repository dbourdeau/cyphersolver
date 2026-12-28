"""Vogelsangh to De Witt, 18/28 June 1659. Each line of transcription.txt is one cipher word; its numbers are looked up in key.tsv.
Run: python replay.py [--write]   (--write rewrites decryption.txt)"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}
LABEL = "june"


def words():
    return [s.split() for s in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines() if s.strip() and not s.startswith("#")]


def key():
    rows = csv.DictReader((HERE / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t")
    return {r["cipher"]: r["plain"] for r in rows}


def mechanical():
    table = key()
    return [(LABEL, [[(n, table.get(n)) for n in w[1:]] for w in words()])]


def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", (HERE / "reading.md").read_text(encoding="utf-8"))
    return {LABEL: " ".join(" ".join(spans).split())}


if __name__ == "__main__":
    table = key()
    rows = [f"{w[0]}\t{' '.join(w[1:])}\t{''.join(table.get(n, '#') for n in w[1:])}" for w in words()]
    if "--write" in sys.argv:
        head = "# key output per cipher word: label, numbers, letters given by key.tsv (nothing corrected; # = no value)\n"
        (HERE / "decryption.txt").write_text(head + "\n".join(rows) + "\n", encoding="utf-8")
    print(" ".join(r.split("\t")[2] for r in rows))
