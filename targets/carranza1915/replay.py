"""Adapter for docs/_replay.py: the "lunes" letter pairs on the cable of F. S. Elías, 1 January 1915, against its reading.
The other telegrams of this folder have their own scripts (decode_*.py) and are not replayed here."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_elias_1915-01-01.txt', 'reading': 'reading_elias_1915-01-01.md'}


def mechanical():
    line = next(l for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines() if '"lunes"' in l)
    k = {}
    for a, b in re.findall(r'\b([a-z])-([a-z])\b', line.split('\t')[2].split('(')[0]):
        k[a], k[b] = b, a
    text = '\n'.join(l for l in (H / SOURCES['transcription']).read_text(encoding='utf8').splitlines() if not l.startswith('#'))
    runs = [[c for c in r.lower() if c.isalpha()] for r in re.split(r'\{[^}]*\}', text)]
    return [('elias', [[(c, k.get(c)) for c in r] for r in runs if r])]


def reading():
    s = (H / SOURCES['reading']).read_text(encoding='utf8').split('\n\n', 2)[2]
    return {'elias': ' '.join(a or '[%s]' % b.strip('[]{}⟨⟩') for a, b in
                              re.findall('⟦([^⟧]*)⟧|([{⟨][^}⟩]*[}⟩]|\\[\\.\\.\\])', s))}
