"""Align the 188 groups of the 1741 letter with the interlinear clear text of the time.
Usage: align_malbran.py CIPHER_COPY [controls] ; prints measure, controls, key."""
import sys, math, random, json
from collections import Counter, defaultdict

TEXT = """non qu elles contiennent rien dont
la cour de vienne puisse raisonnablement faire
un grief contre la notre mais il se peut monsieur
que vous trouviez d une dangereuse consequence
pour les suites qu une telle piece
soit sortie a votre insceu de la
chancellerie de l electeur de cologne vu
qu on pourroit en presumer que la maison
d autriche y conserve des partisans toujours
preste a la servir et que la meme
l entretient dans l esperance de gagner
entierement son altesse electorale
nous sommes monsieur le baron de vuetzele
ministre de baviere au college des
princes et moy a la decouverte de la
personne qui a produit cette piece si
nous y parvenons l un ou l autre
je ne manqueray pas monsieur de vous
en rendre compte""".split("\n")
LEN = {0: -4, 1: -2.2, 2: -.3, 3: 0, 4: -.2, 5: -.7, 6: -1.1, 7: -1.5, 8: -1.8, 9: -2.2, 10: -2.6, 11: -3, 12: -3.4}
DRIFT = 14; REUSE = 4.0; CROSS = 1.6; NOEND = 1.0

letters = ""; wend = set(); lend = []
for l in TEXT:
    for w in l.split():
        letters += w; wend.add(len(letters))
    lend.append(len(letters))
N = len(letters); wend.add(0)
CR = [[0]*13 for _ in range(N+1)]
for i in range(N+1):
    for L in range(13):
        if i+L <= N: CR[i][L] = sum(1 for k in range(i+1, i+L) if k in wend)

def dp(seq, ends, cur):
    """cur: list of current strings; returns new strings. ends[j]=line index if group j closes a line."""
    cnt = defaultdict(Counter)
    for g, v in zip(seq, cur):
        if v: cnt[g][v] += 1
    M = len(seq); best = {0: 0.0}; back = []
    for j, g in enumerate(seq):
        new = {}; bk = {}; c = cnt[g]; own = cur[j]
        centre = N * (j+1) / M
        for i, s in best.items():
            for L in range(13):
                k = i+L
                if k > N: break
                if ends[j] is not None:
                    if abs(k - lend[ends[j]]) > DRIFT: continue
                elif abs(k-centre) > 60: continue
                sc = s + LEN[L] - CROSS*CR[i][L] - (0 if k in wend else NOEND)
                if L:
                    v = letters[i:k]; n = c.get(v, 0) - (1 if v == own else 0)
                    if n > 0: sc += REUSE * min(n, 2)
                if sc > new.get(k, -1e9): new[k] = sc; bk[k] = L
        best = new; back.append(bk)
    k = N; out = []
    if k not in best: return None, -1e9
    tot = best[k]
    for j in range(M-1, -1, -1):
        L = back[j][k]; out.append(letters[k-L:k]); k -= L
    return out[::-1], tot

def measure(seq, val):
    d = defaultdict(Counter)
    for g, v in zip(seq, val):
        if v: d[g][v] += 1
    return sum(c.most_common(1)[0][1] for c in d.values() if c and c.most_common(1)[0][1] >= 2)

def solve(seq, ends, rng, restarts):
    best = (-1, -1e9, None)
    pos = defaultdict(list)
    for i, g in enumerate(seq): pos[g].append(i)
    for r in range(restarts):
        cur, _ = dp(seq, ends, [""]*len(seq))
        # seed: random start values for some repeated groups
        if r:
            for g, p in pos.items():
                if len(p) > 1 and rng.random() < .6:
                    v = cur[rng.choice(p)]
                    if v:
                        for i in p: cur[i] = v
        for _ in range(8):
            new, tot = dp(seq, ends, cur)
            if new == cur: break
            cur = new
        m = measure(seq, cur)
        if (m, tot) > best[:2]: best = (m, tot, cur)
    return best

if __name__ == "__main__":
    seq = []; ends = []; ln = 0
    for l in open(sys.argv[1], encoding="utf-8"):
        if l.startswith("C"):
            g = [x.rstrip("?") for x in l.split(":", 1)[1].split()]
            seq += g; ends += [None]*(len(g)-1) + [ln]; ln += 1
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rep = sum(c for c in Counter(seq).values() if c > 1)
    m, tot, val = solve(seq, ends, random.Random(1), 12)
    ctr = []
    for s in range(n):
        q = seq[:]; random.Random(1000+s).shuffle(q)
        ctr.append(solve(q, ends, random.Random(s), 12)[0])
    print("letters", N, "groups", len(seq), "distinct", len(set(seq)), "occurrences of repeated groups", rep)
    print("measure", m, "controls max", max(ctr) if ctr else None, "mean", sum(ctr)/len(ctr) if ctr else None, "n", n)
    j = 0
    for i, g in enumerate(seq):
        print(g + "=" + (val[i] or "-"), end=" ")
        if ends[i] is not None: print()
    d = defaultdict(Counter)
    for g, v in zip(seq, val): d[g][v] += 1
    print("REPEATED", {g: dict(c) for g, c in d.items() if sum(c.values()) > 1})
