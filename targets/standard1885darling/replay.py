"""Adapter for docs/_replay.py: key.tsv on standard1885darling."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True

_spec = importlib.util.spec_from_file_location("standard1885darling_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

SOURCES = {
    "key": "key.tsv",
    "transcription": ", ".join(f"transcription_{d}.txt" for d in _d.DATES),
    "reading": ", ".join(f"reading_{d}.md" for d in _d.DATES),
}


def mechanical():
    return [
        (k, [[(ch, _d.KEY.get(ch)) for ch in w.lower() if ch in _d.KEY] for w in _d.words(v)])
        for k, v in _d.texts("transcription", "txt").items()
    ]


def reading():
    return {k: " ".join(_d.words(v)) for k, v in _d.texts("reading", "md").items()}
