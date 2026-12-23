import sys,random,collections,os
d=os.path.dirname(os.path.abspath(__file__))
nz=lambda s:s.replace('v','u').replace('j','i').replace('y','i')
def load(f):
    o=[]
    for l in open(os.path.join(d,f)):
        if l[0]=='#': continue
        if l[2:4]==': ': l=l[4:]
        for t in l.split():
            if '=' in t: a,b=t.split('=',1); o.append((a,nz(b)))
    return o
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
c=collections.OrderedDict()
for a,b in load('pairs_12_13_10.txt'): c.setdefault(a,collections.Counter())[b]+=1
K={a:v.most_common(1)[0][0] for a,v in c.items()}
H=load('holdout_15.txt'); ref=''.join(b for _,b in H)
def sc(K): 
    s=''.join(K.get(a,'') for a,_ in H); return 1-lev(s,ref)/max(len(s),len(ref))
if __name__=='__main__':
    cov=[(a,b) for a,b in H if a in K]
    print('table',len(K),'polyvalent',{a:dict(v) for a,v in c.items() if len(v)>1})
    print('groups',len(H),'covered',len(cov),'group agreement on covered %.4f'%(sum(K[a]==b for a,b in cov)/len(cov)))
    s=sc(K); ks=list(K); r=random.Random(1585); w=[]
    for _ in range(200):
        v=[K[k] for k in ks]; r.shuffle(v); w.append(sc(dict(zip(ks,v))))
    print('character agreement %.4f  best of 200 %.4f mean %.4f'%(s,max(w),sum(w)/200),'PASS' if s>=.85 and s>=max(w)+.3 else 'FAIL')
    print('differences',[(a,K[a],b) for a,b in cov if K[a]!=b]); print('not in table',[(a,b) for a,b in H if a not in K])
