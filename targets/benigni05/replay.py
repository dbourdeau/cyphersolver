"""Replay adapter for docs/_replay.py: key.tsv applied to transcription_R4944.txt, compared with reading_R4944.md. Clear text ({...}) is left out on both sides."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_R4944.txt', 'reading': 'reading_R4944.md'}


def key():
    return dict(r.split('\t')[:2] for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if r)


def runs(page):
    t = ''
    for ln in (HERE / 'transcription_R4944.txt').read_text(encoding='utf-8').splitlines():
        if ln.startswith(page): t += ln.split(' ', 1)[1] + '\n'
    t = re.sub(r'\{[^}]*\}', '|', t.replace('=\n', '')).replace('[x]', ' ')
    return [r.split() for r in t.split('|') if r.split()]


def mechanical():
    k = key()
    return [(p, [[(s, k[s]) for s in r] for r in runs(p)]) for p in 'HG']


def reading():
    t = (HERE / 'reading_R4944.md').read_text(encoding='utf-8').split('\n\n', 1)[1]
    a, b = t.split('(page G)')
    return {p: re.sub(r'\(page H\)|\{[^}]*\}', ' ', x) for p, x in (('H', a), ('G', b))}
