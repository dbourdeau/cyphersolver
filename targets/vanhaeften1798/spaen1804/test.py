import re,random,itertools,unicodedata,math,collections,sys
import os
W=os.path.dirname(os.path.abspath(__file__))+'/'
SRC=W+'../validation/src/'
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if 'a'<=c<='z')
    return s.replace('ij','y')
T={}
for l in open(SRC+'pairs-2312/TABLE-v5.tsv'):
    c=l.rstrip('\n').split('\t')
    if len(c)>=3 and c[2]=='sure' and norm(c[1]): T[c[0]]=norm(c[1])
MAP={'v':'','+':'-','o':'"','#':'+',':':'°'}
pages=collections.defaultdict(list)
for l in open(W+'groups.txt'):
    t=l.split(); pages[t[0][:3]]+=t[1:]
def dec(seq,m,t): return [t.get(g[:-1]+m[g[-1]]) if g!='?' else None for g in seq]
clear=norm(re.sub(r'-\n','',open(W+'clear_0432_a.txt').read().split('1804\n',2)[2]))
def s1(m,t):
    d=dec(pages['432'],m,t); return sum(1 for a,b in zip(d,d[1:]) if a and b and len(a+b)>=5 and a+b in clear)
corp=''
for f in ['clairs-n23/CLAIR-N23','clairs-n26/CLAIR-N26-complet','clairs-n27/CLAIR-N27-complet','clairs/CLAIR-N29','clairs/CLAIR-N30','clairs/CLAIR-N31','clairs/CLAIR-N32','clairs/CLAIR-N33','clairs/ECART/CLAIR-N34']:
    x=open(SRC+f+'.txt').read()
    corp+=norm('\n'.join(l for l in x.split('\n') if not l.startswith('#')))
tri=collections.Counter(corp[i:i+3] for i in range(len(corp)-2)); bi=collections.Counter(corp[i:i+2] for i in range(len(corp)-1))
lp=lambda t: math.log((tri[t]+.1)/(bi[t[:2]]+2.6))
def s2(m,t):
    v=[];j=0
    for p in ('096','236','292'):
        d=dec(pages[p],m,t)
        for a,b in zip(d,d[1:]):
            if a and b:
                j+=1; s=a[-2:]+b[:2]; k=len(a[-2:])
                v+=[lp(s[i:i+3]) for i in range(len(s)-2) if i<k<i+3]
    return (sum(v)/len(v) if v else -99),j
if __name__=='__main__':
    print('sure codes',len(T),'clear letters',len(clear),'corpus',len(corp))
    for p in pages:
        d=dec(pages[p],MAP,T); print(p,len(pages[p]),'groups; holes',pages[p].count('?'),'; sure',sum(x is not None for x in d))
    rnd=random.Random(1804); ks=list(T); vs=list(T.values()); c1=[];c2=[]
    for _ in range(1000):
        rnd.shuffle(vs); t=dict(zip(ks,vs)); c1.append(s1(MAP,t)); c2.append(s2(MAP,t)[0])
    m1=[];m2=[]
    for q in itertools.permutations(MAP.values()):
        m=dict(zip(MAP,q))
        if m==MAP: continue
        m1.append((s1(m,T),q)); a,j=s2(m,T)
        if j>=20: m2.append((a,j,q))
    print('S1',s1(MAP,T),'permuted max',max(c1),'mean',sum(c1)/1000,'marks best',sorted(m1,reverse=True)[:3])
    print('S2',s2(MAP,T),'permuted max',max(c2),'mean',sum(c2)/1000,'marks best',sorted(m2,reverse=True)[:3],len(m2))
