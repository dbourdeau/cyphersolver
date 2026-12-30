"""Adapter for docs/_replay.py: key.tsv on standard1890sdof."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1890-06-14.txt, transcription_1890-07-26.txt, transcription_1890-08-16.txt, transcription_1890-11-01.txt, transcription_1890-11-29.txt, transcription_1891-03-07.txt, transcription_1891-06-20.txt",
    "reading": "reading_1890-06-14.md, reading_1890-07-26.md, reading_1890-08-16.md, reading_1890-11-01.md, reading_1890-11-29.md, reading_1891-03-07.md, reading_1891-06-20.md",
}

_spec = importlib.util.spec_from_file_location("standard1890sdof_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [
        (k, [[(ch, _d.KEY.get(ch)) for ch in w.lower() if ch in _d.KEY or ch == "?"] for w in _d.words(v)])
        for k, v in _d.texts("transcription", "txt").items()
    ]


def reading():
    return {k: " ".join(_d.words(v)) for k, v in _d.texts("reading", "md").items()}
