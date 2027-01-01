#!/usr/bin/env python3
"""Sets the bold (cipher) text of reading.md against words.tsv, word by word.   python controls/check_reading.py   Standard library only."""
import re, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent.parent


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    return re.sub(r'(.)\1+', r'\1', re.sub(r'm(?=[bp])', 'n', s.replace('v', 'u').replace('j', 'i').replace('y', 'i')))


text = (H / 'reading.md').read_text(encoding='utf-8').split('## Text', 1)[1]
text = re.sub(r'\[Margin:[^\]]*\]|\[Foot[^\]]*\]|\[On the back[^\]]*\]', ' ', text)
bold = ' '.join(re.findall(r'\*\*(.+?)\*\*', text, re.S)).replace('[...]', 'HOLE').replace('[?', ' ').replace(']', ' ')
a = ['' if w.strip('.,:;') == 'HOLE' else norm(w) for w in re.findall(r'[^\s]+', bold)]
b = []
for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    w = l.split('\t')
    b += [(w[0], '' if x == '[?]' else norm(x)) for x in w[1].split()]
for i, (x, (at, y)) in enumerate(zip(a, b)):
    if x != y:
        raise SystemExit(f'difference at word {i}, line {at}: reading {x!r}, words.tsv {y!r}')
assert len(a) == len(b), (len(a), len(b))
print(f'{len(a)} words, the same in reading.md and words.tsv')
