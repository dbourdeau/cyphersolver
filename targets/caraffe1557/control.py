"""Held-out test. Sign values are learned by script from f. 35r only (runs 1-7: signs of passes/blind_transcription.txt, hashed before the
period copy was read in full, and the copy's text for the same runs, f. 39r), then applied unchanged to the spelled words of f. 35v
(runs 8-13). Counted: letter signs whose learned value is the one the period copy f. 39r-v asks for.
Learning: EM over monotone alignments; a sign may stand for 0 to 13 letters, long and empty values are penalised.
Control: the learned values are shuffled among the signs, 2,000 times. python targets/caraffe1557/control.py"""
import collections, difflib, math, random, re
from decode import H, norm
CLEAR = ["qu'il semble par la facon de faire dont l'on use a l'endroict de", "que l'on se contente qu'elle ne face autre effect que asseurer l'execution des promesses que le roy phillipe",
 "que le pape et les ministres du duc de florence", "audict roy philippe pour luy donner advis qu'ilz avoient accorde ensemble le mariage du", "filz du",
 "avecq la fille du duc de florence", "syenne entre leurs mains et que le roy face le semblable du reste des places qu'il tient du syennois et le baillast", "dudict mariage a la maison carraffe"]
VERSO = ["que la promesse dont le", "parla hier appart a", "apres le conseil", "passa hier audict conseil", "porte que", "a promis audict", "faire bailler la legation davignon et tous les benefices que le cardinal farnaize a en france investir",
 "de parme et plaisance de la duche de castres et de la duche de bourbonois et dautres", "en france iusques a quarante mil escuz de rente", "le plus hardy promecteur qui aye iamais este"]
L = {m[1]: m[2] for m in (re.match(r'([rv]\d+) (.*)', l) for l in (H / 'passes/blind_transcription.txt').read_text(encoding='utf-8').splitlines()) if m}
def parts(side):
    t = ' '.join(v for k, v in L.items() if k[0] == side).replace('[struck sign]', '')
    return [p.replace('?', '').split() for p in re.split(r'\[[^]]*\]', t) if p.split()]
R = [p for p in parts('r') if p != ['4', '2']]
V = parts('v')
assert len(R) == len(CLEAR) and len(V) == len(VERSO), (len(R), len(V))
def prior(n): return math.log(.012) if n == 0 else 0. if n == 1 else -5 - .55 * n
def align(s, t, P):
    N, M = len(s), len(t); B = [[-1e9] * (M + 1) for _ in range(N + 1)]; back = {}
    B[0][0] = 0
    for i, x in enumerate(s):
        for j in range(M + 1):
            b = B[i][j]
            if b < -1e8: continue
            for n in range(0, min(13, M - j) + 1):
                v = t[j:j + n]; q = b + math.log((P[x][v] + .05 * math.exp(prior(n)) * (1 if n != 1 else .3)) / (sum(P[x].values()) + .1))
                if q > B[i + 1][j + n]: B[i + 1][j + n] = q; back[i + 1, j + n] = (j, v)
    out, j = [], M
    for i in range(N, 0, -1): j, v = back[i, j]; out.append(v)
    return out[::-1], B[N][M]
T = [norm(c) for c in CLEAR]
def learn(seed):
    rng = random.Random(seed); P = collections.defaultdict(collections.Counter)
    for s, t in zip(R, T):                                   # start: letters near the diagonal
        for i, x in enumerate(s):
            c = i / len(s) * len(t)
            for j, ch in enumerate(t): P[x][ch] += math.exp(-((j - c) / 6) ** 2) * (1 + .5 * rng.random())
    for it in range(12):
        Q = collections.defaultdict(collections.Counter); tot = 0
        for s, t in zip(R, T):
            a, sc = align(s, t, P); tot += sc
            for x, v in zip(s, a): Q[x][v] += 1
        w = max(0, .5 - it * .03)
        P = collections.defaultdict(collections.Counter, {x: collections.Counter({v: n for v, n in c.items()}) + collections.Counter({v: w * n / sum(P[x].values()) for v, n in P[x].items()}) for x, c in Q.items()})
    return tot, {x: c.most_common(1)[0][0] for x, c in P.items()}
def test(k):                                                 # letters matched in order against the copy, and letters produced
    hit = made = 0
    for s, t in zip(V, map(norm, VERSO)):
        d = ''.join(k.get(x, '') for x in s); made += len(d)
        hit += sum(b.size for b in difflib.SequenceMatcher(None, d, t, False).get_matching_blocks())
    return hit, made
if __name__ == '__main__':
    tot, k = max((learn(s) for s in range(4)), key=lambda x: x[0])
    from decode import key
    K = key(); single = [x for x in k if x in K and K[x]['part'] in ('letter', 'word')]
    bad = {x: (k[x], K[x]['letters']) for x in single if k[x] != norm(K[x]['letters'])}
    print('learned from f. 35r: %d signs; same value as key.tsv: %d; different (learned, key.tsv): %s' % (len(k), len(single) - len(bad), bad))
    vs = [x for s in V for x in s]
    print('f. 35v: %d signs, %d of them with a value learned on f. 35r' % (len(vs), sum(x in k for x in vs)))
    h, m = test(k); n = sum(len(norm(t)) for t in VERSO)
    print('learned key on f. 35v: %d letters made, %d match the period copy in order (copy: %d letters)' % (m, h, n))
    rng = random.Random(1557); s, v = list(k), list(k.values()); res = []
    for _ in range(2000): rng.shuffle(v); res.append(test(dict(zip(s, v)))[0])
    print('2000 shuffled keys: mean %.1f, best %d matching letters; at or above the learned key: %d' % (sum(res) / len(res), max(res), sum(x >= h for x in res)))
