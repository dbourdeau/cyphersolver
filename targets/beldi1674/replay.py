"""Replay adapter for docs/_replay.py: key.tsv applied to transcription.txt, compared with reading.md. Latin letters of the manuscript are clear text."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def key():
    return dict(r.split('\t')[:2] for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if r)


def lines():
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if ln.startswith('P'):
            lid, *t = ln.split()
            yield lid, t


def signs(page):
    k = key()
    for lid, t in lines():
        if lid.startswith(page):
            for s in t:
                b = s.rstrip('?')
                if b.isdigit(): yield b, k.get(b)
                elif b.isalpha(): yield None, b


def mechanical():
    return [(p, [list(signs(p))]) for p in ('P3', 'P1')]


def reading():
    t = (HERE / 'reading.md').read_text(encoding='utf-8').split('(P3)', 1)[1]
    a, b = t.split('(P1)')
    return {'P3': a, 'P1': b}
