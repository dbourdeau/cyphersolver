"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading_by_key.md. The cipher does not mark the words.
Signs that carry no letters in the letter at hand (alignment.tsv, empty fourth column) are left out. The cipher has one sign
for ij and y, so ij is written y on both sides."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading_by_key.md'}


def rows(f): return [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, f), encoding='utf-8')][1:]


def mechanical():
    K = {r[0]: '' if r[1].startswith('(') else r[1] for r in rows('key.tsv')}
    empty = {(r[0], r[1]) for r in rows('alignment.tsv') if not r[3]}
    out, t, n = [], None, 0
    for l in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if re.match(r'# (96)?N\d', l):
            t, n = l[2:].strip(), 0
            out.append((t, []))
        elif t:
            for s in l.split():
                n += 1
                s = re.sub(r'[_.:;]+$', '', s)
                if (t, str(n)) not in empty:
                    out[-1][1].append([(s, K.get(s))])
    return out


def reading():
    o = {}
    for b in open(os.path.join(HERE, 'reading_by_key.md'), encoding='utf-8').read().split('\n## ')[1:]:
        h, x = b.split('\n', 1)
        t = 'N6PS' if h.startswith('P.S.') else ('96' if ' 1796 ' in h else '') + 'N' + re.match(r'N° (\d+)', h)[1]
        o[t] = x.strip().replace('ij', 'y')
    return o
