import json,re,difflib,random
def dd(x): return re.sub(r'(.)\1+',r'\1',x)
def decode2(digits,KEY,skip=-8):
    K=KEY['values'];W=KEY['logfreq'];U=KEY['unseen']
    s=digits.replace('6',''); n=len(s); NEG=-1e18
    best=[NEG]*(n+1); bp=[None]*(n+1); best[0]=0
    for i in range(n):
        if best[i]==NEG: continue
        if best[i]+skip>best[i+1]: best[i+1]=best[i]+skip; bp[i+1]=(i,None)
        if i+2<=n:
            t=s[i:i+2]; sc=W.get(t,U)
            if best[i]+sc>best[i+2]: best[i+2]=best[i]+sc; bp[i+2]=(i,t)
    out=[];j=n
    while j>0:
        i,t=bp[j]
        if t and t in K: out.append(K[t][0])
        j=i
    return ''.join(reversed(out))
def score(dec,ref):
    dec,ref=dd(dec),dd(ref)
    m=difflib.SequenceMatcher(None,dec,ref,autojunk=False)
    return sum(b.size for b in m.get_matching_blocks())/len(ref)
def witnesses(KEY,n=200,seed=1637):
    rng=random.Random(seed); ks=sorted(KEY['values']); vs=[KEY['values'][k] for k in ks]; out=[]
    for _ in range(n):
        v=vs[:]; rng.shuffle(v); out.append(dict(KEY,values=dict(zip(ks,v))))
    return out
