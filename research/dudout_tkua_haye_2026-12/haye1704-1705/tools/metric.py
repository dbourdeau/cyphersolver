import sys,os,json,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from align import *
def segs_restricted(gdirs,pages,key):
    """segments (codes,gloss) d'agents, glose présente, tous codes valués"""
    out=[]
    for d in gdirs:
        for lid,segs in read_gloss(d).items():
            if page(lid) not in pages: continue
            for s in segs:
                if s[0]=='CLEAR' or not s[1] or not s[0]: continue
                if all(c in key for c in s[0]): out.append((s[0],norm(s[1])))
    return out
def score_restricted(segs,key):
    dec=''.join(''.join(key[c] for c in cs) for cs,g in segs); gl=''.join(g for cs,g in segs)
    if not gl: return float('nan'),0
    return 1-lev(dec,gl)/max(len(dec),len(gl)),len(gl)
def score_full(P,key):
    L=0;M=0
    for pg,(codes,s) in P.items():
        dec=''.join(key.get(c,'') for c in codes)
        L+=lev(dec,s); M+=max(len(dec),len(s))
    return 1-L/M if M else float('nan')
def witnesses(key,n=200,seed=20261202):
    rnd=random.Random(seed); ks=sorted(key); vs=[key[k] for k in ks]; W=[]
    for _ in range(n):
        p=vs[:]; rnd.shuffle(p); W.append(dict(zip(ks,p)))
    return W
def score_align(P,key):
    """accord caractères : alignement monotone (DP, clé figée, codes non valués libres) entre les groupes
    et la glose ; somme lev(valeur, portion de glose alignée) sur les groupes valués / somme des longueurs."""
    E=0;M=0
    for pg,(codes,s) in P.items():
        sc,asg=align(codes,s,key)
        for c,sub in asg:
            if c in key:
                E+=lev(key[c],sub); M+=max(len(key[c]),len(sub))
    return (1-E/M) if M else float('nan'), M
