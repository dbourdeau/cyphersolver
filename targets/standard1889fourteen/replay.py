"""Adapter for docs/_replay.py: key.tsv on standard1889fourteen."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1889-06-04.txt, transcription_1889-06-20.txt, transcription_1889-06-24.txt, transcription_1889-06-28.txt, transcription_1889-07-09.txt, transcription_1889-07-13.txt, transcription_1889-12-04.txt",
    "reading": "reading_1889-06-04.md, reading_1889-06-20.md, reading_1889-06-24.md, reading_1889-06-28.md, reading_1889-07-09.md, reading_1889-07-13.md, reading_1889-12-04.md",
}

_spec = importlib.util.spec_from_file_location("standard1889fourteen_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [
        (k, [[(ch, _d.KEY.get(ch)) for ch in w.lower() if ch in _d.KEY or ch == "?"] for w in _d.words(v)])
        for k, v in _d.texts("transcription", "txt").items()
    ]


def reading():
    return {k: " ".join(_d.words(v)) for k, v in _d.texts("reading", "md").items()}
