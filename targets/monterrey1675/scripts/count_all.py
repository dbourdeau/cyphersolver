"""SUPERSEDED on 22 Dec 2026: the counted share is scripts/count_keyv5.py. Read share of the monterrey1675 documents counted (20 Dec 2026, second follow-up; 21 Dec: 3 and 17 Jul re-judged with key v5 after M10, 14 Aug stays key v4): every reading listed, counted by
scripts/count_reading.py rules (a departure word or an unread stretch is one hole; a word broken at a line end counts
once per half). Two shares are printed apart: words read from contemporary copies (credited to the September decipherer
and the October copyist) and words read by our key on bare cipher. Usage (from the target folder): python3 -I scripts/count_all.py"""
import subprocess, sys, re
DOCS = [('14 Aug 1675 (Mss/2408 ff. 147r-148r), key v4', 'reading/0814_keyv4_reading.md', 'key'),
        ('3 Jul 1675 (Mss/2410 f. 235r-v), key v4 re-judged with key v5', 'reading/0703_keyv5_reading.md', 'key'),
        ('17 Jul 1675 (Mss/2410 f. 259r-v), key v4 re-judged with key v5', 'reading/0717_keyv5_reading.md', 'key'),
        ('11 Sep 1675, from the contemporary copy', 'reading/0911_copy_reading.md', 'copy'),
        ('9 Oct 1675, from the contemporary copy', 'reading/1009_copy_reading.md', 'copy')]
tot = {'key': [0, 0], 'copy': [0, 0]}
for label, f, kind in DOCS:
    out = subprocess.run([sys.executable, '-I', 'scripts/count_reading.py', f], capture_output=True, text=True, check=True).stdout
    s, d, u = (int(x) for x in re.search(r'strict words (\d+); words with a departure (\d+) .*unread stretches (\d+)', out).groups())
    tot[kind][0] += s; tot[kind][1] += d + u
    print(f'{label} | {s} | {d + u} | {s + d + u} | {s / (s + d + u):.3f}')
for k in ('copy', 'key'):
    s, h = tot[k]; print(f'superseded (hand count, 21 Dec) share {k} | {s} | {h} | {s + h} | {s / (s + h):.3f}')
s = sum(v[0] for v in tot.values()); h = sum(v[1] for v in tot.values())
print(f'superseded (hand count, 21 Dec) total | {s} | {h} | {s + h} | {s / (s + h):.3f}')
print('the counted share is scripts/count_keyv5.py (key v5, judged word by word): 636/810; the copies are shown separately')
