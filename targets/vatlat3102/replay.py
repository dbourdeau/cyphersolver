"""Adapter for docs/_replay.py on vatlat3102 (Vat. lat. 3102, ff. 28r-28v).

Compares the mechanical output of key.tsv on transcription.txt against words.tsv (set into reading.md).
Each cipher word is divided by spaces in the manuscript (DIVIDED = True). The unresolved 6-sign word
28v-09 (g 3 t ? d l) is supplied as '#' in reading(); the seven slip/abbreviated words carry bracketed
emendations in words.tsv / reading.md.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "words.tsv (set into reading.md)",
}


def mechanical():
    key, _ = decode.load_key()
    words = []
    for row in decode.load_transcription():
        units = [(s, key.get(s) if s != "?" else None) for s in row["signs"]]
        words.append(units)
    return [(decode.DOC, words)]


def reading():
    def one(w):
        if w["reading"] == "[?]":
            return "#"
        return w["reading"]
    return {decode.DOC: " ".join(one(w) for w in decode.load_words())}
