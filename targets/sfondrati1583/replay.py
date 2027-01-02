"""Replay for docs/_replay.py: in each folder of SUBS, key.tsv over transcription.txt, against the words of reading.md
(words.tsv, written by decode.py count). A hole is passed as the letters that the key gives there and a w, so that it counts as marked and
the words beside it stay in step. The older texts of this target are not replayed here.
The letters of olivares1585 are added by olivares1585/replay.py."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUBS = ['items_5493', 'items_7_9_15', 'doria1585']
DIVIDED = False
_s = importlib.util.spec_from_file_location('replay_olivares1585', HERE / 'olivares1585' / 'replay.py')
_sub = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_sub)
POLYPHONY = dict(_sub.POLYPHONY)
SOURCES = {'key items_5493': 'items_5493/key.tsv', 'transcription items_5493': 'items_5493/transcription.txt', 'reading items_5493': 'items_5493/reading.md', 'key doria1585': 'doria1585/key.tsv', 'transcription doria1585': 'doria1585/transcription.txt', 'reading doria1585': 'doria1585/reading.md', 'key items_7_9_15': 'items_7_9_15/key.tsv', 'transcription items_7_9_15': 'items_7_9_15/transcription.txt', 'reading items_7_9_15': 'items_7_9_15/reading.md'}
SOURCES.update({k + ' olivares1585': ', '.join('olivares1585/' + x for x in v.split(', ')) for k, v in _sub.SOURCES.items()})


def _mod(sub):
    s = importlib.util.spec_from_file_location('decode_' + HERE.name + '_' + sub.replace('.', 'x').replace('-', '_'), HERE / sub / 'decode.py')
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def mechanical():
    out = []
    for sub in SUBS:
        dec = _mod(sub)
        out += [(d, [[(s, dec.norm(v) or '?') for _, row in rows for s, v, _x in row if v and not v.isdigit()]]) for d, rows in dec.texts().items()]
    return out + [('olivares1585 ' + d, rows) for d, rows in _sub.mechanical()]


def reading():
    out = {}
    for sub in SUBS:
        dec = _mod(sub)
        for l in (HERE / sub / 'words.tsv').read_text(encoding='utf8').splitlines()[1:]:
            d, g, w, s = l.split('\t')
            if g or s == '=':
                out.setdefault(d, []).append(dec.norm(w) if s == '=' else f'[{g}w]')
    return {**{d: ' '.join(ws) for d, ws in out.items()}, **{'olivares1585 ' + d: v for d, v in _sub.reading().items()}}
