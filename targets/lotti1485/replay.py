"""Catalogue 2558 (lotti1485): sign cipher of Luigi Lotti, 1485; key.tsv on transcription.txt, compared with reading.md."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    rows = open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]
    return {r.split('\t')[0]: (r.split('\t')[1] or None) for r in rows if r}


def mechanical():
    K = _key(); out = []
    for raw in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        raw = raw.rstrip('\n')
        if not raw or raw.startswith('#'):
            continue
        lab, rest = raw.split(': ', 1)
        words, cur = [], []
        for t in re.findall(r'"[^"]*"|\S+', rest):
            if t.startswith('"') or t == '|':
                if cur: words.append(cur); cur = []
                if t.startswith('"'):
                    words.append([(None, t.strip('"').replace('_', ' '))])
            else:
                cur.append((t, K.get(t)))
        if cur: words.append(cur)
        out.append((lab, words))
    return out


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    res, lab = {}, None
    for line in text.split('\n'):
        m = re.match(r'## ((?:d11|slip)\.L\d+)', line)
        if m: lab = m.group(1)
        elif lab and line.startswith('⟦'):
            res[lab] = line.strip('⟦⟧ ')
    return res
