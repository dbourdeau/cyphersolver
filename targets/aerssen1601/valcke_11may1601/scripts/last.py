"""End of the long run: only values that translated runs support, and how good chance does. python last.py lm.pkl"""
import sys,random; from lm import LM; import table
from control import best
L=LM(sys.argv[1]); R=random.Random(2)
G={k:{x:0 for x in v} for k,v in table.T.items()}
for nm,toks,l,r in (('29..60','29 21 26 39 51 36 16 60'.split(),'',''),('27..1','27 13 44 16 29 21 26 39 51 36 16 60 1'.split(),'poursesoulagerde','pourueuquesanstrouble'),('16..1','16 29 21 26 39 51 36 16 60 1'.split(),'','')):
    s0,x0=best(toks,G,l,r); ks=list(G); vs=[G[k] for k in ks]; z=[]
    for _ in range(1500): R.shuffle(vs); z.append(best(toks,dict(zip(ks,vs)),l,r,60))
    z.sort(reverse=True); print(nm,round(s0,1),x0,'| shuffled as good',sum(s>=s0 for s,_ in z),'/1500 best',[(round(s,1),x) for s,x in z[:4]])
