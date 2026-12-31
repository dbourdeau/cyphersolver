"""Replay for docs/_replay.py: in each folder of SUBS, key.tsv over transcription.txt, against the words of reading.md
(words.tsv, written by decode.py count). A hole is passed as the letters that the key gives there and a w, so that it counts as marked and
the words beside it stay in step. The older texts of this target are not replayed here.
The letters of doria1577 are added by doria1577/replay.py."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUBS = ['sfondrato1581']
DIVIDED = False
_s = importlib.util.spec_from_file_location('replay_doria1577', HERE / 'doria1577' / 'replay.py')
_sub = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_sub)
POLYPHONY = dict(_sub.POLYPHONY)
SOURCES = {'key sfondrato1581': 'sfondrato1581/key.tsv', 'transcription sfondrato1581': 'sfondrato1581/transcription.txt', 'reading sfondrato1581': 'sfondrato1581/reading.md'}
SOURCES.update({k + ' doria1577': ', '.join('doria1577/' + x for x in v.split(', ')) for k, v in _sub.SOURCES.items()})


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
    return out + [('doria1577 ' + d, rows) for d, rows in _sub.mechanical()]


def reading():
    out = {}
    for sub in SUBS:
        dec = _mod(sub)
        for l in (HERE / sub / 'words.tsv').read_text(encoding='utf8').splitlines()[1:]:
            d, g, w, s = l.split('\t')
            if g or s == '=':
                out.setdefault(d, []).append(dec.norm(w) if s == '=' else f'[{g}w]')
    return {**{d: ' '.join(ws) for d, ws in out.items()}, **{'doria1577 ' + d: v for d, v in _sub.reading().items()}}
