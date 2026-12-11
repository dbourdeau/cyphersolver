"""tlist_I.py <page>: the targets of a page, one per line: line idx token kind, and the judge's segmented reading of the line."""
import sys
W = '/home/claude/gsp/I'; P = sys.argv[1]
J = {}
for l in open(f'{W}/first_pass/judge/judge.tsv').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) > 2: J[(f[0].replace('p.', ''), f[1])] = f[2]
cur = None
for l in open(f'{W}/targets_I.tsv').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) < 5 or f[0] != P: continue
    if f[1] != cur: cur = f[1]; print(f'{cur}: {J.get((P, cur), "")}')
    print(f'   {f[2]:>3} {f[3]:8} {f[4]:5} {f[5]:2} | {f[6]}')
