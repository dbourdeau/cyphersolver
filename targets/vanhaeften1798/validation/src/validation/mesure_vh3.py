#!/usr/bin/env python3
# usage: mesure_vh3.py TABLE.tsv CHIFFRE.txt CLAIR.txt  (PREREG-VH-3) — mesure par plages, sans LCS global
import sys, random
exec(open('mesure_vh2.py').read().split("T = table")[0])   # norm, groups, table, clair (inchangés)
def lev_sub(r, C, k):
    # existe-t-il une sous-chaîne de C à distance d'édition <= k de r ? (Sellers)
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
T = table(sys.argv[1]); G = groups(sys.argv[2]); C = clair(sys.argv[3])
couv = sum(1 for g in G if g in T)/len(G)
s, nR = rate(T, G, C)
rnd = random.Random(1798); codes = list(T); vals = [T[c] for c in codes]; ctl = []
for _ in range(200):
    v = vals[:]; rnd.shuffle(v); ctl.append(rate(dict(zip(codes, v)), G, C)[0])
ctl.sort(); q99 = ctl[197]
nondisc = (nR < 8) or (q99 >= 0.9)
if nondisc: verdict = 'NON DISCRIMINANT'
elif couv >= 0.40 and s >= 0.50 and s - q99 >= 0.25: verdict = 'TABLE VALIDEE'
elif s - q99 < 0.10: verdict = 'ECHEC'
else: verdict = 'INDETERMINE'
print(f"groupes={len(G)} couverture={couv:.4f} plages>=5={nR} taux_plages={s:.4f} ctrl_q99={q99:.4f} ctrl_moy={sum(ctl)/len(ctl):.4f} ecart={s-q99:+.4f} -> {verdict}")
