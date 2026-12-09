"""sheet_N.py (sheet_H.py with N names) <page> [n_per_sheet] [labels]: run sign_N.py on every target of a page (targets_N.tsv), in sheets of n
(default 8); optional comma list of base labels (e.g. FE) keeps only those, '-FE' drops them. Crop label = token + judge word."""
import sys, subprocess, os, re
p = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 8; sel = sys.argv[3] if len(sys.argv) > 3 else ''
T = [l.rstrip('\n').split('\t') for l in open('targets_N.tsv', encoding='utf-8')][1:]
def keep(r):
    b = r[3].rstrip('?')
    if not sel: return True
    if sel.startswith('-'): return b not in sel[1:].split(',')
    return b in sel.split(',')
def lab(r):
    w = re.sub(r'.*judge word ', '', r[5].split(';')[0]).replace('[', '').replace(']', '') if r[5] else ''
    w = re.sub(r'[^A-Za-z#]', '', w).replace('#', 'H')
    return r[3].replace('?', 'Q').replace('#', 'HASHMARK') + ('_' + w if w else '')
specs = [f"{r[0]}:{r[1]}:{r[2]}:{lab(r)}" for r in T if r[0] == p and keep(r)]
tag = (sel.replace(',', '').replace('-', 'no') or 'all')
for k in range(0, len(specs), n):
    subprocess.run([sys.executable, '-I', 'scripts/sign_N.py', f'p{p}_{tag}_{k//n}'] + specs[k:k+n], env=dict(os.environ), check=True)
