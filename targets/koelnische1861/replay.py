"""Adapter for docs/_replay.py: the key on transcription_<date>.txt against reading_<date>.md."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {"key": "key.tsv, key_b.tsv", "transcription": "transcription_<date>.txt", "reading": "reading_<date>.md"}

_spec = importlib.util.spec_from_file_location("koelnische1861_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(d, [[(t, _d.value(d, t)) for t in w] for w in _d.cipher_words(d)]) for d in _d.DOCS]


def reading():
    return {d: " ".join(_d.reading_words(d)) for d in _d.DOCS}
