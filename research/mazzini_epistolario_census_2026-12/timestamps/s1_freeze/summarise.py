#!/usr/bin/env python3
"""R3-019 census summary, frozen v1.0.
Usage: python3 -I summarise.py <all_rows.tsv>  -> prints per-volume and total counts; writes <all_rows>.dedup.tsv
Dedup rule: S-band (<10 groups) passages are duplicates only on an exact normalised match; otherwise a passage is a DUPLICATE if its normalised group string has difflib ratio >= 0.6 with an earlier
kept passage of length within a factor of 1.5 (catches repeated scans and reprinted letters).
Size bands: S = 4-9 groups, M = 10-39, L = 40+ (only L passages are eligible for decoding; Diaz lesson).
"""
import sys, re, difflib, collections

def norm(snip):
    toks = re.findall(r'(?:[IVXLivxl1]{1,5}|\d{1,2})(?=\s?\.)', snip)
    return ' '.join(t.upper().replace('L', 'I') if not t.isdigit() else t for t in toks)

rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8') if l.strip()]
kept, out = [], []
for r in rows:
    vol, leaf, pos, ng, nruns, status, snip = r
    ng = int(ng)
    n = norm(snip)
    dup = ''
    for k in kept:
        if ng < 10:
            if n == k['n']: dup = k['id']; break
            continue
        if 1 / 1.5 <= ng / max(1, k['ng']) <= 1.5 and difflib.SequenceMatcher(None, n, k['n']).ratio() >= 0.6:
            dup = k['id']; break
    rid = f'{vol}:{leaf}:{pos}'
    if not dup:
        kept.append({'id': rid, 'n': n, 'ng': ng})
    band = 'S' if ng < 10 else ('M' if ng < 40 else 'L')
    out.append([rid, vol, leaf, str(ng), band, status, dup or 'UNIQUE', snip])
with open(sys.argv[1] + '.dedup.tsv', 'w', encoding='utf-8') as f:
    f.write('id\tvol\tleaf\tgroups\tband\tstatus\tdup_of\tsnippet\n')
    for o in out: f.write('\t'.join(o) + '\n')
c = collections.Counter((o[5], o[4]) for o in out if o[6] == 'UNIQUE')
print('unique passages by status x band:')
for st in ('BARE', 'NOTE', 'INLINE'):
    print(st, {b: c[(st, b)] for b in 'SML'}, 'total', sum(c[(st, b)] for b in 'SML'))
print('all rows', len(out), 'unique', sum(1 for o in out if o[6] == 'UNIQUE'), 'duplicates', sum(1 for o in out if o[6] != 'UNIQUE'))
pv = collections.Counter(o[1] for o in out if o[6] == 'UNIQUE')
print('volumes with >=1 unique passage:', len(pv))
print('per volume:', dict(sorted(pv.items(), key=lambda x: int(x[0]))))
