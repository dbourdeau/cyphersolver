"""sheet_H.py <page> [n_per_sheet]: run sign_H.py on every target of a page (targets_H.tsv), in sheets of n (default 8)."""
import sys, subprocess, os
p = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
T = [l.rstrip('\n').split('\t') for l in open('targets_H.tsv', encoding='utf-8')][1:]
specs = [f"{r[0]}:{r[1]}:{r[2]}:{r[3].replace('?','Q').replace('[','').replace(']','').replace('.','')}" for r in T if r[0] == p]
for k in range(0, len(specs), n):
    subprocess.run([sys.executable, '-I', 'scripts/sign_H.py', f'p{p}_{k//n}'] + specs[k:k+n], env=dict(os.environ), check=True)
