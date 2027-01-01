"""Adapter for docs/_replay.py: the key on transcription_<id>.txt against reading_<id>.md."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv, key_b.tsv", "transcription": "transcription_<id>.txt", "reading": "reading_<id>.md"}

_spec = importlib.util.spec_from_file_location("koelnische1857abc_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(d, [[(t, None if v == "?" else v) for t, v in zip(w, o)] for w, _, o in _d.pairs(d)]) for d in _d.DOCS]


def reading():
    return {d: " ".join(_d.reading_words(d)) for d in _d.DOCS}
