"""slips_E.py: tie every judged E/N letter of first-pass batch E (judge.tsv) to its blind sign (E_v31.tsv signs).
Output slips_E.tsv: page line sign_index(0-based in line) label decoded kind(E/N) judge_segment"""
import re, sys
W = '/home/claude/gsp/E'
dec = {}
for l in open(f'{W}/E_v31.tsv', encoding='utf-8').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) >= 4:
        dec[(f[0], f[1])] = f[3].split()
rows = []
bad = 0
for l in open(f'{W}/first_pass/judge/judge.tsv', encoding='utf-8').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) < 6: continue
    p, ln, seg = f[0].replace('p.', ''), f[1], re.sub(r'\{[^}]*\}', '', f[2])
    sig = dec[(p, ln)]
    units = []  # (letter, kind)
    i = 0
    while i < len(seg):
        c = seg[i]
        if c == '[':
            j = seg.index(']', i); units += [(x, 'E') for x in seg[i+1:j] if x.isalpha() or x in '_#']; i = j + 1
        elif c == '<':
            j = seg.index('>', i); units += [(x, 'N') for x in seg[i+1:j] if x.isalpha() or x in '_#']; i = j + 1
        else:
            if c.isalpha() or c in '_#': units.append((c, 'S'))
            i += 1
    letters = [s.split(':')[1] for s in sig]
    if ''.join(u[0] for u in units if u[0] not in '_#') != ''.join(letters):
        bad += 1; print('MISMATCH', p, ln, seg, ''.join(letters)); continue
    k = 0
    for u in units:
        if u[0] in '_#': continue
        if u[1] != 'S':
            rows.append((p, ln, str(k), sig[k].split(':')[0], sig[k].split(':')[1], u[1], seg))
        k += 1
open(f'{W}/slips_E.tsv', 'w', encoding='utf-8').write('page\tline\tsign_index\tlabel\tdecoded\tkind\tjudge_line\n' + '\n'.join('\t'.join(r) for r in rows) + '\n')
from collections import Counter
print(len(rows), 'slip signs', Counter(r[5] for r in rows), 'mismatch lines', bad)
