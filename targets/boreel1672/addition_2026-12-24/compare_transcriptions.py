"""python3 compare_transcriptions.py: ../transcription.txt (Brice Dudout) against second_transcription.txt (ajbeling), page by page."""
import re, sys
from pathlib import Path
A = Path(__file__).resolve().parent
sys.path.insert(0, str(A.parent))
import replay
his, ours = {}, {}
for page, line, n, t in replay.numbers(A.parent / 'transcription.txt'):
    if t != '{': his.setdefault(page[1:], []).append((f'{line} no. {n}', t))
for l in (A / 'second_transcription.txt').read_text(encoding='utf-8').splitlines():
    if l[0] != '#':
        p, t = l.split('\t'); ours.setdefault(p.split()[0], []).extend(re.findall(r'\d+[?~]?', re.sub(r'\[[^\]]*\]', ' ', t)))
assert {p: len(v) for p, v in his.items()} == {p: len(v) for p, v in ours.items()}, 'the pages differ in length'
bare = lambda t: t.rstrip('?~')
D = [(p, at, a, b) for p in his for (at, a), b in zip(his[p], ours[p]) if bare(a) != bare(b)]
n = sum(map(len, his.values()))
print(f'{n} numbers, {n - len(D)} the same, {len(D)} different (? = doubtful, ~ = cut by the fold):')
for p, at, a, b in D: print(f'  view 0{p[:3]} {p[3]} {at}: Dudout {a}, second transcription {b}')
