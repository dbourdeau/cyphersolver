"""Crib dragging with the language model (task 5).
For a crib word and every placement that is consistent with the system, the key entries the crib implies are fixed and
the rest of the key is annealed (short run); the best placement's final score is kept. The same is done on 5 shuffled
copies of the figures; a crib counts only if the real best clearly beats every control best.
  poly   : Elio type (0 null). The crib's letters fall on consecutive non-zero figures (zeros skipped); placement is
           consistent when each letter keeps one figure and no figure gets more than 3 letters.
  pairhom: runs ('nom' view) with the null removed, cut into pairs; placement on pair boundaries inside one run;
           consistent when equal pairs carry equal letters.
usage: python cribs.py <system> <null|none> <iters> <crib1,crib2,...>"""
import sys, os, random, json, time
from common import model, runs, shuffle_runs, anneal, plain_per_letter, HERE
from systems import Poly, PairHom

system, null, iters, cribs = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].split(',')
L = model('la-letters', 4); al = L['alpha']; idx = L['M'].index

class FixedPoly(Poly):
    def __init__(self, L, fixed):
        super().__init__(L); self.fixed = fixed; self.LET = [x for x in range(L['A']) if x not in fixed]
    def random_key(self, rng):
        for _ in range(10000):
            owner = dict(self.fixed); owner.update({x: rng.choice(self.FIG) for x in self.LET})
            if self._ok(owner): return owner
        return None

class FixedPair(PairHom):
    def __init__(self, L, fixed):
        super().__init__(L); self.fixed = fixed
    def random_key(self, rng):
        k = super().random_key(rng); k.update(self.fixed); return k
    def mutate(self, k, rng):
        p = (rng.randrange(10), rng.randrange(10))
        if p in self.fixed: return None
        old = k[p]; k[p] = rng.randrange(self.A); return lambda: k.__setitem__(p, old)

def placements_poly(R, crib):
    flat = [d for r in R for d in r]
    nz = [i for i, d in enumerate(flat) if d != 0]
    c = [idx[ch] for ch in crib]
    for s in range(len(nz) - len(c) + 1):
        owner = {}; ok = True
        for j, x in enumerate(c):
            d = flat[nz[s + j]]
            if owner.get(x, d) != d: ok = False; break
            owner[x] = d
        if not ok: continue
        cnt = {}
        for x, d in owner.items(): cnt[d] = cnt.get(d, 0) + 1
        if max(cnt.values()) > 3: continue
        yield nz[s], owner

def placements_pair(R, crib):
    c = [idx[ch] for ch in crib]
    for ri, r in enumerate(R):
        pairs = [(r[i], r[i + 1]) for i in range(0, len(r) - 1, 2)]
        for s in range(len(pairs) - len(c) + 1):
            fx = {}; ok = True
            for j, x in enumerate(c):
                p = pairs[s + j]
                if fx.get(p, x) != x: ok = False; break
                fx[p] = x
            if ok: yield (ri, s), fx

def best_for(R, crib, rng):
    best = (-1e9, None, '')
    if system == 'poly':
        for pos, fx in placements_poly(R, crib):
            S = FixedPoly(L, fx)
            if S.random_key(rng) is None: continue
            sc, txt, _ = anneal(R, S, L, 1, iters, rng)
            if sc > best[0]: best = (sc, pos, txt)
    else:
        for pos, fx in placements_pair(R, crib):
            sc, txt, _ = anneal(R, FixedPair(L, fx), L, 1, iters, rng)
            if sc > best[0]: best = (sc, pos, txt)
    return best

R = runs('bare' if system == 'poly' else 'nom')
if system == 'pairhom' and null != 'none':
    R = [x for x in ([d for d in r if d != int(null)] for r in R) if x]
for crib in cribs:
    t0 = time.time(); SEED = int(os.environ.get("CRIBSEED", 1560)); rng = random.Random(SEED)
    real = best_for(R, crib, rng)
    ctrl = [best_for(shuffle_runs(R, random.Random(77 + c + SEED)), crib, rng)[0] for c in range(5)]
    name = f"crib_{system}_{null}_{crib}" + ("" if SEED == 1560 else f"_seed{SEED}")
    res = dict(run=name, crib=crib, system=system, null=null, iters=iters, real=round(real[0], 3),
               controls=sorted(round(x, 3) for x in ctrl), beats=bool(real[0] > max(ctrl)),
               margin=round(real[0] - max(ctrl), 3), placement=str(real[1]), text=real[2],
               plain_per_letter=round(plain_per_letter(real[2], L), 3), secs=round(time.time() - t0))
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    json.dump(res, open(os.path.join(HERE, 'out', name + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, 'WORKLOG_swarm.md'), 'a', encoding='utf-8') as f:
        f.write(f"- {time.strftime('%Y-%m-%d %H:%M')} {name}: {iters} iters per placement, real {res['real']}, "
                f"controls {res['controls']}, beats={res['beats']} (margin {res['margin']}); out: {real[2][:100]}\n")
    print(json.dumps(res, ensure_ascii=False), flush=True)
