"""Our copy (runs.tsv) against the second copy. python3 -I compare.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
rd = lambda p: [l.split('\t') for l in (H / p).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
B = {}
for q in rd('second_copy/numbers.txt'): B.setdefault(q[0], []).append(q)
A = rd('runs.tsv'); n = bad = 0
FULL = {'92.98.97.1o': '92-98-97'}          # the clear "1o" after the run
SPLIT = {'1540': '15-40', '1708': '17-08'}  # typed together
for r in A:
    crop, no = r[2].split('.'); lo, hi = (no.split('-') * 2)[:2]
    b = '-'.join(FULL.get(q[2], q[2]) for q in B[crop][int(lo) - 1:int(hi)])
    for k, v in SPLIT.items(): b = b.replace(k, v)
    a = r[3].split('-'); b = b.split('-'); n += len(a)
    if a != b: bad += 1; print('differs:', r[0], r[1], a, b)
print(f'{len(A)} runs, {n} signs, {bad} runs differ')
