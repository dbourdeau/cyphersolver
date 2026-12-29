"""Adapter for docs/_replay.py: each letter's transcription under the values that the OTHER letters give (decode.py), against the cipher words
of the *_reading.md files. The code does not mark word division; the words are those of the *_words.txt files, so the figures can be compared
with count.py. A group that stands for a phrase (haar_hoog_mogende) is one word on both sides.

The reading brackets every word that the other letters' values do not give. Such a word is a hole: its groups are passed as one open unit."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c, decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key.tsv'], 'transcription': [x + '_transcription.txt' for x in _d.LETTERS],
           'reading': [x + '_reading.md' for x in _d.LETTERS]}


def mechanical():
    out = []
    for x in _d.LETTERS:
        k, line = _d.key(x), []
        for w, g in _c.words(x):
            if _c.read(w, g, k):
                units = [(n if t == '*' else t + n, _c.norm(k[t, n] + e)) for t, n, e in g]
                joined = _c.norm(''.join(k[t, n] + e for t, n, e in g))
                if ''.join(v for _, v in units) != joined:
                    units = [('-'.join(u for u, _ in units), joined)]
                line.append(units)
            else:
                line.append([('-'.join(n for _, n, _ in g), None)])
        out.append((x, line))
    return out


def reading():
    out = {}
    for x in _d.LETTERS:
        s, i, line = re.findall(r'\[|\]|[\w…]+', _c.spans(x)), 0, []
        for w, _ in _c.words(x):          # the words of the reading, phrases joined; a word in [ ] is a hole
            if s[i] == '[':
                i = s.index(']', i) + 1
                line.append('[...]')
            else:
                n = w.count('_') + 1
                line.append(_c.norm(''.join(s[i:i + n])))
                i += n
        assert i == len(s), (x, i, len(s))
        out[x] = ' '.join(line)
    return out
