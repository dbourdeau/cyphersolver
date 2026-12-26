"""Adapter for docs/_replay.py: each transcription under the code book (decode.py), against the cipher words of the *_reading.md files.
The code does not mark word division; the words are those of the *_words.txt files, so the figures can be compared with count.py. A number that
stands for a phrase is one word on both sides.

A word in [ ] in the reading is one that the numbers do not give. Its groups are passed as one open unit and the word as a hole."""
import itertools, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c, decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key.tsv'], 'transcription': [x + '_transcription.txt' for x in _d.LETTERS],
           'reading': [x + '_reading.md' for x in _d.LETTERS]}


def mechanical():
    k, sl, out = _d.key(), _c.slips(), []
    for x in _d.LETTERS:
        line = []
        for i, (w, g) in enumerate(_c.words(x), 1):
            f = [y[0] for y in g]
            name = lambda y: y[0] + ' ' + y[1]
            if not _c.read(w, g, k) or i in sl.get(x, []):
                line.append([('-'.join(name(y) for y in f if y) or 'lost', None)])
                continue
            v = next(c for c in itertools.product(*[_d.values(k, y) for y in f]) if _c.norm(''.join(c)) == _c.norm(w))
            line.append([(name(y), _c.norm(z)) for y, z in zip(f, v)])
        out.append((x, line))
    return out


def reading():
    out = {}
    for x in _d.LETTERS:
        s = re.findall(r'\[[^\]]*\]|[^\s\[\]()]+', _c.spans(x))
        s = [t for t in s if t[0] == '[' or _c.norm(t)]
        i, line = 0, []
        for w, _ in _c.words(x):          # the words of the reading, phrases joined
            if s[i][0] == '[':
                line.append('[...]')
                i += 1
                continue
            a = ''
            while a != _c.norm(w):
                a += _c.norm(s[i])
                i += 1
            line.append(a)
        assert i == len(s), x
        out[x] = ' '.join(line)
    return out
