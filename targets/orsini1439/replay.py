"""Adapter for docs/_replay.py: key.tsv on the words of words.tsv."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "words.tsv", "reading": "reading.txt"}
LABEL = os.path.basename(HERE)

_spec = importlib.util.spec_from_file_location("decode_" + LABEL, os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    value = {s: None if v == "?" else "" if v == "-" else v for s, v in _d.KEY.items()}
    return [(LABEL, [[(s, value[s]) for s in signs] for _, signs in _d.words()])]


def reading():
    return {LABEL: " ".join(_d.reading())}
