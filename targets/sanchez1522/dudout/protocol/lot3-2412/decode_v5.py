"""decode.py SIGNS A|B : décodage brut, clé de codes inchangée."""
import sys, re, os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import tables5, tables as T
K=T.D2.D.load_key(os.path.join(H,'..','cle-gelee','key_codes.tsv')); S=getattr(T,sys.argv[2])
for l in open(sys.argv[1],encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    f=l.split(); o=[]
    for t in f[1:]:
        u=t.rstrip('?')
        if u in T.NULLS: o.append(' | '); continue
        if u.startswith('='): o.append(' «'+u[1:]+'» '); continue
        if u.startswith('['): o.append(' … '); continue
        if u in S: o.append(S[u]); continue
        if u in T.TO_REPO: o.append(' <'+u+'> '); continue
        o.append(' '+K[u]+' ' if u in K else ' <'+u+'> ')
    print(f[0],re.sub(' +',' ',''.join(o)).strip())
