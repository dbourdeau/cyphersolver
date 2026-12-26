"""merge3.py: apply the fixed merge rule (PLAN.md addendum). For each T3 line: align with the settled reading; a
differing segment is replaced by T3's only if T1 or T2 (normalised to common codes, ADJ class merges) has exactly T3's
segment at the aligned place. Writes ../blind/frozen/merged.tsv (all lines) and merge_log.tsv."""
import csv, difflib, os
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, '..', 'blind', 'frozen')
EQ1 = {'Z1': 'D3', 'Z3': 'D4', 'Z4': '{T}', '{x}': 'CROSS', '{v}': 'V', 'Z11': 'PDESC'}
EQ2 = {'Z2': 'D3', 'Z7': 'D4', 'Z5': '{T}', 'Z12': 'CROSS', '{V}': 'V', 'Z6': 'PDESC'}
CL = {'{e}': '{c}', '{C}': '{c}', '{Z}': '{z}', 'SEV': '{T}'}
def norm(tok, eq):
    if tok.startswith('['): tok = tok[1:-1].split('|')[0]
    tok = eq.get(tok, tok); return CL.get(tok, tok)
def load(p, eq):
    D = {}
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
        s = (r.get('signs') or '').strip()
        if s and not s.startswith('HEAD'): D[(r['region'], r['line'])] = s
    return D, eq
S = list(csv.DictReader(open(os.path.join(F, 'ADJ_settled.tsv'), encoding='utf-8'), delimiter='\t'))
T1, _ = load(os.path.join(F, 'T1_transcription.tsv'), EQ1); T2, _ = load(os.path.join(F, 'T2_transcription.tsv'), EQ2)
T3, _ = load(os.path.join(F, 'T3_transcription.tsv'), {})
def toks(s, eq): return [norm(t, eq) for t in s.replace(' / ', ' / ').split()]
log = []; out = []
for r in S:
    k = (r['region'], r['line']); s = (r.get('signs') or '').strip()
    if k not in T3 or not s:
        out.append(r); continue
    st = s.split(); sn = [norm(t, {}) for t in st]; t3 = toks(T3[k], {})
    others = [toks(T1[k], EQ1) if k in T1 else [], toks(T2[k], EQ2) if k in T2 else []]
    maps = []
    for o in others:
        m = {}
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, sn, o, autojunk=False).get_opcodes():
            m[(i1, i2)] = o[j1:j2]
            if op == 'equal':
                for d in range(i2 - i1): m[(i1 + d, i1 + d + 1)] = [o[j1 + d]]
        maps.append(m)
    new = []; changes = 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, sn, t3, autojunk=False).get_opcodes():
        if op == 'equal': new += st[i1:i2]; continue
        seg = t3[j1:j2]
        ok = any(m.get((i1, i2)) == seg for m in maps)
        if ok: new += seg; changes += 1
        else: new += st[i1:i2]
        log.append((k[0], k[1], op, ' '.join(st[i1:i2]), ' '.join(seg), 'taken' if ok else 'kept'))
    r2 = dict(r); r2['signs'] = ' '.join(new); r2['basis'] = (r.get('basis') or '') + ('+T3' if changes else '')
    out.append(r2)
with open(os.path.join(F, 'merged.tsv'), 'w', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(S[0].keys()), delimiter='\t', extrasaction='ignore'); w.writeheader(); w.writerows(out)
with open(os.path.join(H, 'merge_log.tsv'), 'w') as f:
    f.write('region\tline\top\tsettled\tT3\tresult\n'); [f.write('\t'.join(x) + '\n') for x in log]
print('segments differing', len(log), 'taken', sum(x[5] == 'taken' for x in log))
