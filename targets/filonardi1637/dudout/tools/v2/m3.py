# Décodeur v2 : 6 nuls retirés ; jetons de 2 chiffres (values) + codes de nomenclateur à 3 chiffres (nomen)
import re,difflib,random
def dd(x): return re.sub(r'(.)\1+',r'\1',x)
def decode3(digits,KEY,skip=-8.0):
    K=KEY['values'];N=KEY.get('nomen',{});W=KEY['logfreq'];U=KEY['unseen'];U3=KEY.get('unseen3',-99.0)
    s=digits.replace('6',''); n=len(s); NEG=-1e18
    best=[NEG]*(n+1); bp=[None]*(n+1); best[0]=0
    for i in range(n):
        if best[i]==NEG: continue
        if best[i]+skip>best[i+1]: best[i+1]=best[i]+skip; bp[i+1]=(i,None)
        if i+2<=n:
            t=s[i:i+2]; sc=W.get(t,U)
            if best[i]+sc>best[i+2]: best[i+2]=best[i]+sc; bp[i+2]=(i,t)
        if i+3<=n and s[i:i+3] in N:
            t=s[i:i+3]; sc=W.get(t,U3)
            if best[i]+sc>best[i+3]: best[i+3]=best[i]+sc; bp[i+3]=(i,t)
    out=[];j=n
    while j>0:
        i,t=bp[j]
        if t:
            if t in N: out.append(N[t][0])
            elif t in K: out.append(K[t][0])
        j=i
    return ''.join(reversed(out))
def decode_segments(segs,KEY,norm):
    """segs: liste ('N',chiffres)/('C',clair) ; le clair du chiffré est réinséré à sa place"""
    return ''.join(decode3(x,KEY) if k=='N' else norm(x) for k,x in segs)
def score(dec,ref):
    dec,ref=dd(dec),dd(ref)
    m=difflib.SequenceMatcher(None,dec,ref,autojunk=False)
    return sum(b.size for b in m.get_matching_blocks())/len(ref)
def witnesses(KEY,n=200,seed=1637):
    """témoins : permutation des valeurs entre tous les jetons (2 chiffres et nomenclateur confondus)"""
    rng=random.Random(seed)
    ks=sorted(KEY['values'])+sorted(KEY.get('nomen',{}))
    vs=[KEY['values'][k] for k in sorted(KEY['values'])]+[KEY['nomen'][k] for k in sorted(KEY.get('nomen',{}))]
    out=[]
    for _ in range(n):
        v=vs[:]; rng.shuffle(v); d=dict(zip(ks,v))
        out.append(dict(KEY,values={k:d[k] for k in KEY['values']},nomen={k:d[k] for k in KEY.get('nomen',{})}))
    return out
