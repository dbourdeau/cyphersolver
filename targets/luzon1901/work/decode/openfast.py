"""openfast.py TRANS.tsv OUT.json [restarts] [iters] [fixed.json]: solve the sign->letter key from the cipher alone.
Frequency-ranked start, moves = swap two signs' letters or give one sign a new letter, simulated annealing on a
letter-trigram model built from the RAE headword list; long stroke runs split greedily into III/II/I.
Optional fixed.json pins some signs (for the clerk-key run). Prints the dictionary share of the best key."""
import sys, json, math, random, re
sys.argv_saved = sys.argv[:]
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__))); import solve
tp, outp = sys.argv[1], sys.argv[2]
R = int(sys.argv[3]) if len(sys.argv) > 3 else 20; IT = int(sys.argv[4]) if len(sys.argv) > 4 else 30000
fixed = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else {}
W = solve.load_lex(); M, floor = solve.trigram_model(W)
rows = solve.read_trans(tp)
def first(t):  # first reading of an alternative, long runs split greedily
    if t.startswith('['): t = t[1:-1].split('|')[0]
    if re.fullmatch(r'I+', t) and len(t) > 3:
        k = len(t); out = []
        while k > 0: p = min(3, k); out.append('I' * p); k -= p
        return out
    return t.split('_')
words = []
for r in rows:
    s = (r.get('signs') or '').strip()
    if not s or s.startswith('HEAD:'): continue
    gs = solve.entry_groups(s)
    if (all(t.startswith('{') for g in gs for t in g) and any(len(t) > 4 for g in gs for t in g)) or s == '?': continue
    for g in gs:
        w = [x for t in g for x in first(t)]
        if w: words.append(w)
from collections import Counter
F = Counter(x for w in words for x in w); signs = [s for s, _ in F.most_common() if s != '?']
free = [s for s in signs if s not in fixed]
ES = 'eaosrnidlctumpbgvyqhfzjx'
def sc(key):
    lp = 0.0
    for w in words:
        x = '^' + ''.join(key.get(t, '#') for t in w) + '$'
        lp += sum(M.get(x[i:i+3], floor) for i in range(len(x) - 2))
    return lp
rnd = random.Random(2); best = (-1e18, None)
for rs in range(R):
    key = dict(fixed); avail = [c for c in ES if c not in fixed.values()]
    order = free[:]
    if rs: rnd.shuffle(order)
    pool = avail[:]
    if rs: rnd.shuffle(pool)
    for i, s in enumerate(order): key[s] = pool[i] if i < len(pool) else '#'
    cur = sc(key); T = 20.0
    for it in range(IT):
        if rnd.random() < 0.6 and len(free) > 1:
            a, b = rnd.sample(free, 2); key[a], key[b] = key[b], key[a]; new = sc(key)
            if new >= cur or rnd.random() < math.exp((new - cur) / T): cur = new
            else: key[a], key[b] = key[b], key[a]
        else:
            unused = [c for c in ES if c not in key.values()]
            if not unused: continue
            a = rnd.choice(free); old = key[a]; key[a] = rnd.choice(unused); new = sc(key)
            if new >= cur or rnd.random() < math.exp((new - cur) / T): cur = new
            else: key[a] = old
        T = max(0.3, T * 0.9997)
    hits = solve.score(rows, key, W)[0]
    print('restart', rs, round(cur), 'dict hits', hits, flush=True)
    if cur > best[0]: best = (cur, dict(key), hits)
json.dump(best[1], open(outp, 'w'), indent=1, ensure_ascii=False)
print('BEST dict hits', best[2], 'of', solve.score(rows, best[1], W)[1]); print({s: best[1][s] for s in signs})
