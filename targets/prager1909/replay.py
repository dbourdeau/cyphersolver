"""Adapter for docs/_replay.py: key.tsv on transcription_<date>.txt against reading_<date>.md.

Clear text in { } is omitted on both sides (matching decode.py). DIVIDED is False because two notices
(1909-03-18 'mich liebst' and 1909-04-21 'an alle') print two adjacent cipher words without a dash."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {"key": "key.tsv", "transcription": "transcription_<date>.txt", "reading": "reading_<date>.md"}

_spec = importlib.util.spec_from_file_location("prager1909_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    out = []
    for d in _d.DATES:
        words = [[(t, _d.KEY.get(t)) for t in toks] for _, toks, _ in _d.cipher_runs(d)]
        out.append((d, words))
    return out


def reading():
    return {d: " ".join(w for seg in _d.reading_runs(d) for w in seg) for d in _d.DATES}
