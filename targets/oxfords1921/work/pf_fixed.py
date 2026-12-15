"""Playfair tools (round 3, 14 Dec 2026). 5x5 square, I and J merged (J read as I), keyword square = keyword letters
(repeats dropped) then the rest of the alphabet in order. Decryption of a digraph: same row -> letters to the left;
same column -> letters above; rectangle -> swap columns. '?' = unknown letter: the digraph decodes to '??'."""
import json, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'quadgrams.json'))); Q = D['q']; FL = D['floor']
A25 = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
def score(t): return sum(Q.get(t[i:i+4], FL) for i in range(len(t)-3) if '?' not in t[i:i+4])
def nsc(t): return sum(1 for i in range(len(t)-3) if '?' not in t[i:i+4])
def square(word):
    out = []
    for c in word.upper().replace('J', 'I'):
        if c in A25 and c not in out: out.append(c)
    return ''.join(out + [c for c in A25 if c not in out])
def decrypt(sq, ct):
    pos = {c: divmod(i, 5) for i, c in enumerate(sq)}; out = []
    for i in range(0, len(ct) - 1, 2):
        a, b = ct[i].replace('J', 'I'), ct[i+1].replace('J', 'I')   # post-freeze fix (14 Dec): cipher J read as I, as the plan states and pfsa.c does
        if a == '?' or b == '?': out.append('??'); continue
        (ra, ca), (rb, cb) = pos[a], pos[b]
        if ra == rb: out.append(sq[ra*5 + (ca-1) % 5] + sq[rb*5 + (cb-1) % 5])
        elif ca == cb: out.append(sq[((ra-1) % 5)*5 + ca] + sq[((rb-1) % 5)*5 + cb])
        else: out.append(sq[ra*5 + cb] + sq[rb*5 + ca])
    return ''.join(out)
def encrypt(sq, pt):
    pos = {c: divmod(i, 5) for i, c in enumerate(sq)}; out = []
    for i in range(0, len(pt) - 1, 2):
        a, b = pt[i], pt[i+1]; (ra, ca), (rb, cb) = pos[a], pos[b]
        if ra == rb: out.append(sq[ra*5 + (ca+1) % 5] + sq[rb*5 + (cb+1) % 5])
        elif ca == cb: out.append(sq[((ra+1) % 5)*5 + ca] + sq[((rb+1) % 5)*5 + cb])
        else: out.append(sq[ra*5 + cb] + sq[rb*5 + ca])
    return ''.join(out)
def prep(pt):   # standard Playfair preparation: J->I, X between doubled letters in a pair, X pad
    p = [c for c in pt.upper().replace('J', 'I') if c in A25]; out = []; i = 0
    while i < len(p):
        a = p[i]; b = p[i+1] if i + 1 < len(p) else 'X'
        if a == b: out += [a, 'X']; i += 1
        else: out += [a, b]; i += 2
    return ''.join(out)
def multi_score(sq, cts):
    ds = [decrypt(sq, c) for c in cts]
    return sum(score(d) for d in ds) / max(1, sum(nsc(d) for d in ds)), ds
def dict_search(cts, words):
    seen = {}
    for w in words:
        sq = square(w)
        if sq in seen: continue
        seen[sq] = (multi_score(sq, cts)[0], w)
    return sorted(((s, w, sq) for sq, (s, w) in seen.items()), reverse=True)
def moves(sq, rng):
    s = list(sq); m = rng.random()
    if m < 0.8:
        i, j = rng.sample(range(25), 2); s[i], s[j] = s[j], s[i]
    elif m < 0.88:
        r1, r2 = rng.sample(range(5), 2)
        for c in range(5): s[r1*5+c], s[r2*5+c] = s[r2*5+c], s[r1*5+c]
    elif m < 0.96:
        c1, c2 = rng.sample(range(5), 2)
        for r in range(5): s[r*5+c1], s[r*5+c2] = s[r*5+c2], s[r*5+c1]
    else: s = s[::-1]
    return ''.join(s)
def anneal(cts, restarts, seed, iters=30000, T0=12.0):
    rng = random.Random(seed); res = []
    N = max(1, sum(len(c) - 3 for c in cts))   # acceptance on totals (mean x N), temperature in log10 units
    for r in range(restarts):
        sq = ''.join(rng.sample(A25, 25)); s = multi_score(sq, cts)[0]; best = (s, sq)
        for it in range(iters):
            T = T0 * (1 - it/iters) + 0.005
            n = moves(sq, rng); ns = multi_score(n, cts)[0]
            if ns > s or rng.random() < math.exp((ns - s) * N / T):
                sq, s = n, ns
                if s > best[0]: best = (s, sq)
        res.append(best)
    res.sort(reverse=True); return res
