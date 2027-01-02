"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md. Words in clear only anchor the text."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def lines(name):
    return [x for x in (H / name).read_text(encoding="utf-8").splitlines() if x.strip() and not x.startswith("#")]


def mechanical():
    key = dict(x.split("\t")[:2] for x in lines("key.tsv")[1:])
    words = []
    for x in lines("transcription.txt"):
        for p in re.findall(r"\[[^\]]*\]|[\d ]+", x[4:]):
            units = [(None, p)] if p.startswith("[") else [(f, key.get(f)) for f in p.split()]
            if units:
                words.append(units)
    return [("no161", words)]


def reading():
    return {"no161": " ".join(lines("reading.md")).replace("**", "").replace("'", "' ")}   # j' aye, qu' a: two words, as decode.py counts
