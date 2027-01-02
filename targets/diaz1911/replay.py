"""Adapter for docs/_replay.py: the key applied to the telegrams added in January 2027 (t24 to t27), against
their readings. The older telegrams of this folder are not replayed here.

The cipher runs on without word division, so words are counted over the reading. A word restored by sense ({ }) or
completed from a clear text of the time (⟨ ⟩) counts as a marked emendation."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
KEYS = {'t24': 'key.tsv',
        't25': 'key.tsv',
        't26': 'key.tsv',
        't27': 'key.tsv'}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcriptions/t24-t27.txt', 'reading': 'texts/t24-t27_reading.md'}


def key(name):
    k = {}
    for l in (H / name).read_text(encoding='utf8').splitlines():
        c = l.split('\t')
        if len(c) > 1 and c[0].strip().isdigit() and c[1].strip() not in ('', '?'):
            k[int(c[0])] = c[1].strip()
    if 0 in k:
        k.setdefault(100, k[0])
    return k


def mechanical():
    out = []
    for t, name in KEYS.items():
        k = key(name)
        text = '\n'.join(l for l in (H / f'transcriptions/{t}.txt').read_text(encoding='utf8').splitlines()
                         if not l.startswith('#'))
        runs = [r.split() for r in re.split(r'\[[^\]]*\]', text) if r.split()]
        out.append((t, [[(g, k.get(int(g)) if g.isdigit() else None) for g in r] for r in runs]))
    return out


def reading():
    out = {}
    for t in KEYS:
        s = (H / f'texts/{t}_reading.md').read_text(encoding='utf8').split('\n\n', 2)[2]
        out[t] = ' '.join(a or '[%s]' % b.strip('[]{}⟨⟩') for a, b in
                          re.findall('⟦([^⟧]*)⟧|([{⟨][^}⟩]*[}⟩]|\\[\\.\\.\\])', s))
    return out
