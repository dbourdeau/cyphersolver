"""apply.py: write settled/<page>_settled.tsv from merged/ and settle/SETTLE.tsv (token index per page)."""
import csv, re
from pathlib import Path
H = Path(__file__).resolve().parent.parent
S = {}
for r in csv.DictReader(open(H/'settle'/'SETTLE.tsv'), delimiter='\t'):
    S[(r['page'], int(r['tok']))] = (r['merged'], r['settled'])
(H/'settled').mkdir(exist_ok=True); n = 0
for f in sorted((H/'merged').glob('*_merged.tsv')):
    p = f.name[:5]; rows = list(csv.DictReader(open(f), delimiter='\t')); k = 0
    with open(H/'settled'/(p+'_settled.tsv'), 'w') as o:
        o.write('run_no\tpage\tanchor_words\tnumbers\tnotes\n')
        for r in rows:
            toks = re.findall(r'\{[^}]*\}|\S+', r['numbers']); new = []
            for t in toks:
                if (p, k) in S:
                    m, s = S[(p, k)]; assert m == t, (p, k, m, t); new.append(s); n += 1
                else: new.append(t)
                k += 1
            o.write('%s\t%s\t%s\t%s\t\n' % (r['run_no'], p, r['anchor_words'], ' '.join(new)))
print('applied', n, 'of', len(S))
