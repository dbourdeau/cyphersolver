"""merge5.py [classmerge.json]: Addendum-2 rule. Start from ../blind/frozen/merged.tsv; in each P2 line a segment differing
from T4 is replaced only where T5 has exactly the same segment at the aligned place (T4 = T5). Optional class merges
(from the shape judge) are applied to all lines. Writes ../blind/frozen/merged2.tsv and merge5_log.tsv."""
import csv, difflib, os, sys, json
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, '..', 'blind', 'frozen')
CL = {'{e}': '{c}', '{C}': '{c}', '{Z}': '{z}', 'SEV': '{T}'}
CM = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
def nt(t):
    if t.startswith('[') and '|' in t: return t
    t = t.lstrip('^'); return CM.get(CL.get(t, t), CL.get(t, t))
def load(p):
    return {(r['region'], r['line']): (r.get('signs') or '').strip() for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t')}
S = list(csv.DictReader(open(os.path.join(F, 'merged.tsv'), encoding='utf-8'), delimiter='\t'))
T4 = load(os.path.join(F, 'T4_transcription.tsv')); T5 = load(os.path.join(F, 'T5_transcription.tsv'))
log = []; out = []
for r in S:
    k = (r['region'], r['line']); s = (r.get('signs') or '').strip()
    st = [nt(t) for t in s.split()]
    if k in T4 and k in T5 and T4[k] and T5[k]:
        a = [nt(t) for t in T4[k].split()]; b = [nt(t) for t in T5[k].split()]
        mb = {}
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, st, b, autojunk=False).get_opcodes():
            mb[(i1, i2)] = b[j1:j2]
            if op == 'equal':
                for d in range(i2 - i1): mb[(i1 + d, i1 + d + 1)] = [b[j1 + d]]
        new = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, st, a, autojunk=False).get_opcodes():
            if op == 'equal': new += st[i1:i2]; continue
            seg = a[j1:j2]; ok = mb.get((i1, i2)) == seg
            new += seg if ok else st[i1:i2]
            log.append((k[0], k[1], op, ' '.join(st[i1:i2]), ' '.join(seg), ' '.join(mb.get((i1, i2), ['(no T5 segment)'])), 'taken' if ok else 'kept'))
        st = new
    r2 = dict(r); r2['signs'] = ' '.join(st); out.append(r2)
with open(os.path.join(F, 'merged2.tsv'), 'w', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(S[0].keys()), delimiter='\t', extrasaction='ignore'); w.writeheader(); w.writerows(out)
with open(os.path.join(H, 'merge5_log.tsv'), 'w') as f:
    f.write('region\tline\top\tsettled\tT4\tT5\tresult\n'); [f.write('\t'.join(x) + '\n') for x in log]
print('differing segments', len(log), 'taken', sum(x[-1] == 'taken' for x in log))
