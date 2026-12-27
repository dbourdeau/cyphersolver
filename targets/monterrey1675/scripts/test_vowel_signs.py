"""monterrey1675, 26 Dec 2026: two tests of the signs that are not code words.
Part 1, vowel signs: verification/PREDICTION_1675_vowels.md names twelve translated places where the translation wants o (cross
with two bars) or i (cross with one bar). The old transcription wrote both as "+". Reader V1, who had neither key nor text, counted
the bars (V1.tsv: cross1, cross2).
Part 2, repeat sign N: at every translated place, does the translation want the value of the group before a second time?
Usage (from the target folder): python3 -I scripts/test_vowel_signs.py"""
import re
R = 'transcription/reread_2026-12-26/'
WANT = [('164L', 10, 'bex', 2, 'considero'), ('239R', 14, 'bex', 2, 'considero'), ('240R', 5, '101', 2, 'embaxador'), ('153R', 28, '33', 1, 'quien'),
        ('153R', 30, 'z', 1, 'quiere'), ('240L', 23, 'z', 1, 'quietud'), ('240L', 28, '33', 1, 'qui(en)'), ('233R', 25, '33', 1, 'quiere'),
        ('174R', 25, 'z', 1, 'qui(en)'), ('174R', 21, '204', 1, 'assisti(-)'), ('153R', 22, '204', 1, 'assisti(-)'), ('127R', 23, '204', 1, 'assisti(-)')]
V = [l.rstrip('\n').split('\t') for l in open(R + 'V1.tsv', encoding='utf-8')]
ok = 0
print('PART 1: page line, code before, bars wanted, bars seen, word')
for p, n, c, bars, w in WANT:
    seen = [r[3] for r in V if r[0].split('_')[-1] == p and int(r[1]) == n and r[3].startswith('cross') and r[2].split()[-1] == c]
    hit = seen == [f'cross{bars}']; ok += hit
    print(f'  {p} {n:2} {c:4} {bars} {",".join(seen) or "-":7} {w} {"" if hit else "NOT AS PREDICTED"}')
print(f'as predicted: {ok} of {len(WANT)} (at least 10 were needed)')
print('PART 2: every N in the translated passages with its neighbours (group=value given by the realignment)')
P = {}
for l in open('key_build/v6/places_v6.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if f[0] != 'token': P[int(f[2]), int(f[3])] = f
for (a, i), f in sorted(P.items()):
    if f[0] == 'N': print(f'  {f[4]} {f[5]}:', ' '.join(f'{P[a, j][0]}={P[a, j][1]}' for j in range(i - 3, i + 4) if (a, j) in P))
