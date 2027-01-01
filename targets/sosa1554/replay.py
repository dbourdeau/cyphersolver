"""Replay for docs/_replay.py: in each folder of SUBS, key.tsv over transcription.txt, against the words of reading.md
(words.tsv, written by decode.py count). A hole is passed as the letters that the key gives there and a w, so that it counts as marked and
the words beside it stay in step. The older texts of this target are not replayed here."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUBS = ['letters2-5']  # guerra1555/ has its own decode.py, which checks every word against its key
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key letters2-5': 'letters2-5/key.tsv', 'transcription letters2-5': 'letters2-5/transcription.txt', 'reading letters2-5': 'letters2-5/reading.md'}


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
    return out


def reading():
    out = {}
    for sub in SUBS:
        dec = _mod(sub)
        for l in (HERE / sub / 'words.tsv').read_text(encoding='utf8').splitlines()[1:]:
            d, g, w, s = l.split('\t')
            if g or s == '=':
                out.setdefault(d, []).append(dec.norm(w) if s == '=' else f'[{g}w]')
    return {d: ' '.join(ws) for d, ws in out.items()}
