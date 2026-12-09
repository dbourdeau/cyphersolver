"""Round 32 (9 Dec 2026): compare Viktor Kvant's transcription D of 90R-93L (PR #1636) with this folder's merged
transcription (sysA_1616/letter90/c90R-93L_merged.txt). Writes compare_D_merged.tsv: each place where the two differ.
Run from the repository root: python targets/duben1764/kvant_90R-93L/compare_D_merged.py"""
import csv, re, difflib, pathlib
H = pathlib.Path(__file__).resolve().parent
T = H.parent
D, Dloc = [], []
for r in csv.DictReader(open(H / 'r31_2026-12-09' / 'transcription_90R_93L_D.tsv', encoding='utf8'), delimiter='\t'):
    for i, g in enumerate(r['groups'].split()):
        D.append(g); Dloc.append(f"{r['line']} g{i+1}")
M, Mloc = [], []
for line in open(T / 'sysA_1616' / 'letter90' / 'c90R-93L_merged.txt', encoding='utf8'):
    if line.startswith('#') or not line.strip():
        continue
    lab, _, rest = line.partition(' ')
    for i, g in enumerate(re.findall(r'\d+\??', rest)):
        M.append(g.rstrip('?')); Mloc.append(f'{lab} g{i+1}')
sm = difflib.SequenceMatcher(None, M, D, autojunk=False)
rows, n = [], {'replace': 0, 'delete': 0, 'insert': 0}
for op, a, b, c, d in sm.get_opcodes():
    if op == 'equal':
        continue
    n[op] += max(b - a, d - c)
    rows.append((op, Mloc[a] if a < len(M) else '', ' '.join(M[a:b]), Dloc[c] if c < len(D) else '', ' '.join(D[c:d])))
with open(H / 'compare_D_merged.tsv', 'w', encoding='utf8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['op', 'merged_at', 'merged', 'D_at', 'D'])
    w.writerows(rows)
print(f'merged {len(M)} groups, D {len(D)} groups, equal {sum(b-a for op,a,b,c,d in sm.get_opcodes() if op=="equal")}; '
      f'differing places {len(rows)} ({n})')
