"""Word model of period French (j=i, v=u, y=i). python wlm.py corpusdir out.pkl"""
import re,sys,glob,math,pickle,os,collections
from lm import norm
FR=set('de la le que et les des qui du ne en a il pour par au est se'.split())
def words(f):
    t=re.sub(r'(\w)[-¬]\s*\n\s*(\w)',r'\1\2',open(f,encoding='utf8').read()); o=[]
    for para in re.split(r'\n\s*\n',norm(t)):
        w=re.findall('[a-z]+',para)
        if len(w)>=8 and sum(x in FR for x in w)/len(w)>=.2: o+=w+['.']
    return o
if __name__=='__main__':
    U=collections.Counter();B=collections.Counter();dedup=set()
    for f in sorted(glob.glob(sys.argv[1]+'/*.txt')):
        b=os.path.basename(f)
        if os.path.getsize(f)<200000 or 'bong' in b: continue
        w=words(f); k=6 if 'valcke' in b else 2 if 'choa' in b else 1      # his own letters count more
        print(b,len(w)); 
        for a,c in zip(['.']+w,w): B[a,c]+=k; U[c]+=k
    U={w:c for w,c in U.items() if c>=(3 if len(w)>2 else 60)}
    pickle.dump((U,{k:c for k,c in B.items() if k[0] in U and k[1] in U and c>1}),open(sys.argv[2],'wb')); print(len(U),'words')
class W:
    def __init__(s,p):
        s.U,B=pickle.load(open(p,'rb')); s.N=sum(s.U.values()); s.B=collections.defaultdict(dict)
        for (a,b),c in B.items(): s.B[a][b]=c
        s.S={a:(sum(d.values()),len(d)) for a,d in s.B.items()}
        s.V=collections.defaultdict(list)                       # written form -> [(word,cost)]
        for w,c in s.U.items():
            if len(w)==1 and w not in 'aomnldstcq': continue
            f={w:0.}
            x=re.sub(r'([a-z])\1',r'\1',w)
            if x!=w: f.setdefault(x,1.)
            if len(w)>4 and w[-1] in 'tsdxz': f.setdefault(w[:-1],2.5)
            for y,k in f.items(): s.V[y].append((w,k))
        s.pre={}
        for y,l in s.V.items():
            b=max(math.log(s.U[w]/s.N)-k for w,k in l)
            for i in range(1,len(y)+1):
                p=y[:i]
                if s.pre.get(p,-99)<b: s.pre[p]=b
        s.m={}
    def p(s,a,w):
        u=s.U[w]/s.N; S=s.S.get(a)
        if not S: return math.log(u)
        n,t=S; return math.log((s.B[a].get(w,0)+t*1.0*u)/(n+t*1.0))
    def close(s,a,y):
        k=(a,y)
        if k not in s.m: s.m[k]=sorted(((s.p(a,w)-c,w) for w,c in s.V.get(y,())),reverse=True)[:2]
        return s.m[k]
