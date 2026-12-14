"""Count cipher words and holes in reading_C_pages.txt (words in [brackets] are holes). Run from the repo root."""
import re, sys
from collections import defaultdict
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'reading_C_pages.txt'
tot = defaultdict(lambda: [0, 0]); sysname = None
for line in f.read_text(encoding='utf-8').splitlines():
    if line.startswith('== '):
        sysname = line[3:]; continue
    if not line.strip() or line.startswith('#'):
        continue
    page, _, words = [x.strip() for x in line.split('|')]
    w = re.findall(r'\[[^\]]*\]|\S+', words)
    holes = sum(1 for x in w if x.startswith('['))
    for k in (page.split('+')[0], sysname, 'all'):
        tot[k][0] += len(w); tot[k][1] += holes
for k, (n, h) in tot.items():
    print(f'{k:22s} {n - h:4d} read of {n:4d} cipher words, {h:3d} holes ({(n - h) / n:.1%})')
