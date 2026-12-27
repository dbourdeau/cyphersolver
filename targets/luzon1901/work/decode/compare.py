"""compare.py: normalise the two frozen blind transcriptions of 33/9 to common sign codes and list differences.
Run from the decode folder:  python3 -I compare.py   -> compare.tsv (one row per line) and a summary.
Code equivalences are taken from the two sign tables (descriptions), set before any decoding."""
import csv, re, difflib, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blind', 'frozen')
EQ1 = {'Z1': 'D3', 'Z3': 'D4', 'Z4': 'SEV', '{x}': 'CROSS', '{v}': 'V', '{V}': 'V', 'Z6': 'FOOT', 'Z8': '{r}', 'Z11': 'PDESC'}
EQ2 = {'Z2': 'D3', 'Z7': 'D4', 'Z5': 'SEV', 'Z12': 'CROSS', '{V}': 'V', 'Z6': 'PDESC', 'Z3': 'DESCB'}
def toks(s, eq):
    out = []
    for g in s.split(' / '):
        for t in g.split():
            alts = t.strip('[]').split('|') if t.startswith('[') else [t]
            alts = [eq.get(a, a) for a in alts]
            out.append(alts)
        out.append(['/'])
    return out[:-1]
def load(p, eq):
    D = {}
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
        s = (r.get('signs') or '').strip()
        if not s or s.startswith('HEAD'): continue
        D[(r['region'], int(r['line']))] = (s, toks(s, eq), r.get('note', ''))
    return D
A = load(os.path.join(B, 'T1_transcription.tsv'), EQ1); Bb = load(os.path.join(B, 'T2_transcription.tsv'), EQ2)
keys = sorted(set(A) | set(Bb), key=lambda k: (k[0], k[1]))
same = diff = n1 = 0; rows = []
for k in keys:
    a = A.get(k); b = Bb.get(k)
    if not a or not b:
        rows.append((k, 'MISSING', a[0] if a else '', b[0] if b else '')); continue
    fa = [x[0] for x in a[1]]; fb = [x[0] for x in b[1]]
    # agreement allowing either transcriber's alternative
    sm = difflib.SequenceMatcher(None, fa, fb)
    eqs = sum(bl.size for bl in sm.get_matching_blocks())
    if fa == fb: same += 1; st = 'SAME'
    else:
        ok = len(fa) == len(fb) and all(set(x) & set(y) for x, y in zip(a[1], b[1]))
        st = 'ALT' if ok else 'DIFF'
        diff += st == 'DIFF'; n1 += st == 'ALT'
    rows.append((k, st, a[0], b[0]))
with open('compare.tsv', 'w') as f:
    f.write('region\tline\tstatus\tT1\tT2\n')
    for k, st, a, b in rows: f.write('%s\t%d\t%s\t%s\t%s\n' % (k[0], k[1], st, a, b))
from collections import Counter
print(Counter(r[1] for r in rows), 'lines', len(rows))
