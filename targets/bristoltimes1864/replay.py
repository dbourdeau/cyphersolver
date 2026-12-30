"""Adapter for docs/_replay.py: key.tsv on the three Bristol Times 1864 notices."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1864-03-05.txt, transcription_1864-04-09.txt, transcription_1864-06-11.txt",
    "reading": "reading_1864-03-05.md, reading_1864-04-09.md, reading_1864-06-11.md",
}

_spec = importlib.util.spec_from_file_location("bristoltimes1864_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [
        (k, [[(ch, _d.KEY.get(ch)) for ch in w.lower() if ch in _d.KEY] for w in _d.words(v)])
        for k, v in _d.texts("transcription", "txt").items()
    ]


def reading():
    return {k: " ".join(_d.words(v)) for k, v in _d.texts("reading", "md").items()}
