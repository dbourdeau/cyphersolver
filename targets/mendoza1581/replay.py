"""Replay for docs/_replay.py: key.tsv and key-additions.tsv over the three transcriptions, against reading_NNN.md.
decode.py count has already set every word of the reading against the key's output, so a hole is passed as the letters that the key gives there
and a w: it counts as marked, and the words beside it stay in step. The code 107 has no value and is passed as an unread hole."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + HERE.name, HERE / 'decode.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv, key-additions.tsv', 'transcription': 'transcription_NNN.txt', 'reading': 'reading_NNN.md'}


def mechanical():
    return [(n, [[(s, None if v is None else dec.fold(v)) for s, v in row if v != ''] for _, row in dec.lines(n)]) for n in dec.LETTERS]


def reading():
    out = {}
    for n in dec.LETTERS:
        ws = []
        for w, (r, hole) in zip(dec.words(n), dec.reading(n)):
            raw = w.lstrip('?^')
            ws.append(dec.fold(r) if not hole else '[...]' if '_' in raw else f'[{dec.fold(raw)}w]')
        out[n] = ' '.join(ws)
    return out
