"""Adapter for docs/_replay.py: phase-tagged key.tsv on transcription_1890-12-05.txt."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_1890-12-05.txt",
    "reading": "reading_1890-12-05.md",
}

_spec = importlib.util.spec_from_file_location("standard1890zit_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    out = []
    for k, v in _d.texts("transcription", "txt").items():
        ws = []
        for w, phase in _d.word_phases(_d.words(v)):
            ws.append([(f"{phase}/{ch}", _d.KEY.get(f"{phase}/{ch}")) for ch in w.lower() if f"{phase}/{ch}" in _d.KEY])
        out.append((k, ws))
    return out


def reading():
    return {k: " ".join(_d.words(v)) for k, v in _d.texts("reading", "md").items()}
