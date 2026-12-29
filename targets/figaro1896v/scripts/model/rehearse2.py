# rehearsal: an unseen writer's ads, 55% of the running words turned into code; how much does the joint method recover?
from joint2 import *
import sys,time
A=sys.argv[1];lam=float(sys.argv[2]);sd=int(sys.argv[3]);t=time.time()
S=[[w for w in b.replace("'","' ").replace('.',' ').replace(',',' ').replace('-',' ').split()][:40] for _,a,b in D if a==A][:60]
c=collections.Counter(w for s in S for w in s);N=sum(c.values());rng=random.Random(sd)
el=[w for w,n in c.items() if n>=2 and w in IX and len(w)>1];rng.shuffle(el)
# frequent content words are the likeliest to be coded
el.sort(key=lambda w:-c[w]*rng.uniform(.4,1));kn={};tot=0
for w in el:
    if tot>=.45*N:break
    tot+=c[w];kn[w]=None
print(A,'words',N,'coded types',len(kn),'share %.2f'%(tot/N))
v,n=decode(S,kn,{w for w in c if w not in kn},LAM=lam,restarts=3,sweeps=6,mx=6,seed=sd);T=tally(v)
for lo,hi in((2,3),(4,7),(8,99)):
    ws=[w for w in kn if lo<=c[w]<=hi]
    if ws:print('freq %d-%d: %d words, right %.0f%%; in any vote %.0f%%'%(lo,hi,len(ws),100*sum(T.get(w,[("",0,0)])[0][0]==w for w in ws)/len(ws),100*sum(w in [x[0] for x in T.get(w,[])] for w in ws)/len(ws)))
for k in(3,2,1):
    for mg in(0,3,6):
        ws=[w for w in kn if T[w][0][1]==k and mg<=T[w][0][2]<(mg+3 if mg<6 else 1e9)]
        if ws:print('votes',k,'margin',mg,'+',len(ws),'right %.0f%%'%(100*sum(T.get(w,[("",0,0)])[0][0]==w for w in ws)/len(ws)))
print('tokens right %.0f%%'%(100*sum(c[w] for w in kn if T.get(w,[("",0,0)])[0][0]==w)/tot),'%.0fs'%(time.time()-t));print([(w,c[w],T[w][0]) for w in sorted(kn,key=lambda w:-c[w])[:40]])
