"""Adapter for docs/_replay.py: key.tsv on sfchronicle1892."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1892-07-07.txt, transcription_1892-08-06a.txt, transcription_1892-08-06b.txt, transcription_1892-11-01.txt, transcription_1892-11-27.txt, transcription_1893-11-19.txt",
    "reading": "reading_1892-07-07.md, reading_1892-08-06a.md, reading_1892-08-06b.md, reading_1892-11-01.md, reading_1892-11-27.md, reading_1893-11-19.md",
}

_spec = importlib.util.spec_from_file_location("sfchronicle1892_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [
        (k, [[(ch, _d.KEY.get(ch)) for ch in w.lower() if ch in _d.KEY or ch in ("?", "$")] for w in _d.words(v)])
        for k, v in _d.texts("transcription", "txt").items()
    ]


def reading():
    return {k: " ".join(_d.words(v)) for k, v in _d.texts("reading", "md").items()}
