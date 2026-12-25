import random,re,sys; sys.path.insert(0,'.')
from decode import load,words,split_ind,dec
def norm(s): return re.sub('[^a-z]','',s.lower().replace('ij','i').replace('y','i').replace('j','i').replace('v','u').replace('c','k').replace('w','uu'))
def clear(p):
    t=''
    for l in open(p):
        if '|' in l and not l.startswith('#'): t+=l.split('|',1)[1].rstrip('\n')+' '
    t=re.sub(r'~~.*?~~','',t); t=re.sub(r'[()_^?]','',t)
    return [norm(w) for w in re.findall(r"[A-Za-zéèùüÿ']+",t) if norm(w)]
def lcs(a,b):
    p=[0]*(len(b)+1)
    for x in a:
        q=[0]
        for j,y in enumerate(b): q.append(p[j]+1 if x==y else max(p[j+1],q[j]))
        p=q
    return p[-1]
def run(cip,clr,K=None):
    K=K or load(); W=[(i,w) for _,i,w in split_ind(words(cip)) if i and len(w)>=3]; C=clear(clr)
    f=lambda k: lcs([norm(dec(k,i,w)) if '?' not in dec(k,i,w) else '#' for i,w in W],C)
    r=f(K); ctl={}
    for seed in (20261223,1673):
        g=random.Random(seed); s=[]
        for _ in range(200):
            k={}
            for ind in {i for i,_ in K}:
                n=[x for x in K if x[0]==ind]; v=[K[x] for x in n]; g.shuffle(v); k.update(zip(n,v))
            s.append(f(k))
        ctl[seed]=(sum(s)/200,max(s))
    print(cip,clr,'words>=3:',len(W),'found:',r,'%.3f'%(r/len(W)),'controls mean,max:',ctl)
if __name__=='__main__': run(*sys.argv[1:3])
