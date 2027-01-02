"""Adapter for docs/_replay.py: the key applied to the telegrams, against the reading.

The cipher runs on without word division, so words are counted over the reading. A word restored by sense ({ })
counts as a marked emendation."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
LETTERS = False
KEYS = {'65_2-p061': 'key_A.tsv', '65_2-p169': 'key_B.tsv'}
SOURCES = {'key': 'key_A.tsv and key_B.tsv', 'transcription': 'transcriptions/65_2-p061 to 65_2-p169.txt', 'reading': 'texts/65_2-p061 to 65_2-p169_reading.md'}


def key(name):
    k = {}
    for l in (H / name).read_text(encoding='utf8').splitlines()[1:]:
        c = l.split('\t')
        if len(c) > 1 and c[1].strip() not in ('', '?'):
            k[c[0].strip().zfill(1 if LETTERS else 2)] = c[1].strip()
    return k


def mechanical():
    out = []
    for t, name in KEYS.items():
        k = key(name)
        text = '\n'.join(l for l in (H / f'transcriptions/{t}.txt').read_text(encoding='utf8').splitlines()
                         if not l.startswith('#'))
        runs = [re.findall('[a-z]', r.lower()) if LETTERS else r.split() for r in re.split(r'\[[^\]]*\]', text)]
        out.append((t, [[(g, k.get(g if LETTERS else g.zfill(2))) for g in r] for r in runs if r]))
    return out


def reading():
    out = {}
    for t in KEYS:
        s = (H / f'texts/{t}_reading.md').read_text(encoding='utf8').split('\n\n', 2)[2]
        out[t] = ' '.join(a or '[%s]' % b.strip('[]{}') for a, b in
                          re.findall('⟦([^⟧]*)⟧|(\\{[^}]*\\}|\\[\\.\\.\\])', s))
    return out
