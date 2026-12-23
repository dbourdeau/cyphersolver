"""Checker's own control: homophonic solver on MY copy (n = one shape), different corpus (Groen IV + Supplement, not Groen I), iterated local search."""
import re,sys,unicodedata,numpy as np,random,os
from multiprocessing import Pool
R='../../sources/raw/nassau1574_2026-12-22/'
DE=set('und das die der den zu ist nit nicht wir ich ihr sich auch mit von uns so wie dan haben werden sein wol'.split())
AL='abcdefghiklmnoprstuyz';A=len(AL);IX={c:i for i,c in enumerate(AL)}
def fold(s):
    s=unicodedata.normalize('NFD',s.lower().replace('ß','ss'))
    s=''.join(c for c in s if 'a'<=c<='z').replace('w','uu').replace('v','u').replace('j','i').replace('q','k').replace('x','ks')
    return s
def corpus():
    o=[]
    for f in('groen_IV.txt','groen_supp.txt'):
        for p in open(R+f,encoding='utf8',errors='replace'):
            w=re.findall(r'[a-zäöüß]+',p.lower())
            if len(w)>=8 and sum(x in DE for x in w)/len(w)>.15:o.append(p)
    return fold(' '.join(o))
def lm(t):
    x=np.array([IX[c] for c in t if c in IX]);N=[None]
    p=np.bincount(x,minlength=A)+.5;p=p/p.sum();uni=p.copy()
    for n in(2,3,4):
        idx=np.zeros(len(x)-n+1,int)
        for k in range(n):idx=idx*A+x[k:len(x)-n+1+k]
        c=np.bincount(idx,minlength=A**n).reshape(-1,A).astype(float)
        T=(c>0).sum(1,keepdims=True);S=c.sum(1,keepdims=True)
        back=np.tile(p.reshape(-1,A) if n>2 else p.reshape(1,A),(A**(n-1)//(p.size//A),1))
        p=((c+T*back)/np.maximum(S+T,1e-9)) ; p=np.where(S+T==0,back,p); p=p.ravel()
    return np.log(p),uni
def mine():
    s=[]
    for l in open('my_copy.txt'):
        if l[0]!='#':s+=[a.rstrip('?') for a in l.split()[1:] if a not in './~']
    return s
def score(k,st):
    s=k[st];N=len(s);c=np.bincount(s,minlength=A)
    return LP[((s[:-3]*A+s[1:-2])*A+s[2:-1])*A+s[3:]].sum()-N*((c/N-UNI)**2/UNI).sum()*1.0
def climb(k,st,ns,rng):
    cur=score(k,st);imp=True
    while imp:
        imp=False
        mv=[(x,y,0) for x in range(ns) for y in range(A)]+[(x,y,1) for x in range(ns) for y in range(x)]
        rng.shuffle(mv)
        for x,y,sw in mv:
            o=k.copy()
            if sw:k[x],k[y]=k[y],k[x]
            else:k[x]=y
            n=score(k,st)
            if n>cur+1e-9:cur=n;imp=True
            else:k[:]=o
    return cur
def run(a):
    st,ns,seed,kicks=a;rng=random.Random(seed);k=np.array([rng.randrange(A) for _ in range(ns)])
    b=climb(k,st,ns,rng);bk=k.copy()
    for _ in range(kicks):
        k=bk.copy()
        for x in rng.sample(range(ns),4):k[x]=rng.randrange(A)
        c=climb(k,st,ns,rng)
        if c>b:b=c;bk=k.copy()
    return b,bk
TXT=corpus();LP,UNI=lm(TXT)
if __name__=='__main__':
    print('corpus letters',len(TXT));S=mine();ty=sorted(set(S));ns=len(ty);st=np.array([ty.index(x) for x in S]);N=len(st)
    KEY={'1':'e','3':'a','5':'n','7':'u','x':'i','v':'r','w':'h','2':'d','X':'t','0':'g','4':'c','D':'o','6':'l','Z':'z','L':'s','n':'s','q':'m','e':'k','8':'b','P':'p','9':'f'}
    kk=np.array([IX[KEY[t]] for t in ty]);print('signs',N,'types',ns,'their key scores',round(score(kk,st)/N,3))
    STARTS=16;KICKS=25;jobs=[(st,ns,s,KICKS) for s in range(STARTS)]
    # plant: a held-in-style German plain text is not used from the corpus; instead a text from Groen I (not in this model)
    g=[p for p in open('../../sources/raw/nassau1574_rest_2026-12-22/groen_I.txt',encoding='utf8') if len(p)>600 and sum(x in DE for x in re.findall(r'[a-zäöüß]+',p.lower()))/max(1,len(p.split()))>.2]
    pl=[c for c in fold(g[len(g)//2]) if c in IX][:364];rr=random.Random(9)
    sy=[c+(str(rr.randrange(3)) if c=='s' else '') for c in pl];pt=sorted(set(sy));pst=np.array([pt.index(x) for x in sy])
    sets=[('REAL',st,ns),('PLANT',pst,len(pt))]
    for q in range(6):
        z=st.copy();np.random.default_rng(100+q).shuffle(z);sets.append((f'SHUF{q}',z,ns))
    with Pool(12) as P:
        for nm,z,n in sets:
            r=sorted(P.map(run,[(z,n,s,KICKS) for s in range(STARTS)]),key=lambda t:-t[0]);b,k=r[0]
            print(nm,'best',round(b/len(z),3),'starts within 0.5 of best',sum(t[0]>b-.5 for t in r),'all',[round(t[0]/len(z),2) for t in r],flush=True)
            print('  ',''.join(AL[i] for i in k[z])[:150])
            if nm=='REAL':
                print('   key',{t:AL[i] for t,i in zip(ty,k)});print('   disagree with their key:',{t:(AL[i],KEY[t]) for t,i in zip(ty,k) if AL[i]!=KEY[t]})
                two=[t for t in r if t[0]<b-.5];
                if two:print('   next distinct',round(two[0][0]/N,3),''.join(AL[i] for i in two[0][1][z])[:120])
            if nm=='PLANT':print('   accuracy',sum(AL[i]==a for i,a in zip(k[z],pl))/len(pl))
    print('margin per sign: second-best value and loss (nats) with all other signs fixed')
    b0=score(kk,st)
    for t in sorted(range(ns),key=lambda i:(st==i).sum()):
        o=[]
        for a in range(A):
            if a!=kk[t]:
                k=kk.copy();k[t]=a;o.append((b0-score(k,st),AL[a]))
        o.sort();print('  ',ty[t],KEY[ty[t]],'n=%d'%(st==t).sum(),'second:',o[0][1],round(o[0][0],1),o[1][1],round(o[1][0],1))
