"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md.

Reads only these three data files. Run: python docs/_replay.py bonsy1670 --check
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False          # the cipher does not mark word division
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _rows(name):
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            yield line.split("\t")


def key():
    table = list(_rows("key.tsv"))
    return {r[0]: r[1] for r in table[1:]}


def mechanical():
    k = key()
    return [("ff. 133r-133v", [[(s, k.get(s)) for s in row[1].split()] for row in _rows("transcription.txt")])]


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    body = "\n".join(x for x in text.splitlines() if not x.startswith("#"))
    return {"ff. 133r-133v": re.sub(r"\{[^}]*\}", " ", body)}
