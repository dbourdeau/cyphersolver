"""Replay adapter (docs/_replay.py): the archive's key sheet DECODE R5347 as read by Jakub Frackiewicz
(outside_KubaFracek_2026-12-16/r5528_key.tsv, with each letter's *_key_extra.tsv), applied to his sign lists of
R5528, R5579, R5488 and R5581, against reading_r55xx.txt: the "Reading text" section of his sforza_r55xx.md, copied
unchanged except for this project's {x} marks (17 Dec 2026) where his reading leaves out letters the key gives.

One line per letter (the reading text is not split by rows). Nulls give nothing; a sign standing for a word or a
title gives its value (one unit per word of it); numerals between points give nothing (figures are not letters); an open, damaged or lost sign
('?3', '?d', '[..]') has no value and is a hole. A sign in plain writing (CLEAR) is kept as clear text.

Run on its own (python replay.py) it prints the mechanical decryption of each letter."""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "outside_KubaFracek_2026-12-16"
DIVIDED = False          # no word division in the cipher; words are counted over the reading
POLYPHONY = {}
LETTERS = ("R5528", "R5579", "R5488", "R5581")
SOURCES = {"key": "outside_KubaFracek_2026-12-16/r5528_key.tsv + r55xx_key_extra.tsv",
           "transcription": "outside_KubaFracek_2026-12-16/r55xx_signs.txt",
           "reading": "reading_r55xx.txt (his Reading text of sforza_r55xx.md, with this project's {x} marks)"}


def key_for(doc):
    key = {}
    files = [OUT / "r5528_key.tsv"]
    extra = OUT / (doc.lower() + "_key_extra.tsv")
    if extra.exists():
        files.insert(0, extra)
    for p in files:
        with p.open(encoding="utf8", newline="") as h:
            for r in csv.DictReader(h, delimiter="\t"):
                key.setdefault(r["code"], r)
    return key


def mechanical():
    out = []
    for doc in LETTERS:
        key = key_for(doc)
        units = []
        for row in (OUT / (doc.lower() + "_signs.txt")).read_text(encoding="utf8").splitlines():
            for tok in row.split()[1:]:
                r = key[tok]
                kind, value = r["kind"], r["value"]
                if kind == "clear":
                    out_unit = (None, value)
                elif kind in ("open", "damaged", "lost") or value == "?":
                    out_unit = (tok, None)
                elif kind in ("null", "number"):
                    out_unit = (tok, "")
                elif kind == "word" and " " in value:
                    # a sign for several words (El papa, La S. V.ra): one unit per word, so that a reading which runs
                    # the article into the word before it (de + El papa = del papa) is not counted as a change
                    units.extend((tok, w) for w in value.split())
                    continue
                else:
                    out_unit = (tok, value)
                units.append(out_unit)
        # run-on: each unit is its own "word"; the reading supplies the division
        out.append((doc, [[u] for u in units]))
    return out


def reading():
    out = {}
    for doc in LETTERS:
        lines = (HERE / ("reading_" + doc.lower() + ".txt")).read_text(encoding="utf8").splitlines()
        out[doc] = " ".join(" ".join(l for l in lines if not l.startswith("#")).split())
    return out


if __name__ == "__main__":
    for label, words in mechanical():
        print(label + ": " + "".join("#" if v is None else v for w in words for _, v in w))
