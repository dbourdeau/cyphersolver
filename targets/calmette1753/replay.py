"""Adapter for docs/_replay.py. One unit per number (or per word spelled in letters); the value is what the written number gives.

A number listed in slips.tsv has no usable value, because its mark or a figure is wrong or missing in the register: it is passed as an
open sign (None), and the bracketed words that stand for it in the reading are passed as one hole. So the replay tests the words
that the written numbers give; decryption.txt shows what the slips give as they stand, and count.py compares both with the reading.
383 in line 1 is left out: it stands where a letter table begins (353 is meant) and carries no word. So are the
switches (146', 570', 910-). Words that are torn, and the words lost in the tears, are holes on both sides.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import count as C
import decode as D
sys.path.remove(str(HERE))

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key.tsv'], 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def units(doc):
    out, slips = [], C.slips()
    for kind, w in D.words(doc):
        if kind == 'clear' or w[0][1] == '383':
            continue
        if kind == 'gap':
            out += [[('tear', None)]] * w[0][2]
        elif kind == 'torn':
            out += [[(w[0][1], None)]] * len(''.join(v for _, _, v in w).split())
        elif any((l, c) in slips for l, c, _ in w):
            out.append([(w[0][1], None)])
        elif len(w) > 1:
            out.append([(c, v) for _, c, v in w])
        else:
            out += [[(f'{w[0][1]}#{i}' if i else w[0][1], x)] for i, x in enumerate(w[0][2].split())]
    return out


def mechanical():
    return [(doc, units(doc)) for doc in D.DOCS]


def text(doc):
    # words that stand for each hole, in order: the slips of the letter, and one word for each torn place
    s, meant = C.slips(), []
    for kind, w in D.words(doc):
        if kind == 'gap':
            meant += [1] * w[0][2]
        elif kind == 'torn':
            meant += [1] * len(''.join(v for _, _, v in w).split())
        else:
            meant += [len(s[(l, c)]['meant_value'].split()) for l, c, _ in w if (l, c) in s and s[(l, c)]['meant_value'] != 'table switch']

    def holes(m):
        n, k = len(m[1].split()), 0
        while n > 0:
            n -= meant.pop(0)
            k += 1
        assert n == 0
        return ' '.join(['[...]'] * k)
    out = re.sub(r'\[([^\]]*)\]', holes, C.reading(doc))
    assert not meant
    return out


def reading():
    return {doc: text(doc) for doc in D.DOCS}
