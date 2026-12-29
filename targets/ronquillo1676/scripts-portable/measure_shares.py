"""Read share of R982 and R984, before and after the v2 reading, with share() of research/reading_audit/v10_relabel.py.

    python scripts-portable/measure_shares.py

share() returns (words read, holes, doubtful words) of the "## Reading" section; share = read / (read + holes).
It leaves {word} standing as a word and does not see ‹code›, so the marks of read/R98x_v2.md are first turned into
the older marks it knows: ‹code› -> [...], and a {probable} word -> [?word] in the columns where it is a hole.
"""
import importlib.util, pathlib, re, sys
from unittest.mock import MagicMock
T = pathlib.Path(__file__).resolve().parents[1]
ROOT = T.parents[1]
try: import numpy
except ImportError: sys.modules['numpy'] = MagicMock()       # imported by lang/lm.py, not used by share()
sp = importlib.util.spec_from_file_location('v10', ROOT / 'research' / 'reading_audit' / 'v10_relabel.py')
v10 = importlib.util.module_from_spec(sp); sp.loader.exec_module(v10)
hole = lambda m: '[?' + m.group(1) + ']'
word = lambda m: m.group(1)


def count(text, probable=word, single=word, more=(), clear=True):
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    if not clear: text = re.sub(r'⟨[^⟩]*⟩', '', text)
    for w in more: text = text.replace('{' + w + '}', '[?' + w + ']')
    text = re.sub(r'‹[^›]*›s?', '[...]', text)
    text = re.sub(r'\{([^}]*)\}†', single, text)
    text = re.sub(r'\{([^}]*)\}', probable, text)
    w, h, d = v10.share(text)
    return w, h + d


show = lambda c: f'{c[0]} / {c[1]} = {c[0] / sum(c):.3f}'
print('words read / holes = share')
for r, weak in (('R982', ()), ('R984', ('ni', 'hermana'))):
    old = (T / 'read' / f'{r}_reading.md').read_text(encoding='utf8')
    new = (T / 'read' / f'{r}_v2.md').read_text(encoding='utf8')
    b = count(new, hole, hole)
    print(r)
    print('  a  before                                        ', show(count(old)))
    print('  b  v2, probable words are holes                  ', show(b))
    print('  c  v2, probable words counted as read            ', show(count(new)))
    print('  d  as c, one-reader words (†) are holes          ', show(count(new, single=hole)))
    if weak: print('  d2 as d, and', ', '.join(weak), 'are holes             ', show(count(new, single=hole, more=weak)))
    print('  b2 as b, without the clear opening words         ', show(count(new, hole, hole, clear=False)))
    if r == 'R982': print('  b3 as b, opening signs M and 491 as two holes    ', show((b[0], b[1] + 2)))
