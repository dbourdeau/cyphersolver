"""Adapter for docs/_replay.py: key.tsv on transcription.txt against the "As written" text of reading.txt.

Run: python docs/_replay.py karolyi1705 --check
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True           # one line of transcription.txt is one cipher word
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.txt"}


def _lines(name):
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("# "):
            yield line.strip()


def mechanical():
    key = {r.split("\t")[0]: r.split("\t")[1] for r in list(_lines("key.tsv"))[1:]}
    words = [[(s, key.get(s)) for s in line.split(".")] for line in _lines("transcription.txt") if line[0] != "("]
    return [("no699", words)]


def reading():
    lines = list(_lines("reading.txt"))
    text = lines[lines.index("## As written") + 1]
    return {"no699": re.sub(r"\([^)]*\)", " ", text)}
