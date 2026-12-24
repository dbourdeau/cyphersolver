# usage: python3 check_1710_new.py <target folder>. Same measure as check_1706.py; protocol: PREREG-1710-new.md
import sys,collections,random
W=sys.argv[1]
def key(p,only=None):
    K={}
    for l in open(p):
        q=l.rstrip('\n').split('\t')
        if q[0]=='group' or q[1]=='-': continue
        if only and not any(x[0] in only for x in q[3].split()): continue
        K[q[0]]=q[1].split('/')[0]
    return K
def score(K,T,C):
    out=[];H=TT=0
    for r,g in T:
        t=C[r];m=len(t);F=[0]*(m+1);tot=0
        for x in g:
            if x not in K: continue
            v=K[x];L=len(v);tot+=L;N=F[:];p=t.find(v)
            while p>=0:
                N[p+L]=max(N[p+L],F[p]+L);p=t.find(v,p+1)
            for j in range(1,m+1):N[j]=max(N[j],N[j-1])
            F=N
        out.append((r,F[m],tot));H+=F[m];TT+=tot
    return H/TT,H,TT,out
def run(name,K,T,C):
    g=[x for _,a in T for x in a]; s=score(K,T,C)
    print(name,'groups',len(g),'covered',sum(x in K for x in g),'score %.4f'%s[0],s[1],'/',s[2],s[3])
    rng=random.Random(1710);c=[]
    for _ in range(200):
        by=collections.defaultdict(list);P={}
        for k,v in K.items():by[len(v)].append(k)
        for L,ks in by.items():
            vs=[K[k] for k in ks];rng.shuffle(vs);P.update(zip(ks,vs))
        c.append(score(P,T,C)[0])
    print('   controls max %.4f mean %.4f gap %.4f'%(max(c),sum(c)/200,s[0]-max(c)),'PASS' if s[0]-max(c)>=.15 else 'FAIL')
V=W+'/verification/'
T=[(l.split()[0],l.split()[1:]) for l in open(V+'new_passages_1710.txt')]; C=dict(l.strip().split('|') for l in open(V+'clear1710_new_normalised.txt'))
KP=V+'key_1706_1710_frozen.tsv'
run('main T0+T9',key(KP),[t for t in T if t[0] in C],C)
S=[l.rstrip('\n').split('|') for l in open(V+'segments_as_searched.txt')]
g=[l.split() for l in open(V+'turin_T1_T8_frozen.txt') if l[0]!='#']
run('secondary T1-T8, values attested in 1706 or 1708',key(KP,'MR'),[('S%d'%(i+1),x) for i,x in enumerate(g)],{'S%d'%(i+1):s[0] if not s[0][0].isdigit() and s[0][0]!='-' else s[1] for i,s in enumerate(S)})
