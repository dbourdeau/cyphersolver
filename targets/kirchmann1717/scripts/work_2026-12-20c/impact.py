"""impact.py: for every place left open (settled/APPLIED_c.tsv), try each option in turn and recount its page with
count_reading.py --no-doubt-rule; prints the gain in read words the best option would give (triage only: it settles nothing)."""
import csv, subprocess, shutil, sys, tempfile, re
from pathlib import Path
H = Path(__file__).resolve().parent.parent; W = Path(sys.argv[1])
K = W / 'keys/R5075_key.tsv'
SETS = {'N1': ('reading/N1_runs.tsv', str(W / 'glosses/gloss_settled.tsv'), 'settled/CHECKS_N1.tsv'),
        'jan': ('reading/jan1717_runs.tsv', str(W / 'glosses/gloss_jan1717.tsv'), 'settled/CHECKS_jan1717.tsv'),
        'k2': ('reading/k2_runs.tsv', '-', 'settled/CHECKS_k2.tsv'), 'cov': ('reading/cov_runs.tsv', '-', None),
        '68': ('reading/0068R_runs.tsv', '-', None)}
def setof(p):
    for k, (r, g, c) in SETS.items():
        if any(l.startswith(p + '\t') for l in open(H / r)): return k
def count(tdir, s):
    r, g, c = SETS[s]; args = ['python3', '-I', str(H / 'scripts/count_reading.py'), str(K), tdir, str(H / r), g] + ([str(H / c)] if c else []) + ['--no-doubt-rule']
    if not c and g == '-': args = args[:6] + ['--no-doubt-rule']
    out = subprocess.run(args, capture_output=True, text=True).stdout
    return int(re.search(r'read (\d+) =', out).group(1))
rows = list(csv.DictReader(open(H / 'settled/APPLIED_c.tsv'), delimiter='\t'))
base = {}
print('id\tpage\trun\tgroup\toptions\tresult\tgain_best\tbest')
for r in rows:
    if not r['result'].startswith('open') or r['mode'] != 'choose': continue
    p, run, g = r['page'], r['run'], int(r['group']); s = setof(p)
    if s is None: continue
    if s not in base: base[s] = count(str(H / 'settled'), s)
    best = (0, '')
    opts = r['result_value'][1:-1].split('|') if r['result_value'].startswith('{') else [r['result_value']]
    for o in opts:
        if '?' in o: continue
        with tempfile.TemporaryDirectory() as td:
            for f in (H / 'settled').glob('*.tsv'): shutil.copy2(f, td)
            fp = Path(td) / f'{p}_final.tsv'; L = fp.read_text().split('\n')
            for i, l in enumerate(L):
                c = l.split('\t')
                if c and c[0] == run and len(c) > 3:
                    hdr = L[0].split('\t'); ni = hdr.index('numbers'); t = c[ni].split(); t[g] = o; c[ni] = ' '.join(t); L[i] = '\t'.join(c)
            fp.write_text('\n'.join(L)); n = count(td, s)
        if n - base[s] > best[0]: best = (n - base[s], o)
    print(f"{r['id']}\t{p}\t{run}\t{g}\t{r['result_value']}\t{r['result']}\t{best[0]}\t{best[1]}")
