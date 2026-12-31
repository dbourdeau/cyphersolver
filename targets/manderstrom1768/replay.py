"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against reading.txt.

Three-digit groups are syllables, letters or person codes (key.tsv); 000, 0x0, x0x and xxx separate words, so words
are counted over the cipher words. The marks "a. C." and "a. C. D. u", written among the numbers, are passed through as
anchor text and not counted.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}
POLYPHONY = {'909': ['wa']}
SEPS = {'000', '0x0', 'x0x', 'xxx'}


def mechanical():
    K = {}
    for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        if l.startswith('#'):
            continue
        c, v = l.rstrip('\n').split('\t')[:2]
        K[c] = v.replace('*', '') or None
    words, word = [], []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8'):
        if line.startswith('#'):
            continue
        for t in line.rstrip('\n').split('\t')[1].split():
            if t in SEPS:
                if word:
                    words.append(word)
                word = []
            elif t[:3].isdigit():
                word.append((t[:3], K.get(t[:3])))
            else:
                if word:
                    words.append(word)
                words.append([(None, t)])
                word = []
    if word:
        words.append(word)
    return [('00040R', words)]


def reading():
    txt = open(os.path.join(HERE, 'reading.txt'), encoding='utf8').read()
    txt = '\n'.join(l for l in txt.splitlines() if not l.startswith(('#', '<!--')))
    txt = txt.replace('⟨a. C.⟩', 'a. C.').replace('⟨a. C. D. u⟩', 'a. C. D. u')
    return {'00040R': txt}
