"""Adapter for docs/_replay.py: key.tsv on transcription.txt against the body of reading.md."""
import os
import pathlib
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DOC = "young1871-tel"


def mechanical():
    base = pathlib.Path(HERE)
    k = decode.load_key(base / "key.tsv")
    words = [[(c, k.get(c)) for c in w]
             for _, lines in decode.parse_transcription(base / "transcription.txt")
             for _, ws in lines for w in ws]
    return [(DOC, words)]


def reading():
    s = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    body = re.search(r"\*\*Body[^\n]*\n(.*?)\n\*\*Signature", s, re.S).group(1)
    return {DOC: body.strip()}
