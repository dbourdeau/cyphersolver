"""Adapter for docs/_replay.py: each letter's transcription under the code book (decode.py), against the cipher words of the *_reading.md files.
The code does not mark word division; the words are those of the *_words.txt files, so the figures can be compared with count.py. A group that
stands for a phrase (haer_hoog_mogende) is one word on both sides.

A word in [ ] in the reading is one that the numbers do not give; it is
taken from the clear copy. The groups of such a
word are passed as one open unit and the word as a hole: 57 words, listed with what the book gives by count.py. {+n}, a corrected
figure (slips.tsv), is passed as a marked letter."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c, decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key_book.tsv', 'key.tsv'], 'transcription': [x + '_transcription.txt' for x in _d.LETTERS],
           'reading': [x + '_reading.md' for x in _d.LETTERS]}


def mechanical():
    out = []
    for x in _d.LETTERS:
        k, line = _d.key(x), []
        for w, g in _c.words(x):
            if not _c.read(w, g, k) and not _c.read_with_slip(x, w, g, k):
                line.append([('-'.join(n for _, n, _ in g), None)])
            else:
                line.append([(n if t == '*' else t + n, _c.norm(k[t, n] + e)) for t, n, e in g])
        out.append((x, line))
    return out


def reading():
    out = {}
    for x in _d.LETTERS:
        with open(os.path.join(HERE, x + '_reading.md'), encoding='utf-8') as f:
            text = ''.join(l for l in f if not l.startswith('#'))
        s = re.findall(r'\[[^\]]*\]|(?:\w|\{\+\w+\})+', ' '.join(re.findall(r'⟦(.*?)⟧', text, re.S)))
        s = [w for w in s if not w.startswith('[...')]          # words lost with the paper: no groups, so not in the words file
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
        out[x] = ' '.join(re.sub(r'[a-z0-9éæ]+', lambda m: _c.norm(m[0]), l.lower()) for l in line)
    return out
