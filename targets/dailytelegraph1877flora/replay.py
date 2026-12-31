"""Adapter for docs/_replay.py: key.tsv on dailytelegraph1877flora."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1877-02-02.txt, transcription_1877-02-05.txt, transcription_1877-02-14.txt, transcription_1877-03-05.txt, transcription_1877-04-05.txt, transcription_1877-05-07.txt",
    "reading": "reading_1877-02-02.md, reading_1877-02-05.md, reading_1877-02-14.md, reading_1877-03-05.md, reading_1877-04-05.md, reading_1877-05-07.md",
}

_spec = importlib.util.spec_from_file_location("dailytelegraph1877flora_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [
        (k, [[(ch, _d.KEY.get(ch)) for ch in w.lower() if ch in _d.KEY or ch == "?"] for w in _d.words(v)])
        for k, v in _d.texts("transcription", "txt").items()
    ]


def reading():
    return {k: " ".join(_d.words(v)) for k, v in _d.texts("reading", "md").items()}
