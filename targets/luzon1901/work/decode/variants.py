"""variants.py TRANS KEY: three-tier count. Tier 1 exact headword (solve.py). Tier 2 the same after the writer's spelling
variants only (s/z/c before e,i; b/v; h dropped or added; y/ll; x/s; j/g before e,i; doubled consonant cc/c, ll/l).
Tier 3 unread. Prints every entry with its tier."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import solve
W = solve.load_lex()
def canon(w):
    w = w.replace('h', '').replace('trans', 'tras').replace('y', 'i')
    w = re.sub(r'c(?=[ei])', 's', w); w = w.replace('z', 's'); w = w.replace('v', 'b'); w = w.replace('ll', 'y')
    w = re.sub(r'g(?=[ei])', 'j', w); w = w.replace('x', 's'); w = re.sub(r'([^aeiou])\1', r'\1', w)
    w = re.sub(r's(?=[^aeiou])', '', w)
    return w
CW = {}
for w in W: CW.setdefault(canon(w), w)
key = json.load(open(sys.argv[2])); rows = solve.read_trans(sys.argv[1])
t1 = t2 = n = 0
for r in rows:
    s = (r.get('signs') or '').strip()
    if not s or s.startswith('HEAD:'): continue
    gs = solve.entry_groups(s)
    if (all(t.startswith('{') for g in gs for t in g) and any(len(t) > 4 for g in gs for t in g)) or s == '?' or s.startswith('='): continue
    n += 1
    # all candidate readings of group 1
    toks = gs[0]; parts = ['']
    for t in toks:
        alts = t[1:-1].split('|') if t.startswith('[') else [t]
        o = []
        for a in alts:
            if re.fullmatch(r'I+', a) and len(a) > 3:
                for sp in solve.splits(len(a)):
                    o += [''.join(c) for c in solve.itertools.product(*[key.get('I' * p, '?').split('|') for p in sp])]
            else:
                o += [''.join(c) for c in solve.itertools.product(*[key.get(x, '?').split('|') for x in a.split('_')])]
        parts = [p + x for p in parts for x in o][:20000]
    ex = [p for p in parts if p in W]
    if ex: t1 += 1; print(r['region'], r['line'], 'T1', ex[0]); continue
    va = [(p, CW[canon(p)]) for p in parts if canon(p) in CW]
    if va: t2 += 1; print(r['region'], r['line'], 'T2', va[0][0], '=', va[0][1]); continue
    print(r['region'], r['line'], 'T3', parts[0])
print('entries %d; exact %d (%.3f); variant spelling %d; read total %.3f' % (n, t1, t1 / n, t2, (t1 + t2) / n))
