"""rank.py BASE SCAN...: keep hits whose decoded words are real words of the human transcriptions and whose raw words are not"""
import sys,collections,math
V=collections.Counter(w for l in open(sys.argv[1],encoding='utf-8') for w in l.split())
def f(ws): return sum(len(w) for w in ws if len(w)>=3 and V[w]>=3)/max(1,sum(len(w) for w in ws))
out=[]
for p in sys.argv[2:]:
    for l in open(p,encoding='utf-8'):
        z,n,m,a,b,pg,ln,t,d=l.rstrip('\n').split('\t'); q=f(d.split())-f(t.split())
        if f(d.split())>=.6 and f(t.split())<.35: out.append((float(z)*q,float(z),m,a,b,pg,ln,t,d))
out.sort(reverse=True)
print(len(out),collections.Counter(o[2] for o in out),file=sys.stderr)
for o in out: print(*o,sep='\t')
