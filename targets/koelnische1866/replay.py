"""Adapter for docs/_replay.py: the key on transcription_<date>.txt against reading_<date>.md."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {"key": "key.tsv", "transcription": "transcription_<date>.txt", "reading": "reading_<date>.md"}

_spec = importlib.util.spec_from_file_location("koelnische1866_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(d, [[(t, _d.value(d, t)) for t in w] for w in _d.cipher_words(d)]) for d in _d.DOCS]


def reading():
    return {d: " ".join(_d.reading_words(d)) for d in _d.DOCS}

# Notices added on 31 December 2026 (issue #5724, issue #5747), read by decode_b.py with their own key files
_sb = importlib.util.spec_from_file_location("koelnische1866_decode_b", os.path.join(HERE, "decode_b.py"))
_b = importlib.util.module_from_spec(_sb)
_sb.loader.exec_module(_b)
_mechanical, _reading = mechanical, reading


def mechanical():
    return _mechanical() + [(d, [[(t, None if v == "?" else v) for t, v in zip(w, o)] for w, _, o in _b.pairs(d)])
                            for d in _b.DOCS]


def reading():
    return {**_reading(), **{d: " ".join(_b.reading_words(d)) for d in _b.DOCS}}
