# Pre-registered metric J (CONTROL_PREREG.md v1.0)
import sys,random,unicodedata,re
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import dec3 as dec
TR=str.maketrans('ąćęłńóśźżjyv','acelnoszziiw')
def norm(s):
    s=s.lower().translate(TR)
    return re.sub('[^a-z]','',s)
body=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','corpus','przestrogi.txt'),encoding='utf-8').read().split('\n-----')[0]
LEX=set(w for w in (norm(x) for x in re.findall(r"\w+",body)) if len(w)>=4)
MAXL=max(map(len,LEX))
def J(groups,K):
    parts=[]
    for g in groups:
        try: c=float(g)
        except: continue
        if c in K:
            p=norm(K[c][0])
            if p: parts.append(p)
    s=''.join(parts); n=len(s)
    if n==0: return 0.0
    bset=set(); pos=0
    for p in parts[:-1]: pos+=len(p); bset.add(pos)
    best=[0]*(n+1)
    for j in range(1,n+1):
        b=best[j-1]
        for L in range(4,min(MAXL,j)+1):
            i=j-L
            if s[i:j] in LEX and any(i<k<j for k in bset):
                if best[i]+L>b: b=best[i]+L
        best[j]=b
    return best[n]/n
def run(txfile,ngroups=120):
    gs=[]
    for l in open(txfile):
        if l.startswith('s'):
            gs+= [g.replace('^','').replace('?','') for g in l.split()[1:]]
    gs=gs[:ngroups]; K=dict(dec.K)
    real=J(gs,K); print('lexicon types',len(LEX),'real J %.4f'%real)
    codes=list(K); vals=[K[c] for c in codes]
    for seed in (20261112,7):
        R=random.Random(seed); ks=[]; cs=[]
        for _ in range(5000):
            v=vals[:]; R.shuffle(v); ks.append(J(gs,dict(zip(codes,v))))
        for _ in range(5000):
            g=gs[:]; R.shuffle(g); cs.append(J(g,K))
        print(f'seed {seed}: key-shuffle rank {1+sum(x>=real for x in ks)}/5001 (max {max(ks):.4f}); ct-shuffle rank {1+sum(x>=real for x in cs)}/5001 (max {max(cs):.4f})')
if __name__=='__main__': run(sys.argv[1])
