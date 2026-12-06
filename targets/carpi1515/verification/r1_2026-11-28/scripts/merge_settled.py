"""Merge A, B and C into the settled transcription (letters 34-1-41 and 33-2-3).
Base: A_norm lines. Rows of DISAGREEMENTS.tsv are replaced by C's settled groups (SETTLED_DECISIONS.tsv): GROUP rows
replace one A group; SPLIT rows replace the A groups listed (gloss of the replaced A groups joined onto the first
settled group, '>' on the rest); LINE_ONLY_B rows are added as new lines; a settled '-' removes the groups.
Agreed rows get C's rules: AX1->CX1, AX6->CX2, AX12->CX3, AX13->CX4. Unsettled rows keep A's reading and are listed.
usage: merge_settled.py A_norm.tsv B_norm.tsv DISAGREEMENTS.tsv SETTLED_DECISIONS.tsv out.tsv"""
import csv, sys, collections
a_p, b_p, d_p, s_p, out = sys.argv[1:6]
REN = {'AX1': 'CX1', 'AX6': 'CX2', 'AX12': 'CX3', 'AX13': 'CX4'}
def ren(s): return ' '.join(REN.get(t, t) for t in s.split())
A = [r for r in csv.DictReader(open(a_p, encoding='utf8'), delimiter='\t') if r['letter'] in ('34-1-41', '33-2-3')]
B = [r for r in csv.DictReader(open(b_p, encoding='utf8'), delimiter='\t') if r['letter'] in ('34-1-41', '33-2-3')]
D = list(csv.DictReader(open(d_p, encoding='utf8'), delimiter='\t'))
S = {r['n']: r for r in csv.DictReader(open(s_p, encoding='utf8'), delimiter='\t')}
idx = {(r['letter'], r['image'], r['line'], r['grp']): r for r in A}
repl = {}; extra = []; unsettled = []
for d in D:
    s = S.get(d['n'])
    if not s: unsettled.append(d['n']); continue
    ga, gb = d['grpA/grpB'].split('/') if '/' in d['grpA/grpB'] else ('', '')
    groups = [] if s['settled'].strip() == '-' else [g.strip() for g in s['settled'].split('|')]
    if d['kind'] == 'LINE_ONLY_B':
        bl = [r for r in B if r['letter'] == d['letter'] and r['image'] == d['image']]
        extra.append((d, groups)); continue
    keys = [(d['letter'], d['image'], d['lineA'], g) for g in ga.split(',') if g]
    repl[keys[0]] = (groups, ' '.join((idx[k]['gloss'] or '') for k in keys if k in idx).strip())
    for k in keys[1:]: repl[k] = None
rows = []
for r in A:
    k = (r['letter'], r['image'], r['line'], r['grp'])
    if k in repl:
        v = repl[k]
        if v is None: continue
        groups, gl = v
        for i, g in enumerate(groups):
            rows.append(dict(r, signs=g, gloss=gl if i == 0 else ('>' if gl else ''), grp=r['grp'] + ('.%d' % i if len(groups) > 1 else '')))
    else:
        rows.append(dict(r, signs=ren(r['signs'])))
for d, groups in extra:
    for i, g in enumerate(groups):
        rows.append({'letter': d['letter'], 'image': d['image'], 'line': 'B' + d['lineA'], 'y': d['yA'], 'grp': str(i + 1), 'signs': g, 'gloss': ''})
w = csv.DictWriter(open(out, 'w', encoding='utf8'), fieldnames=['letter', 'image', 'line', 'y', 'grp', 'signs', 'gloss'], delimiter='\t', extrasaction='ignore')
w.writeheader(); [w.writerow(r) for r in rows]
print('rows', len(rows), 'unsettled kept as A:', ' '.join(unsettled) or 'none')
