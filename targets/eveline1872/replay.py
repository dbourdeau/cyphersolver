"""Adapter for docs/_replay.py: key.json (5-column vertical word transposition + Fraktur consonant-ligature word reversal) across all three April 1872 Eveline/Allan notices."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.json",
    "transcription": "transcription_1872-04-06.txt, transcription_1872-04-09.txt, transcription_1872-04-13.txt",
    "reading": "reading_1872-04-06.md, reading_1872-04-09.md, reading_1872-04-13.md",
}

_spec = importlib.util.spec_from_file_location("eveline1872_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    out = []
    for n in _d.NOTICES:
        rows, _ = _d.untranspose(n)
        out.append((n, [[(_d.strip_punct(cw), _d.strip_punct(pt))] for _, _, cw, pt in rows]))
    return out


def reading():
    return {n: " ".join(_d.load_reading_words(n)) for n in _d.NOTICES}
