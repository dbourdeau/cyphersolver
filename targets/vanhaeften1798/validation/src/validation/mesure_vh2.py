#!/usr/bin/env python3
# usage: mesure_vh2.py TABLE.tsv CHIFFRE.txt CLAIR.txt  -> une ligne de résultat (PREREG-VH-1798)
import sys, re, random, unicodedata
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if 'a' <= c <= 'z')
    return s.replace('j', 'i').replace('v', 'u').replace('y', 'i')
def groups(path):
    g = []
    for l in open(path, encoding='utf-8'):
        if not l.strip() or l.startswith('#') or l.startswith('==') or 'CLAIR:' in l: continue
        l = l.split('#')[0]   # CORRECTION v2 : les commentaires de fin de ligne ne sont pas des groupes
        for t in l.split():
            if re.fullmatch(r'L\d+', t) or t in ('--','(',')','*'): continue
            t = re.sub(r'\[.*?\]', '', t).rstrip('?')
            if re.match(r'\d', t): g.append(t)   # CORRECTION v2 : seuls les jetons numériques sont des groupes
    return g
def table(path):
    T = {}
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p = l.rstrip('\n').split('\t')
        if p[0] == 'code' or len(p) < 3: continue
        if p[2].strip() != 'sûr': continue
        v = norm(p[1])
        if v: T[p[0].strip()] = v
    return T
def lcs(a, b):
    # LCS exacte, algorithme à bits parallèles (Hyyrö) : même valeur que la programmation dynamique, plus rapide
    n = len(a); mask = (1 << n) - 1; pos = {}
    for i, ch in enumerate(a): pos[ch] = pos.get(ch, 0) | (1 << i)
    v = mask
    for ch in b:
        u = v & pos.get(ch, 0)
        v = ((v + u) | (v - u)) & mask
    return n - bin(v).count('1')
def clair(path):
    return norm(' '.join(l for l in open(path, encoding='utf-8') if not l.startswith('#')))
T = table(sys.argv[1]); G = groups(sys.argv[2]); C = clair(sys.argv[3])
def score(T):
    D = ''.join(T.get(g, '') for g in G if g)
    return (lcs(D, C) / len(D) if D else 0.0), len(D)
s, nD = score(T)
couv = sum(1 for g in G if g and g in T) / len(G)
rnd = random.Random(1798); codes = list(T); vals = [T[c] for c in codes]; ctl = []
for _ in range(1000):
    v = vals[:]; rnd.shuffle(v); ctl.append(score(dict(zip(codes, v)))[0])
ctl.sort(); q99 = ctl[989]
verdict = 'TABLE VALIDEE' if (couv >= 0.40 and s >= 0.85 and s - q99 >= 0.08) else ('ECHEC' if s - q99 < 0.03 else 'INDETERMINE')
print(f"groupes={len(G)} table_sur={len(T)} couverture={couv:.4f} lettres_D={nD} lettres_C={len(C)} score={s:.4f} ctrl_q99={q99:.4f} ctrl_moy={sum(ctl)/1000:.4f} ctrl_max={ctl[-1]:.4f} ecart={s-q99:+.4f} -> {verdict}")
