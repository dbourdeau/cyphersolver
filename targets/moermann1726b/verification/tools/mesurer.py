# mesurer.py corpus.txt minimum cle.tsv pages... : jonctions sur les nombres communs aux deux copies ; graine 1 : 200 temoins, puis 5 x 1000
import sys,random; sys.path.insert(0,'outils')
co,mn,cl,pages=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4:]; sys.argv=['x',co,cl]
import mesure137 as M, lire as L, glob
S=[];tot=0
for p in pages:
    a,b=[{k:v for f in sorted(glob.glob(f'copies/*-{z}.txt')) for k,v in L.lire(f).items()} for z in 'ab']
    s=[]
    for x,y in L.aligner(a.get(p,[]),b.get(p,[])):
        if x=='#' or y=='#': s.append('#')
        else: s.append(L.commun(x,y))
    S.append(s)
P=M.paires(S); s=M.score(P,M.cle); G=[t for x in S for t in x if t not in(None,'#')]
print(co,cl,'nombres communs',len(G),'avec valeur',sum(t in M.cle for t in G),'jonctions',len(P),'score',round(s,3))
A=[M.temoins(P,g,False) for g in range(1,6)];B=[M.temoins(P,g,True) for g in range(1,6)]
print(' 200 temoins : meilleur',round(max(A[0][:200]),3),'; meme longueur',round(max(B[0][:200]),3),'; 5000 :',round(max(map(max,A)),3),round(max(map(max,B)),3))
print(' REUSSITE' if len(P)>=mn and s>max(A[0][:200]) and s>max(B[0][:200]) else ' ECHEC')
