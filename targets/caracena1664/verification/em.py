import sys,math,collections,re
sys.path.insert(0,__file__.rsplit('/',1)[0]); from common import *
T=toks('readerB.txt','p1|p2'); C=clear('clear_81-35.txt')
print(len(T),len(C))
seed={}
for l in open(W+'seed.tsv'):
    if l.strip() and not l.startswith('#'): s,v=l.rstrip('\n').split('\t')[:2]; seed[s]=v
def run(key,band=None):
    n,m=len(T),len(C); prev={0:0.0}; back=[]
    for i,t in enumerate(T):
        cur={};bk={}
        code=iscode(t); maxl=16 if code else 4
        for j,c in prev.items():
            if t in key:
                v=key[t]; Ls=range(max(0,len(v)-1),len(v)+2)
            else: Ls=range(0,maxl+1)
            for L in Ls:
                if j+L>m: break
                s=C[j:j+L]
                if t in key:
                    v=key[t]; w=0 if s==v else (1.5 if L!=len(v) else 1.2)*(1+sum(a!=b for a,b in zip(s,v)))
                else:
                    w=2.5+ (0 if (code and L>=2) or (not code and 1<=L<=2) else 1.0*abs(L-1.5))
                    if t=='?': w=1.0
                x=c+w
                if x<cur.get(j+L,1e18): cur[j+L]=x; bk[j+L]=j
        b=min(cur.values()); cur={j:v for j,v in cur.items() if v<b+30}
        back.append(bk); prev=cur
    j=m if m in prev else max(prev); out=[]; cost=prev[j]
    for i in range(n-1,-1,-1):
        k=back[i][j]; out.append((T[i],C[k:j])); j=k
    return cost,out[::-1]
key=dict(seed)
for it in range(8):
    cost,al=run(key)
    obs=collections.defaultdict(collections.Counter)
    for t,s in al: obs[t][s]+=1
    new=dict(seed)
    for t,c in obs.items():
        if t in seed or t=='?': continue
        s,k=c.most_common(1)[0]; tot=sum(c.values())
        if tot>=2 and k/tot>=0.6: new[t]=s
    print(it,round(cost,1),len(new),sum(1 for t,s in al if t in key and key[t]==s))
    if new==key: break
    key=new
import json; json.dump({'key':key,'obs':{t:dict(c) for t,c in obs.items()},'al':al},open(W+'tools/em_out.json','w'),ensure_ascii=False,indent=0)
for t,c in sorted(obs.items(),key=lambda x:-sum(x[1].values())): print(t,sum(c.values()),key.get(t,'-'),dict(c.most_common(4)))
