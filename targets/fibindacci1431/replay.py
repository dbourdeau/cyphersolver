"""Adapter for docs/_replay.py: key.tsv on transcription_<id>.txt against reading_<id>.md.

The cipher has no word division, so words are counted over the words of the reading. Nulls, dividers and clear text are
left out. In the reading, {+x} (a letter the signs do not give) and [?word] (a word that is not settled) are the marks.
Given as open signs, because the reading does not settle them: the fork drawn like the key's second L, the fork at a
place marked [?per], and the pair of dots in R3767 (a null in the key, perhaps a there).
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ('R3764', 'R3767', 'R3768')
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_<id>.txt', 'reading': 'reading_<id>.md'}


def _lines(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [m.groups() for m in (re.match(r'(P\dL\d+)\s*(.*)$', l.rstrip('\n')) for l in f) if m]


def _key():
    key = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        for l in f:
            if l.startswith(('#', 'value\t')) or not l.strip():
                continue
            v, g = l.rstrip('\n').split('\t')[:2]
            key.setdefault(g, '' if v == 'NULL' else v.lower())
    return key


def mechanical():
    key, out = _key(), []
    for d in DOCS:
        units, open_per = [], {n for n, t in _lines(f'reading_{d}.md') if '[?per]' in t}
        for n, text in _lines(f'transcription_{d}.txt'):
            for t in re.sub(r'\{[^}]*\}|\([^)]*\)', ' ', text).split():
                g = t.lstrip('^').rstrip('?')
                v = key.get(g)
                if g == 'lambda' or (g == 'hbar' and n in open_per) or (g == 'dots2' and d == 'R3767'):
                    v = None
                if g in (',', '/', '.', '') or v == '':
                    continue
                units.append((g, v))
        out.append((d, [units]))
    return out


def reading():
    out = {}
    for d in DOCS:
        s = ' '.join(t for _, t in _lines(f'reading_{d}.md'))
        s = re.sub(r'-\s+-', '', s)
        s = re.sub(r'\{(?!\+)[^}]*\}', ' ', s)
        s = re.sub(r'\[\.\.\.\]|\[\?per\]|\{\+per\}', ' [..] ', s).replace('[?', '[')
        out[d] = re.sub(r'\{\+([^}]*)\}', r'[\1]', s)
    return out
