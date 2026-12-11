"""Check reading.txt against runs.txt letter for letter and count words (read / holes)."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
runs = [l.rstrip('\n').split('|') for l in open(os.path.join(here, 'runs.txt'), encoding='utf-8')]
rd = [l.rstrip('\n').split('|') for l in open(os.path.join(here, '../reading.txt'), encoding='utf-8')
      if l.strip() and not l.startswith('#')]
assert len(runs) == len(rd), (len(runs), len(rd))
tot = holes = 0; bad = 0; letters_read = letters_all = 0
for (p, r, s), (p2, r2, w) in zip(runs, rd):
    assert (p, r) == (p2, r2), (p, r, p2, r2)
    words = w.split()
    joined = ''.join(x.lstrip('*=') for x in words)
    if joined != s:
        bad += 1; print('MISMATCH', p, r, '\n ', s, '\n ', joined)
    for x in words:
        if x.startswith('='): continue
        tot += 1
        if x.startswith('*'): holes += 1
print('runs %d, mismatches %d' % (len(runs), bad))
print('cipher words %d, holes %d, read %d (%.1f%%)' % (tot, holes, tot - holes, 100.0 * (tot - holes) / tot))
