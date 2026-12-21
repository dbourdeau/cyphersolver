"""Ms. hebr. oct. 256 f. 55r (catalogue 3700): reciprocal 11-row table of f. 54v with the keyword אליעזר (key.md, decode.py)."""
import os, re
from decode import H1, H2, FOLD, KEY, shift
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.md', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('block'):
            lab, rest = line.strip().split(': ', 1)
            words, i = [], 0
            for w in rest.split('|')[0].split():
                ws = []
                for c in w:
                    f = FOLD.get(c, c); s = shift(KEY[i % 6]); i += 1
                    ws.append((c, H2[(H1.index(f) + s) % 11] if f in H1 else H1[(H2.index(f) - s) % 11]))
                words.append(ws)
            out.append((lab, words))
    return out


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    res, lab = {}, None
    for line in text.split('\n'):
        m = re.match(r'## (block\d)', line)
        if m: lab = m.group(1)
        elif lab and line.startswith('⟦'):
            res[lab] = line.strip('⟦⟧ ')
    return res
