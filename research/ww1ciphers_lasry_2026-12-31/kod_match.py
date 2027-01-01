"""Kod St I requests: find our document by its code units, not by the id he names -> kod_match.json.
same = share of his frame units found, in order, in the document's own units."""
import json, re, sys, difflib, importlib.util
from measure import R, KOD, groups, H, ROOT
def mod(t):
    s = importlib.util.spec_from_file_location(t, ROOT / 'targets' / t / 'replay.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A, B = mod('kodst1920'), mod('kodst1920b')
U = {}
for d in A.DOCS: U['kodst1920', d] = [u for _, u in A.units(d)[1]]
bd = B._sheet_segments()
for d in B.DOCS: U['kodst1920b', d] = B._extract_units(d, bd[d])
if __name__ == '__main__':
    out = {}
    for r in KOD:
        his = [g['code value'] for g in groups(r['record']) if re.fullmatch(r'\d{4}', g.get('code value', ''))]
        hs = set(his); best = sorted(((len(hs & set(u)) / max(1, len(hs)), k) for k, u in U.items()), reverse=True)[:3]
        top = []
        for s, k in best:
            sm = difflib.SequenceMatcher(None, his, U[k], autojunk=False)
            n = sum(x.size for x in sm.get_matching_blocks()); top.append([k[0], k[1], round(n / max(1, len(his)), 3), round(n / max(1, len(U[k])), 3)])
        top.sort(key=lambda x: -x[2]); out[r['id']] = dict(units=len(his), best=top[0], second=top[1][:3])
    (H / 'kod_match.json').write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
    M = json.loads((H / 'matched.json').read_text(encoding='utf-8'))
    for r in KOD:
        d = out[r['id']]; b = d['best']; named = M.get(r['id'], [['', [], 0]])[0][1][:2]
        ex = b[2] >= .8 and b[3] >= .8
        if r['type'].startswith('Mark') and not (ex and named[:1] == [b[1]]) or (not r['type'].startswith('Mark') and b[2] >= .4): print(r['id'], r['type'][:4], 'names', named, 'cat', r['catalogue'], 'units', d['units'], 'best', b, '2nd', d['second'], r['title'][-60:])
