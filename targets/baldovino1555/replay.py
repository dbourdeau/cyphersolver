"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against reading.txt.

The cipher runs on (the 6/b null is not a word divider), so words are counted over the reading. Word codes stand for
the word in any inflection the sentence needs (questo/queste, tanto/tanta, quello/quelli); those inflections are
declared below as POLYPHONY. Clear text (in ⟨⟩ in the reading) is left out on both sides.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}
POLYPHONY = {'94.': ['queste'], '74.': ['tanta'], '12.': ['quelli']}


def _key():
    K = {}
    for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        if l.startswith('#') or l.startswith('code\t'):
            continue
        p = l.rstrip('\n').split('\t')
        K[p[0]] = None if p[2] == 'null' else p[1]
    return K


def mechanical():
    K = _key()
    word = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8'):
        if line.startswith('#'):
            continue
        for g in line.rstrip('\n').split('\t', 1)[1].split():
            if g in K and K[g] is None:
                continue                      # null
            word.append((g, K.get(g)))        # None: a code with no key value
    return [('2345', [word])]


def reading():
    txt = open(os.path.join(HERE, 'reading.txt'), encoding='utf8').read()
    txt = '\n'.join(l for l in txt.splitlines() if not l.startswith('#') and not l.startswith('<!--'))
    txt = re.sub(r'⟨[^⟩]*⟩', ' ', txt)
    return {'2345': txt}
