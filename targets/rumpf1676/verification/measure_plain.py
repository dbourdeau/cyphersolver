import re,random,math,glob,collections
from decode import key
from settle import toks
def norm(s):
    s=s.lower().replace('ij','y').replace('j','i').replace('v','u'); return re.sub('[^a-z]','',s)
C=collections.Counter();T=collections.Counter()
for p in sorted(glob.glob('../../../OUTIL-NL-2312/dl/*/text.txt')):
    t=norm(open(p,encoding='utf-8',errors='ignore').read())
    for i in range(len(t)-3): C[t[i:i+4]]+=1;T[t[i:i+3]]+=1
M={}
def lp(g):
    if g not in M: M[g]=math.log((C[g]+.05)/(T[g[:3]]+1.3))
    return M[g]
def score(tk,k):
    s=n=0;run=''
    for c in tk+['X']:
        v=k.get(c)
        if v is not None and len(v)<2: run+=v
        else:
            for i in range(len(run)-3): s+=lp(run[i:i+4]);n+=1
            run=''
    return s/max(n,1),n
k=key('key_K2.tsv');one=[c for c in k if len(k[c])==1]
random.seed(10131717)
S=[{**k,**dict(zip(one,random.sample([k[x] for x in one],len(one))))} for _ in range(2000)]
for v in ('v10','v13','v17'):
    tk=[c if a else 'X' for _,a,c in toks(v)]
    s,n=score(tk,k);r=[score(tk,q)[0] for q in S]
    print(v,'groups',sum(c!='X' for c in tk),'without value',sorted({c for c in tk if c!='X' and c not in k},key=int),'4-grams',n,'K2 %.3f'%s,'shuffled mean %.3f best %.3f'%(sum(r)/2000,max(r)),'as good: %d/2000'%sum(x>=s for x in r))
