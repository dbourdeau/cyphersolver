"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, line by line, against reading.md.
docs/_replay.py compares Latin letters, so key values and reading are both written in one fixed Latin code (LAT, only for the comparison);
p, ch and g of the reading count as b, j and k, the signs they are written with. Traces (#) and the lost letters in [ ] are left out."""
import os, re
from decode import KEY, lines
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
LAT = dict(zip('ابتجحدرزسشصضطعفقكلمنهويثخذظغ', 'a b t g h d r z s c p x q o f y k l m n e w i tz xz dz qz oz'.split()))
LAT.update({'آ': LAT['ا'], 'ی': LAT['ي'], 'ک': LAT['ك'], 'گ': LAT['ك'], 'چ': LAT['ج'], 'پ': LAT['ب']})
POLYPHONY = {}
def mechanical():
    return [(k, [[(t.rstrip('?'), LAT[KEY[t.rstrip('?')]]) for t in v if t not in ('#', '∴')]]) for k, v in lines().items()]
def reading():
    t = re.search(r'<!-- text -->(.*?)<!-- /text -->', open(os.path.join(HERE, 'reading.md'), encoding='utf8').read(), re.S).group(1)
    # a bracket that runs over a line end is closed there and opened again
    out, depth = [], 0
    for c in t:
        if c == '[': depth = 1
        if c == ']': depth = 0
        out.append(']|[' if c == '|' and depth else c)
    parts = re.sub(r'\[\s*\.\.\.\s*\.\.\.\s*\]|\.\.\.', '', ''.join(out)).replace('[]', '').split('|')
    return {k: ''.join(LAT.get(c, c if c in '[] ' else '') for c in p.replace('\n', ' ')) for k, p in zip(lines(), parts)}
