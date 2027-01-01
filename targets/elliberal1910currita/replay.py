"""Adapter for docs/_replay.py: the key on transcription_<id>.txt against reading_<id>.md."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription_<id>.txt", "reading": "reading_<id>.md"}

_spec = importlib.util.spec_from_file_location("elliberal1910currita_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(d, [u for u, _, _ in _d.pairs(d)]) for d in _d.DOCS]


def reading():
    return {d: " ".join(_d.reading_words(d)) for d in _d.DOCS}
