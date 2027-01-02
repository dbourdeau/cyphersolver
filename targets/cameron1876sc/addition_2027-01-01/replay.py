"""Adapter for docs/_replay.py: ../addition_2026-12-31/key.tsv on transcription.txt against reading.md."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "../addition_2026-12-31/key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

_spec = importlib.util.spec_from_file_location("cam1876sc_add2_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    key = _d.load_key()
    words = [[(c, key[c]) for c in w if c.isalpha()] for l in _d.body("transcription.txt") for w in l.split()]
    return [(_d.DOC, words)]


def reading():
    raw = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^##\s+(\S+)\s*\n\n([^\n]+)", raw, re.M)}
