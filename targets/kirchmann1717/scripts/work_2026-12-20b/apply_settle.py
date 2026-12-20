"""apply_settle.py: apply the settler's calls (settle/SETTLER_k2.tsv, SETTLER_G.tsv) under settle/RULE.md, mechanically.
k2: merged files of ../flemming_kirchmann_finish_2026-12-20/k2/merged -> settled/k2/<page>_settled.tsv
G : frozen settled files settle/G/<page>_settled_frozen.tsv -> settled/G/<page>_settled.tsv
Writes settle/APPLIED.tsv (id, merged, settler value, confidence, result, reason).
Fixed before applying (20 Dec 2026, from the settler's own notes, not from any decode):
  K057: the value column says 204 but struck=yes and the note says 'written x204' -> x204.
  G020, G023-G027 (0051R run 9): the note says no strike of the group's own can be told apart from the heavy line
  across the run -> the stroke is not decided -> stays doubtful.
"""
import csv, re
from pathlib import Path
H = Path(__file__).resolve().parent.parent
OLD = H.parent / 'flemming_kirchmann_finish_2026-12-20' / 'k2'
FIX = {'K057': 'x204'}
UNDECIDED = {'G020', 'G023', 'G024', 'G025', 'G026', 'G027'}
def opts(t): return t[1:-1].split('|') if t.startswith('{') else [t]
def decide(pid, merged, r):
    v = FIX.get(pid, r['value'].strip()); c = r['confidence'].strip()
    if pid in UNDECIDED: return merged, 'open: stroke not decided (note)'
    if c not in ('sure', 'likely') or v.startswith('{') or '?' in v.lstrip('~'):
        if v == '~?' and c in ('sure', 'likely'): return v, 'deletion (rule 3)'
        return merged, 'open: ' + c
    if v in opts(merged): return v, 'settled'
    if v.startswith('~') and any(o.lstrip('x~') == v[1:] for o in opts(merged)): return v, 'deletion (rule 3)'
    if c == 'sure': return v, 'settled: third value, sure'
    return merged, 'open: third value only ' + c
log = open(H/'settle/APPLIED.tsv', 'w'); log.write('id\tpage\tmerged\tsettler\tconfidence\tresult\treason\n')
def run(kind, doubts, calls, src, dst, key):
    D = list(csv.DictReader(open(H/'settle'/doubts), delimiter='\t'))
    C = {r['id']: r for r in csv.DictReader(open(H/'settle'/calls), delimiter='\t')}
    (H/'settled'/kind).mkdir(parents=True, exist_ok=True); n = {}
    by = {}
    for d in D: by.setdefault(d['page'], []).append(d)
    for p, ds in by.items():
        rows = list(csv.DictReader(open(src(p)), delimiter='\t')); fields = list(rows[0].keys())
        for d in ds:
            res, why = decide(d['id'], d['merged'], C[d['id']]); n[why.split(':')[0]] = n.get(why.split(':')[0], 0) + 1
            log.write(f"{d['id']}\t{p}\t{d['merged']}\t{C[d['id']]['value']}\t{C[d['id']]['confidence']}\t{res}\t{why}\n")
            key(rows, d, res)
        with open(dst(p), 'w') as o:
            o.write('\t'.join(fields) + '\n')
            for r in rows: o.write('\t'.join(r[f] or '' for f in fields) + '\n')
    print(kind, n)
def key_k2(rows, d, res):
    i = int(d['tok']); k = 0
    for r in rows:
        T = re.findall(r'\{[^}]*\}|\S+', r['numbers'])
        if i < k + len(T):
            assert T[i-k] == d['merged'], (d, T[i-k]); T[i-k] = res; r['numbers'] = ' '.join(T); return
        k += len(T)
    raise SystemExit('not found ' + d['id'])
def key_G(rows, d, res):
    for r in rows:
        if r['run_no'] == d['run']:
            T = re.findall(r'\{[^}]*\}|\S+', r['numbers']); i = int(d['group_index'])
            assert T[i] == d['merged'], (d, T[i]); T[i] = res; r['numbers'] = ' '.join(T); return
    raise SystemExit('not found ' + d['id'])
run('k2', 'DOUBTS_k2.tsv', 'SETTLER_k2.tsv', lambda p: OLD/'merged'/f'{p}_merged.tsv', lambda p: H/'settled/k2'/f'{p}_settled.tsv', key_k2)
run('G', 'DOUBTS_G.tsv', 'SETTLER_G.tsv', lambda p: H/'settle/G'/f'{p}_settled_frozen.tsv', lambda p: H/'settled/G'/f'{p}_settled.tsv', key_G)
