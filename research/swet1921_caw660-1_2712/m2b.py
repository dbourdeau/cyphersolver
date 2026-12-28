import sys,random; W=sys.argv[1]; sys.argv=[0,W]
exec(open(W+'/run.py').read().split("if __name__")[0])
o=[r['order'] for r in OR if r['codes']==['034']][0]; print(len(o))
def S(g):
    B=body(g); it=[]
    for k in range(1,15):
        for p in range(1,len(B)+1):
            q=B[:p]+['?????']*k+B[p:]; s=stream(q)
            for f in range(5):
                if (len(s)-f)%2==0: it.append((o,s[:len(s)-f]))
    sc=ev('ru',it); i=max(range(len(sc)),key=sc.__getitem__); return sc[i],it[i][1]
g=G('749'); x,s=S(g); print('M2b 749',x); print(dec('ru',o,s))
rng=random.Random(749); nul=[S(shuf(g,rng))[0] for _ in range(200)]; print('null max',max(nul))
