"""sheets_I.py <page> [per_sheet]: sign-level sheets of every target of a page (targets_I.tsv) and of its unknown units
(unknown_I.tsv, by full token index), via sign_I.py; crops/sheet_<page>_<k>.png."""
import sys, subprocess, os
W = '/home/claude/gsp/I'; P = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
T = [l.split('\t') for l in open(f'{W}/targets_I.tsv').read().split('\n')[1:] if l.startswith(P + '\t')]
specs = [f'{P}:{f[1]}:{f[2]}:{f[4][0]}{f[5]}' for f in T]
B = {}
for r in open(f'{W}/first_pass/BLIND.tsv').readlines()[1:]:
    f = r.rstrip('\n').split('\t')
    if len(f) > 2: B[(f[0], f[1])] = f[2].split()
for l in open(f'{W}/unknown_I.tsv').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) > 3 and f[0] == P:
        toks = B[(P, f[1])]; specs.append(f'{P}:{f[1]}:f{toks.index(f[3])}:unk')
env = dict(os.environ, SC=os.environ.get('SC', '1.3'), W=os.environ.get('W', '2.2'))
for k in range(0, len(specs), n):
    subprocess.run(['python3', '-I', f'{W}/scripts/sign_I.py', f'{P}_{k//n+1}'] + specs[k:k+n], env=env)
