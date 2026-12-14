"""normalize_pass2.py settle/normalized.json settle/normalized2.json : the second pass of the notation equivalences
listed in SETTLEMENT.md, applied to both readers after normalize.py: '<X> {dot-below-dash}' = '<X>,';
'{bar-stem}' = '- j'; 'o {slash}' = 'o/'; '4,' = '4'; a bare '{flourish}' is dropped.  Reconstructed by the cold check
of 12 Dec 2026; it reproduces the session's normalized2.json exactly."""
import json, sys
src, dst = sys.argv[1:3]
d = json.load(open(src, encoding='utf-8'))
for k in d:
    for who in d[k]:
        out = []
        for t in d[k][who]:
            tok = t[0]
            if tok == '{dot-below-dash}' and out:
                out[-1] = [out[-1][0] + ',', out[-1][1], out[-1][2]]; continue
            if tok == '{slash}' and out and out[-1][0] == 'o':
                out[-1] = ['o/', out[-1][1], out[-1][2]]; continue
            if tok == '{bar-stem}':
                out.append(['-', t[1], t[2]]); out.append(['j', t[1], t[2]]); continue
            if tok == '4,':
                out.append(['4', t[1], t[2]]); continue
            if tok == '{flourish}':
                continue
            out.append(t)
        d[k][who] = out
json.dump(d, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
