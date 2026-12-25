"""doubts_k2.py: list the merged doubtful groups of the third batch (k2) with A's line, B's line and neighbours."""
import re, csv, difflib
from pathlib import Path
K2 = Path(__file__).resolve().parent.parent.parent / 'flemming_kirchmann_finish_2026-12-20' / 'k2'
PAGES = '0053L 0056R 0058L 0068R 0069L 0069R 0110L 0110R'.split()
def toks(path):
    out = []; lines = [l for l in path.read_text().splitlines() if not l.startswith('#')]
    for ln, line in enumerate(lines):
        for m in re.finditer(r'<[^>]*>|\{[^}]*\}|\S+', line.split('||')[0]):
            t = m.group(0)
            if t.startswith('<') or t == '|' or t.startswith('('): continue
            out.append((ln + 1, t))
    return out, len(lines)
print('id\tpage\ttok\tA_line\tA_lines\tB_line\tB_lines\tmerged\tbefore\tafter')
k = 0
for p in PAGES:
    A, na = toks(K2/'A'/(p+'.txt')); B, nb = toks(K2/'B'/(p+'.txt'))
    sm = difflib.SequenceMatcher(a=[t for _, t in A], b=[t for _, t in B], autojunk=False)
    amap = {}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        for i in range(i1, i2):
            j = j1 + (i - i1)
            if j < j2: amap[i] = j
    rows = list(csv.DictReader(open(K2/'merged'/(p+'_merged.tsv')), delimiter='\t'))
    T = [t for r in rows for t in re.findall(r'\{[^}]*\}|\S+', r['numbers'])]
    assert len(T) == len(A), (p, len(T), len(A))
    for i, t in enumerate(T):
        if t.startswith('{'):
            k += 1
            bl = B[amap[i]][0] if i in amap else '-'
            print(f"K{k:03d}\t{p}\t{i}\t{A[i][0]}\t{na}\t{bl}\t{nb}\t{t}\t{' '.join(T[max(0,i-3):i])}\t{' '.join(T[i+1:i+4])}")
