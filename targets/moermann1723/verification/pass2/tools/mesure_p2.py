# usage : mesure_p2.py corpus.txt cle.tsv c1.txt c2.txt   (seconde passe : alignement par bande entiere, sans selection)
import sys, os, re, math, random, itertools, unicodedata
NOEUD = os.environ.get('NOEUD', '8')   # valeur du noeud couche : 8 (protocole wien137) ; 0 = ancienne lecture de wien145, sans critere
from difflib import SequenceMatcher
from collections import Counter
def norm(s):
    s = s.lower().replace('ß', 'ss').replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if c.isalpha() and c.isascii())
    return s.replace('j', 'i').replace('y', 'i').replace('v', 'u')
txt = open(sys.argv[1], encoding='utf-8').read()
a = txt.find('*** START'); b = txt.find('*** END'); txt = norm(txt[a:b] if a >= 0 and b > 0 else txt)
C3, C2 = Counter(zip(txt, txt[1:], txt[2:])), Counter(zip(txt, txt[1:])); C1 = Counter(txt); N = len(txt)
def p1(c): return (C1[c] + 1) / (N + 26)
def p2(a, b): return (C2[a, b] + 20 * p1(b)) / (C1[a] + 20)
def lp(a, b, c): return math.log((C3[a, b, c] + 20 * p2(b, c)) / (C2[a, b] + 20))
from functools import lru_cache
@lru_cache(None)
def jonction(u, v):
    s = u + v; k = len(u); r = [lp(s[i-2], s[i-1], s[i]) if i > 1 else math.log(p2(s[i-1], s[i])) for i in range(k, min(k + 2, len(s)))]
    return sum(r) / len(r)
cle = {r[0]: norm(r[1]) for r in (l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf-8')) if r[0].isdigit()}
def lectures(t):
    t = t.replace('?', '')
    if '_' in t: return set()
    parts = re.findall(r'\(([^)]*)\)|([0-9w])', t); opts = []
    for alt, c in parts: opts.append(alt.split('/') if alt else [c])
    out = {''.join(x) for x in itertools.product(*opts)}
    return {y for x in out for y in ((x.replace('w', '0'), x.replace('w', '00')) if NOEUD == '0' else (x.replace('w', '8'),)) if y.isdigit()}
def jetons(l):
    l = re.sub(r'\[barre:[^\]]*\]', ' ', l); l = re.sub(r'\[ajout:([^\]]*)\]', r' \1 ', l); l = re.sub(r'\[(coupee|glose:[^\]]*)\]', ' ', l)
    l = re.sub(r'\{[^}]*\}', ' # ', l)
    return ['#' if x == '#' else lectures(x) for x in l.split() if x == '#' or re.search(r'[0-9w_]', x)]
def choix(s): 
    k = sorted((x for x in s if x in cle), key=lambda x: (len(x), x)); return k[0] if k else (min(s, key=lambda x: (len(x), x)) if s else None)
def accorde(x, y):
    # alignement par programmation dynamique ; '#' = clair, None = groupe non retenu
    n, m = len(x), len(y); D = [[0] * (m + 1) for _ in range(n + 1)]
    ok = lambda a, b: (a == '#' and b == '#') or (a != '#' and b != '#' and bool(a & b))
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            D[i][j] = max(D[i+1][j], D[i][j+1], D[i+1][j+1] + (1 if ok(x[i], y[j]) else 0))
    i = j = 0; r = []
    while i < n and j < m:
        if ok(x[i], y[j]) and D[i][j] == D[i+1][j+1] + 1: r.append('#' if x[i] == '#' else choix(x[i] & y[j])); i += 1; j += 1
        elif D[i][j] == D[i+1][j+1]: r.append('#' if '#' in (x[i], y[j]) else None); i += 1; j += 1
        elif D[i][j] == D[i+1][j]: r.append('#' if x[i] == '#' else None); i += 1
        else: r.append('#' if y[j] == '#' else None); j += 1
    return r + ['#' if t == '#' else None for t in x[i:] + y[j:]]
def suites(lignes): # lignes = [(passage, [jetons])]
    out = []; 
    for _, g in itertools.groupby(lignes, key=lambda z: z[0]): out.append([t for _, js in g for t in js])
    return out
def paires(S): return [(u, v) for s in S for u, v in zip(s, s[1:]) if u not in (None, '#') and v not in (None, '#') and u in cle and v in cle]
def score(P, k): return sum(jonction(k[u], k[v]) for u, v in P) / max(len(P), 1)
def temoins(P, g, classes):
    r = random.Random(g); ks = sorted(cle, key=int); T = []
    G = [ks] if not classes else [[x for x in ks if len(cle[x]) == n] for n in sorted({len(v) for v in cle.values()})]
    for _ in range(1000):
        k = {}
        for c in G: vs = [cle[x] for x in c]; r.shuffle(vs); k.update(zip(c, vs))
        T.append(score(P, k))
    return T
def rapport(S, criteres):
    P = paires(S); s = score(P, cle); G = [t for x in S for t in x if t not in (None, '#')]
    print(f'groupes retenus {len(G)}, dans la cle {sum(t in cle for t in G)}, jonctions {len(P)}, score {s:.3f}')
    A = [temoins(P, g, False) for g in (1, 2, 3, 4, 5)]; B = [temoins(P, g, True) for g in (1, 2, 3, 4, 5)]
    q = [sum(t < s for t in x) / 10 for x in B]
    print('temoins libres : meilleur par graine', [round(max(x), 3) for x in A], 'moyenne', round(sum(map(sum, A)) / 5000, 3))
    print('temoins meme longueur : meilleur par graine', [round(max(x), 3) for x in B], 'part battue %', q)
    if criteres: print('REUSSITE' if len(P) >= 40 and s > max(map(max, A)) and min(q) >= 99 else 'ECHEC', '(exige : 40 jonctions, au-dessus des 5000 temoins libres, 99 % des temoins de meme longueur a chaque graine)')
def lit(f):
    B = {}
    for l in open(f, encoding='utf-8'):
        r = re.match(r'(b\d\d)\.(m?)\d+:\s*(.*)', l)
        if r: B.setdefault((r[1], r[2]), []).append(r[3])          # corps et marge de chaque bande a part
    return {k: jetons(' '.join(v)) for k, v in B.items()}
if __name__ == '__main__':
    c1, c2 = lit(sys.argv[3]), lit(sys.argv[4]); u = lambda j: ['#' if t == '#' else (choix(t) if t else None) for t in j]
    cles = sorted(set(c1) | set(c2)); L = [(k, accorde(c1.get(k, []), c2.get(k, []))) for k in cles]
    L1, L2 = [(k, u(c1.get(k, []))) for k in cles], [(k, u(c2.get(k, []))) for k in cles]
    n1, n2 = (sum(t != '#' for _, j in q for t in j) for q in (L1, L2)); print('valeur du noeud', NOEUD, '; nombres copie 1', n1, 'copie 2', n2)
    print('--- deux copies d accord' + (' (MESURE)' if NOEUD == '8' else ' (sans critere)')); rapport(suites(L), NOEUD == '8')
    print('--- sans critere : copie 1 seule'); rapport(suites(L1), False); print('--- sans critere : copie 2 seule'); rapport(suites(L2), False)
