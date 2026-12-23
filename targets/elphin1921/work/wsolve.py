"""Tools for the Waterford test (14 Dec 2026). '?' is an unknown cipher letter: it decodes to '?' and any quadgram
containing it is not scored (the same for every key). Constructions:
  layout(word): G.H.Q. 9 Mar 1921 / Sharkey: keyword + unused letters to 13 (J omitted), remaining 12 reversed beneath, 13th self.
  firstway(word): G.H.Q. 22 Jan 1921 (PORTSAID letter, p. 6): keyword letters paired in order with letters taken from Z
     upward, skipping letters already used; then the first unused letter from A downward paired with the next unused
     from Z upward, and so on (J omitted; a letter left over stands for itself)."""
import json, math, random, os
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'quadgrams.json'))); Q = D['q']; FL = D['floor']
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; A25 = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
def score(t):
    return sum(Q.get(t[i:i+4], FL) for i in range(len(t)-3) if '?' not in t[i:i+4])
def nscored(t): return sum(1 for i in range(len(t)-3) if '?' not in t[i:i+4])
def apply(k, ct): return ''.join('?' if c == '?' else k[A.index(c)] for c in ct)
def _kw(word):
    out = []
    for c in word.upper():
        c = 'I' if c == 'J' else c
        if c in A25 and c not in out: out.append(c)
    return out
def layout(word):
    top = _kw(word)
    if not 1 <= len(top) <= 13: return None
    for c in A25:
        if len(top) == 13: break
        if c not in top: top.append(c)
    bottom = sorted([c for c in A25 if c not in top], reverse=True)
    k = {c: c for c in A}
    for t, b in zip(top[:12], bottom): k[t], k[b] = b, t
    return ''.join(k[c] for c in A)
def firstway(word):
    kw = _kw(word)
    if not kw or len(kw) > 13: return None
    used = set(); pairs = []
    rev = [c for c in reversed(A25)]
    for c in kw:
        if c in used: continue
        used.add(c)
        p = next((r for r in rev if r not in used), None)
        if p is None: break
        used.add(p); pairs.append((c, p))
    rest = [c for c in A25 if c not in used]
    while len(rest) >= 2:
        a = rest.pop(0); b = rest.pop(); pairs.append((a, b))
    k = {c: c for c in A}
    for a, b in pairs: k[a], k[b] = b, a
    return ''.join(k[c] for c in A)
def rand_inv(rng):
    l = list(A); rng.shuffle(l); k = list(A)
    for i in range(0, 26, 2):
        a, b = A.index(l[i]), A.index(l[i+1]); k[a], k[b] = A[b], A[a]
    return k
def inv_move(k, rng):
    k = k[:]; x, y = rng.sample(range(26), 2); px, py = A.index(k[x]), A.index(k[y])
    if px == y: k[x], k[y] = A[x], A[y]; return k
    k[px], k[py] = A[px], A[py]; k[x], k[y] = A[y], A[x]
    if px != x and py != y: k[px], k[py] = A[py], A[px]
    return k
def gen_move(k, rng):
    k = k[:]; x, y = rng.sample(range(26), 2); k[x], k[y] = k[y], k[x]; return k
def anneal(ct, mode, restarts, seed, iters=20000):
    rng = random.Random(seed); out = []
    for r in range(restarts):
        k = rand_inv(rng) if mode == 'inv' else rng.sample(list(A), 26)
        s = score(apply(k, ct)); best = (s, k)
        for i in range(iters):
            T = 8.0*(1-i/iters)+0.05
            nk = inv_move(k, rng) if mode == 'inv' else gen_move(k, rng)
            ns = score(apply(nk, ct))
            if ns > s or rng.random() < math.exp((ns-s)/T):
                k, s = nk, ns
                if s > best[0]: best = (s, k)
        out.append((best[0], ''.join(best[1])))
    out.sort(reverse=True); return out
def dict_search(ct, words, builder):
    seen = {}
    for w in words:
        k = builder(w)
        if k is None or k in seen: continue
        seen[k] = (score(apply(k, ct)), w)
    return sorted(((s, w, k) for k, (s, w) in seen.items()), reverse=True)
