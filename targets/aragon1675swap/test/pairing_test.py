import gzip,json,math,collections
L=json.load(gzip.open('../../../lang/lexicons/es.json.gz','rt',encoding='utf-8'))
A='abcdefghijklmnopqrstuvwxyz'; C='bcdfglmnprst'; V=set('aeiou')
tri=collections.Counter(); bi=collections.Counter()
for w,n in L.items():
    if not all(c in A for c in w): continue
    s='^^'+w+'$'
    for i in range(2,len(s)): tri[s[i-2:i+1]]+=n; bi[s[i-2:i]]+=n
lp=lambda a,c: math.log((tri[a+c]+.1)/(bi[a]+.1*27))
W=open('test_text.txt').read().split(); N=sum(map(len,W))+len(W)
def pairings(x):
    if not x: yield {}; return
    a=x[0]
    for i in range(1,len(x)):
        for r in pairings(x[1:i]+x[i+1:]): yield {a:x[i],x[i]:a,**r}
def dec(w,m,r1): return ''.join(m[c] if c in m and (not r1 or (i+1<len(w) and w[i+1] in V)) else c for i,c in enumerate(w))
def score(m,r1):
    t=0
    for w in W:
        s='^^'+dec(w,m,r1)+'$'
        for i in range(2,len(s)): t+=lp(s[i-2:i],s[i])
    return t/N
ours={}
for a,b in ('tl','rf','mb','dp','cn','sg'): ours[a]=b; ours[b]=a
P=list(pairings(C)); print(len(P),'pairings;',len(W),'words,',sum(map(len,W)),'letters')
name=lambda m:' '.join(sorted({''.join(sorted((a,b))) for a,b in m.items()}))
for r1 in (True,False):
    S=sorted(((score(m,r1),name(m)) for m in P),reverse=True); o=score(ours,r1)
    v=[s for s,_ in S]; mu=sum(v)/len(v); sd=(sum((x-mu)**2 for x in v)/len(v))**.5
    print('R1' if r1 else 'R0','ours %.4f rank %d of %d; mean %.4f sd %.4f; not exchanged at all %.4f'%(o,1+sum(x>o for x in v),len(v),mu,sd,score({},r1)))
    for s,n in S[:5]: print('   %.4f %s'%(s,n))
print(' '.join(dec(w,ours,True) for w in W))
