"""Adapter for docs/_replay.py: the key applied to the telegrams added on 1 January 2027 (t20, t21, t22, t23, t24, t25, t26, t27, t28, t29, t30, t31, t32), against
their readings. The older telegrams of this folder are not replayed here.

The cipher runs on without word division, so words are counted over the reading. A word restored by sense ({ }) or
completed from a clear text of the time (⟨ ⟩) counts as a marked emendation."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
KEYS = {'t20': 'key.tsv',
        't21': 'key.tsv',
        't22': 'key.tsv',
        't23': 'key.tsv',
        't24': 'key_WRQE.tsv',
        't25': 'key-march1917.tsv',
        't26': 'key.tsv',
        't27': 'key.tsv',
        't28': 'key.tsv',
        't29': 'key.tsv',
        't30': 'key.tsv',
        't31': 'key.tsv',
        't32': 'key.tsv'}
SOURCES = {'key': 'key.tsv and key_WRQE.tsv and key-march1917.tsv', 'transcription': 'transcriptions/t20-t32.txt', 'reading': 'texts/t20-t32_reading.md'}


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
        s = s.replace('sobre⟧ {efectivo}', 'sobr⟧{e efectivo}')    # only one e is sent for the two
        out[t] = ' '.join(a or '[%s]' % b.strip('[]{}⟨⟩') for a, b in
                          re.findall('⟦([^⟧]*)⟧|([{⟨][^}⟩]*[}⟩]|\\[\\.\\.\\])', s))
    return out
