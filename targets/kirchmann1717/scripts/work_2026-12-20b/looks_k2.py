"""looks_k2.py: blind look list for the LOOK groups of count/LOOK_k2_after.txt (no options, no words given)."""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H/'scripts'))
OLD = H.parent/'flemming_kirchmann_finish_2026-12-20'/'k2'
def atoks(p):
    out = []; lines = [l for l in (OLD/'A'/(p+'.txt')).read_text().splitlines() if not l.startswith('#')]
    for ln, line in enumerate(lines):
        for m in re.finditer(r'<[^>]*>|\{[^}]*\}|\S+', line.split('||')[0]):
            t = m.group(0)
            if t.startswith('<') or t == '|' or t.startswith('('): continue
            out.append(ln + 1)
    return out, len(lines)
seen = []; print('id\tpage\tA_line\tA_lines\tanchor_words\tbefore\tafter\tframe')
k = 0
for l in open(H/'count/LOOK_k2_after.txt'):
    _, p, run, gi, tok, word, alt = l.strip().split()
    if (p, run, gi) in seen: continue
    seen.append((p, run, gi)); k += 1
    rows = list(csv.DictReader(open(H/'settled/k2'/f'{p}_settled.tsv'), delimiter='\t'))
    off = 0
    for r in rows:
        T = re.findall(r'\{[^}]*\}|\S+', r['numbers'])
        if r['run_no'] == run: break
        off += len(T)
    i = int(gi); al, n = atoks(p)
    print(f"L{k:02d}\t{p}\t{al[off+i]}\t{n}\t{r['anchor_words'][-40:]}\t{' '.join(T[max(0,i-3):i])}\t{' '.join(T[i+1:i+4])}\t../../sources/raw/manteuffel1716_r2/695-05/{p[:4]}.jpg ({'left' if p[4]=='L' else 'right'} page)")
