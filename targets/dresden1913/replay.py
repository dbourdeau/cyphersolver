"""Replay the eight code words: Stamm/End table, Schieber I key 720, then the attested VB entries in reading.tsv."""
import csv
from pathlib import Path

from decode import WORDS, deslide, figures, table

TARGET = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "decode.py, stems_ends.tsv and the attested entries in reading.tsv",
           "transcription": "cipher_groups.txt", "reading": "reading.tsv"}


def _rows():
    with (TARGET / "reading.tsv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def mechanical():
    stems, ends = table()
    values = {r["vb_group"]: r["vb_entry"] for r in _rows() if r["status"] == "attested"}
    out = []
    for n, word in enumerate(WORDS, start=1):
        group = deslide(figures(word, stems, ends)[0])
        out.append((str(n), [[(word, values.get(group))]]))
    return out


def reading():
    return {r["n"]: (r["vb_entry"] if r["status"] == "attested" else "#") for r in _rows()}
