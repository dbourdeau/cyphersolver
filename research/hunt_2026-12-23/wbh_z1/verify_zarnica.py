import sys,re,difflib,random
sys.path.insert(0,'research/hunt_2026-12-23/wbh_z1'); sys.stdout.reconfigure(encoding='utf8')
from zarnica import C,K,P
from collections import Counter
def pairs():
    out=[]
    for seg in C.split('/'):
        d=re.sub(r'\s','',seg)
        out.append([d[i:i+2] for i in range(0,len(d)-1,2)])
    return out
def words(K):
    dec='';src=[]
    for seg in pairs():
        for p in seg+['85']:
            v=K.get(p,'·')
            v='' if v=='|' else v
            dec+=v.replace('й','и')
    P2=P.replace('й','и'); W=P2.split(); T=''.join(W)
    m=[0]*len(T)
    for a,b,n in difflib.SequenceMatcher(None,T,dec,autojunk=False).get_matching_blocks():
        if n>=2:
            for i in range(a,a+n): m[i]=1
    i=0;ok=0;bad=[]
    for w in W:
        if all(m[i:i+len(w)]): ok+=1
        else: bad.append(w)
        i+=len(w)
    return ok,len(W),sum(m),len(T),bad
if __name__=='__main__':
    u=Counter(p for s in pairs() for p in s if p not in K); print('pairs',sum(map(len,pairs())),'no value',u)
    for s in pairs(): print(' '.join(p+K.get(p,'·') for p in s))
    print(words(K))
    random.seed(3);r=[]
    for _ in range(300):
        v=list(K.values());random.shuffle(v);r.append(words(dict(zip(K,v)))[0])
    print('shuffled tables: words max',max(r))
