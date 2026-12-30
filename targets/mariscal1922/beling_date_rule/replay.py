"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def mechanical():
    ks = decode.load_keys()
    by_doc = {}
    order = []
    for doc, _, _, toks, _ in decode.load_runs():
        if doc not in by_doc:
            by_doc[doc] = []
            order.append(doc)
        mp = ks[doc]
        by_doc[doc].extend([(u, mp.get(u)) for u in toks])
    return [(doc, [by_doc[doc]]) for doc in order]


def reading():
    return decode.reading_by_doc()
