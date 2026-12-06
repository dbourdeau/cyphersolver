"""Compare blind reader R5 (frozen 5 Dec 20:59 EST) with the settled 106v v2 (lines 1-9, 13) and the 106r groups.
This compares VALUES, not shapes: codes that give the same value are first put in one class
(SA and CX1 = r, Y2 and + = c; these are different shapes in the chart), and R5's own name AR for the reversed
epsilon (checked at 106r 11.7 and 17.5) is read as E:
AR->E (R5's name for the reversed-epsilon sign, checked at r2 and r7), SA/CX1 -> R, Y2/+ -> C, '?' dropped,
'^.' dropped; then R5's 's o' (circle whose top stroke runs into the next circle) -> 'o o' (tied pair), the convention
the round-4 settler and the 106v blind checker both used. usage: python3 verification/transcription_freezes_2026-12-05/blind_R5/compare_R5.py"""
import csv, difflib, sys
from pathlib import Path
H = Path(__file__).resolve().parent            # verification/transcription_freezes_2026-12-05/blind_R5
T = H.parent.parent.parent                     # targets/carpi1515
CL = {'AR': 'E', 'SA': 'R', 'CX1': 'R', 'Y2': 'C', '+': 'C'}
def norm(s, r5=False):
    t = [x.rstrip('?') for x in s.split() if x not in ('^.', '^.?')]
    t = [CL.get(x, x) for x in t if x]
    if r5:
        out = []; i = 0
        while i < len(t):
            if t[i] == 's' and i + 1 < len(t) and t[i + 1] == 'o': out += ['o', 'o']; i += 2
            else: out.append(t[i]); i += 1
        t = out
    return [x for x in t if x != '-']
S = {}
for r in csv.DictReader(open(H.parent / 'settled' / 'SETTLED_106v_v2.tsv', encoding='utf8'), delimiter='\t'):
    S.setdefault(int(r['line']), []).append((float(r['x']), r['signs']))
R = {}
for r in csv.DictReader(open(H / 'transcription_106v.tsv', encoding='utf8'), delimiter='\t'):
    R.setdefault(int(r['line']), []).append((float(r['x']), r['signs']))
tot = eq = 0; out = []
for ln in sorted(R):
    a = sum((norm(s) + ['|'] for _, s in sorted(S[ln])), [])
    b = sum((norm(s, True) + ['|'] for _, s in sorted(R[ln])), [])
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    n = sum(1 for x in a if x != '|'); m = sum(blk.size for blk in sm.get_matching_blocks()) - a.count('|')
    tot += n; eq += min(m, n)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != 'equal': out.append(f"106v\t{ln}\t{op}\t{' '.join(a[i1:i2])}\t{' '.join(b[j1:j2])}")
print(f'106v lines 1-9,13: settled signs {tot}, matched {eq}')
C = {}
for r in csv.DictReader(open(T / 'transcription' / '106r_settled.tsv', encoding='utf8'), delimiter='\t'):
    C.setdefault(int(r['line']), []).append((float(r['x'] or 0), r['grp'], r['signs']))
for r in csv.DictReader(open(H / 'transcription_106r_groups.tsv', encoding='utf8'), delimiter='\t'):
    ln, x = int(r['line']), float(r['x'])
    g = min(C[ln], key=lambda t: abs(t[0] - x))
    a, b = norm(g[2]), norm(r['signs'], True)
    same = a == b
    out.append(f"106r\t{ln}.{g[1]}\t{'same' if same else 'differs'}\t{' '.join(a)}\t{' '.join(b)}")
open(H / 'DIFF_R5.tsv', 'w', encoding='utf8', newline='\n').write('page\tline\top\tsettled\tR5\n' + '\n'.join(out) + '\n')
print('\n'.join(out))
