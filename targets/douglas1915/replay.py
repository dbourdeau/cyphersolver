"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def mechanical():
    k = decode.load_key()
    out = []
    for doc_id in decode.DOCS:
        words = []
        for _, _, w, _ in decode.doc_runs(doc_id):
            words.append([(c, k.get(c)) for c in w])
        out.append((doc_id, words))
    return out


def reading():
    return {doc_id: decode.reading_text(doc_id) for doc_id in decode.DOCS}
