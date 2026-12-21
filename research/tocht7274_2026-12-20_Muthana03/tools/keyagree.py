"""Compare Dudout's v4 table (writes ꝏ as 0) with targets/tocht1676 key.json (writes ꝏ as 8).
Two-digit v4 codes beginning with 0 are mapped 0x -> 8x and '00' -> '88'; 3-digit 30x -> 38x is ambiguous (round 0 also exists), so both tried.
Usage: python -I tools/keyagree.py <key.json> <TABLE-CLE-v4.tsv>"""
import sys, json, csv
k = json.load(open(sys.argv[1], encoding='utf-8'))['key']
prim = {c: set(v['values']) for c, v in k.items()}
agree = dis = 0
for line in open(sys.argv[2], encoding='utf-8'):
    if line.startswith('#') or line.startswith('code\t'): continue
    f = line.rstrip('\n').split('\t')
    if len(f) < 3: continue
    code, value = f[0], f[1]
    vals = {x.strip().split(' ')[0].lower() for x in value.replace('/', ',').split(',')}
    cands = [code]
    if len(code) == 2 and code[0] == '0': cands = ['8' + code[1]] if code != '00' else ['88', '80', '8']
    if len(code) == 1 and code == '0': cands = ['0', '8']
    if len(code) == 3 and code[1] == '0': cands = [code, code[0] + '8' + code[2]]
    hits = [c for c in cands if c in prim]
    if not hits: continue
    for c in hits:
        kv = {x.lower() for x in prim[c]}
        same = bool(vals & kv) or any(a.startswith(b) or b.startswith(a) for a in vals for b in kv)
        agree += same; dis += (not same)
        print(f"{code:4s}->{c:4s} v4={sorted(vals)} key.json={sorted(kv)} {'agree' if same else 'DISAGREE'}")
print('agree', agree, 'disagree', dis)
