import sys; sys.path.insert(0,'.')
from hae import *
T3=load('anciens/table-v3/TABLE-VH-v3.tsv');T4=load('TABLE-v4.tsv')
G=groups(['depot/transcription_v0277.txt','depot/transcription_v0278.txt']);C,B=clear(['clair-h1/H.txt'])
print('H groupes',len(G),'lettres',len(C))
for n,T in(('v3',T3),('v4',T4)):
    V={g:x[0] for g,x in T.items() if x[1]=='sure' and x[0]}
    cov=sum(g in V for g in G)/len(G); s,nR,q,m=m_runs(V,G,C); st,_,qs,_=m_runs(V,G,C,strict=True)
    print(f'{n} couverture {cov:.4f} plages {nR} taux {s:.4f} q99 {q:.4f} moy {m:.4f} ecart {s-q:+.4f} | strict {st:.4f} q99 {qs:.4f}',flush=True)
    if n=='v4': print('VALIDATED' if cov>=.55 and s>=.80 and s-q>=.40 and nR>=8 else 'NOT VALIDATED',flush=True)
s,occ,k,q,m=m_new(T3,T4,G,C,B)
print(f'nouvelles: {occ} occurrences, {k} codes, justes {s:.4f} q99 {q:.4f} moy {m:.4f}', 'INCONCLUSIVE' if occ<10 else 'PASS' if s>=.6 and s>q else 'FAIL')
