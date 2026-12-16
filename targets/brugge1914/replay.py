"""Replay the eight code words through vbkey.py and compare with the clerk's decipherment on the form."""
import csv
from pathlib import Path

from vbkey import VALUES, split_word, transform

TARGET = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "vbkey.py (Schieber I settings 376 and 624, attested VB entries)",
           "transcription": "transcription.txt", "reading": "reading.tsv (plaintext_on_form)"}

# The clerk wrote 'Vom Admiralstab'; the VB entry is 'vom Admiralstabe'. The bracket marks that difference.
ALIGNED = {"2": "Vom [Admiralstab] der Marine"}


def _rows():
    with (TARGET / "reading.tsv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def mechanical():
    """Only VB numbers with an independently attested meaning get a value; the rest have none."""
    out = []
    for r in _rows():
        vb = transform(split_word(r["tested_word"]), r["setting"])
        value = VALUES.get(vb, (None,))[0]
        out.append((r["index"], [[(r["cipher_group"], value)]]))
    return out


def reading():
    return {r["index"]: ALIGNED.get(r["index"], r["plaintext_on_form"]) for r in _rows()}
