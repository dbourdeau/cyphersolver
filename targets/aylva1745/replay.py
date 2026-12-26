"""Adapter for docs/_replay.py: each transcription under the code book (decode.py), against the cipher words of the *_reading.md files.
The code does not mark word division; the words are those of the *_words.txt files, so the figures can be compared with count.py. A number that
stands for a phrase is one word on both sides.

A word in [ ] in the reading is one that the numbers do not give; it is taken from the clear copy. Its groups are passed as one open unit and the
word as a hole. {+x}, a corrected figure (slips.tsv), is passed as a marked letter."""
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
    k, out = _d.key(), []
    for x in _d.LETTERS:
        line = []
        for w, g in _c.words(x):
            f = [y[0] for y in g]
            if not _c.read(w, g, k) and not _c.read_with_slip(x, w, g, k):
                line.append([('-'.join(y[0] + y[1] for y in f) or 'lost', None)])
            else:
                line.append([(y[0] + y[1], _c.norm(y[3] + k[y[:2]] + y[2], False)) for y in f])
        out.append((x, line))
    return out


def reading():
    out = {}
    for x in _d.LETTERS:
        with open(os.path.join(HERE, x + '_reading.md'), encoding='utf-8') as f:
            text = ''.join(l for l in f if not l.startswith('#'))
        s = re.findall(r'\[[^\]]*\]|(?:\w|\{\+\w+\})+', ' '.join(re.findall(r'⟦(.*?)⟧', text, re.S)))
        i, line = 0, []
        for w, _ in _c.words(x):          # the words of the reading, phrases joined
            if s[i][0] == '[':
                line.append('[...]')
                i += 1
                continue
            n = 1 + w.count('_')
            line.append(re.sub(r'\{\+(\w+)\}', r'[\1]', ''.join(s[i:i + n])))
            i += n
        assert i == len(s)
        out[x] = ' '.join(re.sub(r'[a-z0-9éæ]+', lambda m: _c.norm(m[0], False), l.lower()) for l in line)
    return out
