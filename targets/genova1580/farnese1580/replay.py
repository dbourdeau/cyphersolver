"""Replay for docs/_replay.py: key.tsv over transcription.txt, against the words of reading.md (words.tsv, written by decode.py count).
A hole is passed as the letters that the key gives there and a w, so that it counts as marked and the words beside it stay in step.
A word left out by the writer has no signs and is skipped."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + HERE.name, HERE / 'decode.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    return [(d, [[(s, dec.norm(v) or '?') for _, row in rows for s, v, _x in row if v]]) for d, rows in dec.texts().items()]


def reading():
    out = {}
    for l in (HERE / 'words.tsv').read_text(encoding='utf8').splitlines()[1:]:
        d, g, w, s = l.split('\t')
        if s != '+' and (g or s == '='):
            out.setdefault(d, []).append(dec.norm(w) if s == '=' else f'[{g}w]')
    return {d: ' '.join(ws) for d, ws in out.items()}
