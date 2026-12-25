"""Adapter for docs/_replay.py: each letter's transcription under the table taken from the OTHER letter (decode.py), against the
cipher words of the *_reading.md files. The code does not mark word division; the words are those of the *_words.txt files, so
the figures can be compared with count.py. A word group that stands for a phrase is one word on both sides.

The reading takes the words the other table does not give from the combined table and the clear text of the time, in [ ]. Such a
word holds at least one group without a value, so there is nothing to compare: its groups are passed as one open unit and the word
as a hole."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c, decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key_A.tsv', 'key_B.tsv'], 'transcription': ['A_transcription.txt', 'B_transcription.txt'],
           'reading': ['A_reading.md', 'B_reading.md']}


def mechanical():
    out = []
    for x in 'AB':
        g = [(t, k, v) for _, t, k, v in _d.decode_groups(x) if k != 'switch']
        i, line = 0, []
        for w, n in _c.words(x):
            part = g[i:i + n]; i += n
            if any(v is None for _, _, v in part):
                line.append([('-'.join(t for t, _, _ in part), None)])
            else:
                line.append([(t, _c.norm(v)) for t, _, v in part])
        out.append((x, line))
    return out


def reading():
    out = {}
    for x in 'AB':
        src = open(os.path.join(HERE, x + '_reading.md'), encoding='utf-8').read()
        body = src[src.rindex('⟦') + 1:src.rindex('⟧')]
        toks = re.findall(r'\[[^\]]*\]|[^\s\[\]]+', body)
        line, i = [], 0
        for w, _ in _c.words(x):
            n = len(w.split())
            if toks[i].startswith('['):
                line.append('[...]'); i += 1
            else:
                line.append(_c.norm(''.join(toks[i:i + n]))); i += n
        assert i == len(toks), (x, i, len(toks))
        out[x] = ' '.join(line)
    return out
