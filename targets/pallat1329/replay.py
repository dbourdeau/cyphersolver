"""Adapter for docs/_replay.py on pallat1329 (Pal. lat. 1329, f. 19v).

Each enciphered word is reversed right-to-left before applying key.tsv, matching the cipher rule
described in NOTES.md. Divided by spaces in the manuscript (DIVIDED = True).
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
    "transcription": "transcription.txt (reversed per word)",
    "reading": "words.tsv (set into reading.md)",
}


def mechanical():
    key, _ = decode.load_key()
    words = []
    for row in decode.load_transcription():
        units = [(s, key.get(s)) for s in reversed(row["signs"])]
        words.append(units)
    return [(decode.DOC, words)]


def reading():
    return {decode.DOC: " ".join(w["reading"] for w in decode.load_words())}
