"""How often does chance give a word reading this good?  python wcontrol.py wlm.pkl RUN width NC N seed
Our key against the same value sets dealt out at random over the same numbers; the search is the same for both."""
import sys,random,time
from wbeam import *
L=W(sys.argv[1]); run,width,NC,N,seed=sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
T={k:dict(v) for k,v in table.T.items()}; inv=inventory(); t0=time.time()
o=search(L,*R[run],width,NC,T,inv)[0]; ks=sorted(T); vs=[T[k] for k in ks]; rnd=random.Random(seed); top=[]
print('ours',run,round(o[0],1),o[1],flush=True)
while len(top)<N and time.time()-t0<68:
    rnd.shuffle(vs); r=search(L,*R[run],width,NC,dict(zip(ks,vs)),inv)
    top.append((round(r[0][0],1),r[0][1]) if r else (-999,''))
top.sort(reverse=True); print('n',len(top),'as good',sum(s>=o[0] for s,_ in top),top[:4])
