"""Applies a decisions file (img, side, line, before, after, source) to a settled transcription, as done by hand for
13 Sep 1673 on 22 Dec 2026 (transcription/0913_decisions_2026-12-22.tsv: the five fifth-round third calls its reading used).
"before" names the group and where it stands ("ld (after 12)", "14 (eighth group, before on)"); the place must be unique.
Usage: python3 -I scripts/apply_decisions.py SETTLED.tsv DECISIONS.tsv > OUT.tsv"""
import re, sys
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8')]
for d in [l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf-8')][1:]:
    if len(d) < 5: continue
    img, side, line, before, after = d[:5]
    old = before.split()[0]
    a = re.search(r'after (\S+?)\)?(?:,|\)|$)', before); b = re.search(r'before (\S+?)\)?(?:,|\)|$)', before)
    r = next(r for r in rows if len(r) > 3 and r[0] == img and r[1] == side and r[2] == line)
    t = r[3].split(' ')
    P = {'.', ',', ':', ';', '=', '-', '(', ')'}
    prev = lambda i: next((t[j] for j in range(i - 1, -1, -1) if t[j] not in P), None)   # neighbours skip punctuation
    nxt = lambda i: next((t[j] for j in range(i + 1, len(t)) if t[j] not in P), None)
    hits = [i for i, x in enumerate(t) if x == old and (not a or prev(i) == a.group(1)) and (not b or nxt(i) == b.group(1))]
    assert len(hits) == 1, (d, hits)
    t[hits[0]] = after; r[3] = ' '.join(t)
sys.stdout.write(''.join('\t'.join(r) + '\n' for r in rows))
