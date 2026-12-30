"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md (undivided cipher stream)."""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

_spec = importlib.util.spec_from_file_location("saale1878_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    toks = [(t, _d.KEY.get(t)) for is_c, ts, _ in _d.cipher_chunks() if not is_c for t in ts]
    return [("1878-04-19", [toks])]


def reading():
    return {"1878-04-19": " ".join(_d.reading_words())}
