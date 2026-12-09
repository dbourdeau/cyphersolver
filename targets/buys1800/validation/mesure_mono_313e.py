#!/usr/bin/env python3
# usage: mesure_mono.py TABLE.tsv CHIFFRE.txt CLAIR.txt GRAINE
# PROPOSITION de métrique pour PREREG-313d (à accepter ou refuser AVANT la mesure ; ne rien y changer après).
#   S_mono = part des LETTRES décodées (groupes connus de la table, valeur >= 2 lettres) que l'on peut placer dans le clair
#   comme sous-chaînes EXACTES, dans l'ordre du chiffre (appariement monotone de poids maximal), chaque groupe devant tomber
#   à moins de 0,08*L + 15 lettres de sa position proportionnelle (rang du groupe / nb de groupes * L).
#   200 témoins : mêmes codes, valeurs permutées (graine fixée). Mêmes seuils que la barre du fil :
#   PASS si S_mono >= 0,85 ET S_mono >= max(témoins) + 0,30 ; NON CONCLUANT si moins de 150 lettres décodées ; sinon ECHEC.
# Normalisation et lecture des fichiers : identiques à mesure_plages.py.
import sys, re, random, unicodedata
import numpy as np
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if 'a' <= c <= 'z')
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
def mono(T, G, C, occ):
    L = len(C); N = len(G); f = np.zeros(L+1); tot = 0; w = 0.08*L + 15
    for i, g in enumerate(G):
        v = T.get(g)
        if not v or len(v) < 2: continue
        tot += len(v)
        if v not in occ:
            o = []; p = C.find(v)
            while p >= 0: o.append(p); p = C.find(v, p+1)
            occ[v] = np.array(o, dtype=np.int64)
        o = occ[v]; o = o[np.abs(o - i/N*L) <= w]
        if len(o) == 0: continue
        cand = f.copy(); np.maximum.at(cand, o+len(v), f[o]+len(v)); f = np.maximum.accumulate(cand)
    return (f[L]/tot if tot else 0.0), tot
T = table(sys.argv[1]); G = groups(sys.argv[2]); C = clair(sys.argv[3]); seed = int(sys.argv[4]); occ = {}
couv = sum(1 for g in G if g in T)/len(G); s, tot = mono(T, G, C, occ)
rnd = random.Random(seed); codes = list(T); vals = [T[c] for c in codes]; ctl = []
for _ in range(200):
    v = vals[:]; rnd.shuffle(v); ctl.append(mono(dict(zip(codes, v)), G, C, occ)[0])
mx = max(ctl)
verdict = 'NON CONCLUANT' if tot < 150 else ('PASS' if s >= 0.85 and s >= mx + 0.30 else 'ECHEC')
print(f"groupes={len(G)} table={len(T)} couverture={couv:.4f} lettres_clair={len(C)} lettres_decodees={tot} S_mono={s:.4f} temoins_max={mx:.4f} temoins_moy={sum(ctl)/len(ctl):.4f} ecart_max={s-mx:+.4f} -> {verdict}")
