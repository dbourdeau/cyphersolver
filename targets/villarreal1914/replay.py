"""Adapter for docs/_replay.py on villarreal1914.

Compares the mechanical output of key.tsv on transcription.txt against words.tsv / reading.md.
Unmapped singleton 69 ([?]) is supplied as '#' so alignment stays exact; bracketed letters in the
five slip words (gr[a]l, [H]errera, cor[r]eos, San[c]hez, teleg[r]afiando) are marked in brackets.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "words.tsv (set into reading.md)",
}


def mechanical():
    K = decode.key()
    return [(decode.DOC, [[(u, decode.fold(K[u]) if u in K else None) for u in decode.units()]])]


def reading():
    def one(w):
        if w["reading"] == "[?]":
            return "#"
        return w["reading"]
    return {decode.DOC: " ".join(one(w) for w in decode.words())}
