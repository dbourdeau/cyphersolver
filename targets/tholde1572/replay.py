"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = True
POLYPHONY = {
    "S19": ["v", "u"],
    "S18": ["u", "v"],
}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def mechanical():
    k = decode.load_key()
    words = []
    for _, _, toks, _ in decode.load_words():
        w = []
        for t in toks:
            w.append((t, None if t == "?" else k.get(t)))
        words.append(w)
    return [(decode.DOC_ID, words)]


def reading():
    return {decode.DOC_ID: decode.reading()}
