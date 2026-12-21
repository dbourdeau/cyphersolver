"""Lockhart to Thurloe, Paris, 31 Mar / 10 Apr 1658 (catalogue 10725): numbers for letters, syllables and places; key.tsv."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    rows = open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]
    return {r.split('\t')[0]: r.split('\t')[1] for r in rows if r}


def mechanical():
    K = _key()
    out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('run'):
            lab, rest = line.strip().split(': ', 1)
            groups = rest.split('|')[0].split()
            out.append((lab, [[(g, K.get(g)) for g in groups]]))
    return out


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    res, lab = {}, None
    for line in text.split('\n'):
        m = re.match(r'## (run\d)', line)
        if m: lab = m.group(1)
        elif lab and line.startswith('⟦'):
            res[lab] = line.strip('⟦⟧ ')
    return res


