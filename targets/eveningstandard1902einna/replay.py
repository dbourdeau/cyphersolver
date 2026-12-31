"""Adapter for docs/_replay.py: key.tsv on eveningstandard1902einna."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1902-03-26.txt, transcription_1902-04-05.txt",
    "reading": "reading_1902-03-26.md, reading_1902-04-05.md",
}

_spec = importlib.util.spec_from_file_location("eveningstandard1902einna_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [
        (k, [[(ch, _d.KEY.get(ch)) for ch in w.lower() if ch in _d.KEY] for w in _d.words(v)])
        for k, v in _d.texts("transcription", "txt").items()
    ]


def reading():
    return {k: " ".join(_d.words(v)) for k, v in _d.texts("reading", "md").items()}
