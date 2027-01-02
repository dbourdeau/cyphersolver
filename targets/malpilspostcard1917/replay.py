"""Adapter for docs/_replay.py: key.tsv on the words of transcription.txt."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.txt"}
LABEL = os.path.basename(HERE)

_spec = importlib.util.spec_from_file_location("decode_" + LABEL, os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(LABEL, [[(s, _d.KEY.get(s)) for s in w] for w in _d.words()])]


def reading():
    return {LABEL: " ".join(_d.reading())}
