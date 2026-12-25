"""Adapter for docs/_replay.py: each letter's transcription under the table taken from the OTHER letter (decode.py), against the
cipher words of the *_reading.md files. The code does not mark word division; the words are those of the *_words.txt files, so
the figures can be compared with count.py. A group that stands for a phrase (haar_hoog_mogende) is one word on both sides.

The reading takes the words the table does not give from the clear copy, in [ ]. Such a word holds at least one group without a
value, so there is nothing to compare: its groups are passed as one open unit and the word as a hole."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c, decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key_1748.tsv', 'key_1750.tsv'], 'transcription': [x + '_transcription.txt' for x in _d.LETTERS],
           'reading': [x + '_reading.md' for x in _d.LETTERS]}


def mechanical():
    out = []
    for x in _d.LETTERS:
        k, line = _d.key(x), []
        for w, g in _c.words(x):
            if any((t, n) not in k for t, n, _ in g):
                line.append([('-'.join(n for _, n, _ in g), None)])
            else:
                line.append([(n if t == '*' else t + n, _c.norm(k[t, n] + e)) for t, n, e in g])
        out.append((x, line))
    return out


def reading():
    out = {}
    for x in _d.LETTERS:
        s, i, line = re.findall(r'\[|\]|\w+', _c.spans(x)), 0, []
        for w, _ in _c.words(x):          # the words of the reading, phrases joined; a word in [ ] is a hole
            n, hole = w.count('_') + 1, s[i] == '['
            part = s[i + hole:i + hole + n]
            i += n + 2 * hole
            line.append('[...]' if hole else _c.norm(''.join(part)))
        assert i == len(s)
        out[x] = ' '.join(line)
    return out
