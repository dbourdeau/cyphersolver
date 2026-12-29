"""Character model (no spaces, j=i, v=u, y=i) from period letters. python lm.py corpusdir out.pkl"""
import re,sys,glob,math,pickle,unicodedata,os
from collections import defaultdict
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c)).replace('œ','oe').replace('æ','ae')
    return s.replace('j','i').replace('v','u').replace('y','i')
if __name__=='__main__':
    N=6; C=[defaultdict(int) for _ in range(N+1)]; hold=[]
    for f in sorted(glob.glob(sys.argv[1]+'/*.txt')):
        if 'bong' in f: continue
        t=open(f,encoding='utf8').read(); t=re.sub(r'-\s+','',t)
        t=norm(t)
        # keep lines that look French
        out=[]
        for para in re.split(r'\n\s*\n',t):
            w=re.findall('[a-z]+',para)
            if len(w)<8: continue
            fr=sum(x in('de','la','le','que','et','les','des','qui','du','ne','en','a','il','pour','par','au','est','se') for x in w)/len(w)
            if fr<.2: continue
            out.append(''.join(w))
        x='.'.join(out)
        if 'choa' in f: hold.append(x[400000:420000]); x=x[:400000]+x[420000:]
        print(os.path.basename(f),len(x))
        for n in range(1,N+1):
            c=C[n]
            for i in range(len(x)-n+1): c[x[i:i+n]]+=1
    ctx=[defaultdict(lambda:[0,0]) for _ in range(N)]
    for n in range(1,N+1):
        for g,k in C[n].items():
            z=ctx[n-1][g[:-1]]; z[0]+=k; z[1]+=1
    keep=[{g:k for g,k in C[n].items() if n<5 or k>1} for n in range(N+1)]
    pickle.dump((keep,[dict((k,tuple(v)) for k,v in c.items() if v[0]>1 or i<4) for i,c in enumerate(ctx)],hold),open(sys.argv[2],'wb'))
class LM:
    def __init__(s,p): s.C,s.X,s.hold=pickle.load(open(p,'rb')); s.m={}
    def p(s,h,c):
        k=(h,c)
        if k in s.m: return s.m[k]
        r=1/27
        for n in range(0,6):
            if n>len(h): break
            g=h[len(h)-n:]; z=s.X[n].get(g)
            if not z: break
            r=(s.C[n+1].get(g+c,0)+z[1]*r)/(z[0]+z[1])
        s.m[k]=r=math.log(r); return r
    def add(s,h,t):
        q=0
        for c in t: q+=s.p(h,c); h=(h+c)[-5:]
        return q,h
