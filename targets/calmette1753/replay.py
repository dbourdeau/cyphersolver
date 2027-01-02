"""Adapter for docs/_replay.py. One unit per number (or per word spelled in letters); the value is what the written number gives.

A number listed in slips.tsv has no usable value, because its mark or a figure is wrong or missing in the register: it is passed as an
open sign (None), and the bracketed words that stand for it in the reading are passed as one hole. So the replay tests the words
that the written numbers give; decryption.txt shows what the slips give as they stand, and count.py compares both with the reading.
383 in line 1 is left out: it stands where a letter table begins (353 is meant) and carries no word. So is the switch 146'.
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


def mechanical():
    out, slips = [], C.slips()
    for w in D.words():
        if w[0][1] is None or w[0][1] == '383':
            continue
        if any((l, c) in slips for l, c, _ in w):
            out.append([(w[0][1], None)])
        elif len(w) > 1:
            out.append([(c, v) for _, c, v in w])
        else:
            out += [[(f'{w[0][1]}#{i}' if i else w[0][1], x)] for i, x in enumerate(w[0][2].split())]
    return [('calmette-1753aug28', out)]


def reading():
    text = ' '.join(re.findall(r'⟦(.*?)⟧', (HERE / 'reading.md').read_text(encoding='utf-8'), flags=re.S))
    meant = [len(r['meant_value'].split()) for r in C.slips().values() if r['meant_value'] != 'table switch']

    def holes(m):
        n, k = len(m[1].split()), 0
        while n > 0:
            n -= meant.pop(0)
            k += 1
        assert n == 0
        return ' '.join(['[...]'] * k)
    text = re.sub(r'\[([^\]]*)\]', holes, text)
    assert not meant
    return {'calmette-1753aug28': text}
