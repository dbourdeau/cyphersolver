"""Compare the two blind copies of 23 Dec 2026 with transcription.txt, word by word (standard library only; writes nothing).
usage: python3 -I targets/vind1647/review/blind2/compare2.py"""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent

def words(path):
    out = {}
    for line in open(path, encoding='utf-8'):
        if not re.match(r'\d\d ', line): continue
        s = re.sub(r'\{[^}]*\}|\[[^\]]*\]', '', line[3:].lower())
        out[line[:2]] = re.sub(r'[,.=]', ' ', s).split()
    return out

t, a, b = words(HERE.parent.parent / 'transcription.txt'), words(HERE / 'copy_a.txt'), words(HERE / 'copy_b.txt')
n = same = 0
for ln in t:
    assert len(t[ln]) == len(a[ln]) == len(b[ln]), ln
    for w, x, y in zip(t[ln], a[ln], b[ln]):
        n += 1; same += w == x == y
        if not w == x == y: print(ln, 'file', w, '| A', x, '| B', y)
print('word pieces %d; the same in the file and both copies: %d' % (n, same))
