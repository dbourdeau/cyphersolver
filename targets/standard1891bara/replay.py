"""Adapter for docs/_replay.py: word-length-indexed key.tsv on standard1891bara."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1891-05-16.txt, transcription_1891-09-22.txt, transcription_1891-09-26.txt, transcription_1892-09-10.txt",
    "reading": "reading_1891-05-16.md, reading_1891-09-22.md, reading_1891-09-26.md, reading_1892-09-10.md",
}

_spec = importlib.util.spec_from_file_location("standard1891bara_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    out = []
    for k, v in _d.texts("transcription", "txt").items():
        wlist = []
        for w in _d.words(v):
            aw = _d.alpha_only(w).lower()
            L = len(aw)
            wlist.append([(f"{L}/{ch}", _d.KEY.get(f"{L}/{ch}")) for ch in aw])
        out.append((k, wlist))
    return out


def reading():
    return {k: " ".join(_d.words(v)) for k, v in _d.texts("reading", "md").items()}
