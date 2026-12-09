#!/usr/bin/env python3
# usage: mesure_plages.py TABLE.tsv CHIFFRE.txt CLAIR.txt GRAINE
# Mesure par plages (reprise de mesure_vh3.py, inv. 241, sans changement de fond) avec la barre du fil 🔓 (09/12/2026) :
#   S = part des plages décodées (suites de groupes connus, >= 5 lettres) retrouvées dans le clair à <= floor(n/5) éditions.
#   200 témoins : mêmes codes, valeurs permutées au hasard (graine fixée).
#   PASS si S >= 0,85 ET S >= max(témoins) + 0,30 ; NON CONCLUANT si moins de 8 plages ; sinon ECHEC.
# TABLE.tsv : colonnes code <TAB> valeur (lignes # ignorées ; en-tête 'code' ignoré ; valeur vide ignorée).
import sys, re, random, unicodedata
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if 'a' <= c <= 'z')
    return s.replace('j', 'i').replace('v', 'u').replace('y', 'i')
def groups(path):
    g = []
    for l in open(path, encoding='utf-8'):
        if not l.strip() or l.startswith('#'): continue
        l = l.split('#')[0]
        for t in l.split():
            if re.fullmatch(r'L\d+', t): continue
            t = re.sub(r'\[.*?\]', '', t).rstrip('?')
            if re.match(r'\d', t): g.append(t)
    return g
def table(path):
    T = {}
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p = l.rstrip('\n').split('\t')
        if p[0] == 'code' or len(p) < 2: continue
        v = norm(p[1])
        if v: T[p[0].strip()] = v
    return T
def clair(path):
    return norm(' '.join(l for l in open(path, encoding='utf-8') if not l.startswith('#')))
def lev_sub(r, C, k):
    prev = [0]*(len(C)+1)
    for i, a in enumerate(r, 1):
        cur = [i]+[0]*len(C)
        for j, b in enumerate(C, 1):
            cur[j] = min(prev[j]+1, cur[j-1]+1, prev[j-1]+(a != b))
        prev = cur
    return min(prev) <= k
def runs(T, G):
    out, cur = [], []
    for g in G:
        if g in T: cur.append(T[g])
        else:
            if cur: out.append(''.join(cur)); cur = []
    if cur: out.append(''.join(cur))
    return [r for r in out if len(r) >= 5]
def rate(T, G, C):
    R = runs(T, G)
    if not R: return 0.0, 0
    return sum(lev_sub(r, C, len(r)//5) for r in R)/len(R), len(R)
T = table(sys.argv[1]); G = groups(sys.argv[2]); C = clair(sys.argv[3]); seed = int(sys.argv[4])
couv = sum(1 for g in G if g in T)/len(G)
s, nR = rate(T, G, C)
rnd = random.Random(seed); codes = list(T); vals = [T[c] for c in codes]; ctl = []
for _ in range(200):
    v = vals[:]; rnd.shuffle(v); ctl.append(rate(dict(zip(codes, v)), G, C)[0])
mx = max(ctl)
if nR < 8: verdict = 'NON CONCLUANT'
elif s >= 0.85 and s >= mx + 0.30: verdict = 'PASS'
else: verdict = 'ECHEC'
print(f"groupes={len(G)} table={len(T)} couverture={couv:.4f} lettres_clair={len(C)} plages>=5={nR} S={s:.4f} temoins_max={mx:.4f} temoins_moy={sum(ctl)/len(ctl):.4f} ecart_max={s-mx:+.4f} -> {verdict}")
