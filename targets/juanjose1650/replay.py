"""Replay for docs/_replay.py: key.tsv over transcription.txt, against the quoted lines (>) of reading.md."""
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
    return [(t, [[u for u in r if u[1] != ''] for _, r in rows]) for t, rows in dec.texts().items()]


def reading():
    out, cur = {}, None
    for l in (HERE / 'reading.md').read_text(encoding='utf8').splitlines():
        if l.startswith('## '):
            cur = l[3:].split(':')[0].strip()
        elif l.startswith('> '):
            out[cur] = out.get(cur, '') + ' ' + l[2:]
    return {k: v.replace('Su Magestad', 'SuMagestad') for k, v in out.items()}    # one sign, one word
