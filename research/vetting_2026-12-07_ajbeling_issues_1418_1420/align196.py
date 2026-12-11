"""Round 37 (10 Dec 2026), issue #1420 / catalogue 2567: the two number rows of the 14 March 1632 letter (image 196R,
glossed) and of the 26 March letter (image 198R, runs R2 and R3 of targets/delagardie1632), group by group, with the
value each group has in targets/delagardie1632/key.tsv and the gloss word of image 196R it falls under.
Run from this folder: python align196.py  (writes alignment_image196.tsv)"""
import csv, pathlib
H = pathlib.Path(__file__).resolve().parent
T = H.parent.parent / 'targets' / 'delagardie1632'
K = {}
for l in open(T / 'key.tsv', encoding='utf-8'):
    if l.startswith('#') or '\t' not in l:
        continue
    p = l.rstrip('\n').split('\t')
    if p[0] != 'code':
        K[p[0]] = (p[1], p[2])
runs = {}
for l in open(T / 'transcription_1632-03-26.txt', encoding='utf-8'):
    if l.startswith('# RUN:'):
        cur = l.split('|')[0].split(':')[1].strip()
    elif l.strip() and not l.startswith('#'):
        runs[cur] = l.split()
# gloss words of image 196R (seen on the Riksarkivet crop, round 37), as spans of groups
GLOSS = {'R2': [(1, 'att'), (1, 'Konungen i Danmark'), (1, 'sigh'), (6, 'antager'), (1, '-'), (7, 'Stades'),
                (1, 'protection'), (1, 'och'), (1, '-')],
         'R3': [(1, 'intet'), (6, 'myckit'), (1, '-'), (6, 'hafwer'), (1, 'sigh'), (1, 'hans'), (1, '(-e, not glossed)'),
                (1, 'wänskap'), (1, 'till'), (1, 'at förlåta'), (3, '-')]}
rows = [['run', 'pos', 'group', 'kind', 'value (delagardie1632/key.tsv)', 'gloss word on image 196R']]
for r in ('R2', 'R3'):
    g = runs[r]
    spans = [w for n, w in GLOSS[r] for _ in range(n)]
    assert len(spans) == len(g), (r, len(spans), len(g))
    for i, (t, w) in enumerate(zip(g, spans), 1):
        k, v = K.get(t, ('?', '?'))
        rows.append([r, i, t, k, v, w])
with open(H / 'alignment_image196.tsv', 'w', encoding='utf-8', newline='') as f:
    csv.writer(f, delimiter='\t', lineterminator='\n').writerows(rows)
print({r: len(runs[r]) for r in ('R2', 'R3')}, 'groups aligned;', sum(1 for x in rows[1:] if x[4] not in ('?',)), 'with a value')
