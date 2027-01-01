"""Replay for docs/_replay.py: the key over the transcriptions, against reading_NNN.md.
decode.py count has already set every word of the reading against the key's output, so a hole is passed as the letters that the key gives there
and a w: it counts as marked, and the words beside it stay in step. A sign with no value, or a hole that is a figure, is passed as an unread hole."""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + HERE.name, HERE / 'decode.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)
DIVIDED = False
POLYPHONY = {}
SPLIT = {'125': ('_mil', 'o_breca'), '136': ('_quel', '_dinario', '_uicio'), '144': ('cuy__',)}
SOURCES = {'key': '../mendoza1581/key.tsv, ../mendoza1581/key-additions.tsv, ../mendoza1582/key-additions.tsv', 'transcription': 'transcription_NNN.txt', 'reading': 'reading_NNN.md'}


def mechanical():
    return [(n, [[(s, None if v is None else dec.fold(v)) for s, v in row if v != ''] for _, row in dec.lines(n)]) for n in dec.LETTERS]


def reading():
    out = {}
    for n in dec.LETTERS:
        ws = []
        for w, (r, hole) in zip(dec.words(n), dec.reading(n)):
            raw = w.lstrip('?^')
            if not hole:
                ws.append(dec.fold(r))
            elif raw.isdigit():
                ws.append('[...]')
            elif n in SPLIT and raw in SPLIT[n]:      # signs with a value beside one without: each part is passed by itself
                ws += [f'[{dec.fold(x)}w]' if x != '_' else '[...]' for x in re.split('(_)', raw) if x]
            else:
                ws.append('[...]' if '_' in raw else f'[{dec.fold(raw)}w]')
        out[n] = ' '.join(ws)
    return out
