import re,sys,random,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from apprendre import norm
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K={}
for l in list(open(O+'/cle.tsv'))[1:]:
    p=l.rstrip('\n').split('\t');K[p[0]]=(p[1],p[2])
A={g:v for g,(q,v) in K.items() if q=='A' and v!='(nul)'}
G=[l.split() for l in open(O+'/tenue_162_chiffres.txt') if l[0]!='@']
T=[re.sub('[^a-z0-9]','',norm(l)) for l in open(O+'/tenue_162_clair.txt') if l.strip()]
while len(T)<len(G):T.append('')
off=[0]
for t in T:off.append(off[-1]+len(t))
X=''.join(T)
def score(key,ml=1,det=False):
    ptr=0;ok=n=0;D=[]
    for i,r in enumerate(G):
        lo=off[max(0,i-1)];hi=off[min(len(T),i+2)]
        for g in r:
            if g not in key or len(key[g])<ml:continue
            n+=1;j=X.find(key[g],max(ptr,lo),hi)
            if j>=0:ok+=1;ptr=j+len(key[g]);D.append((g,key[g],1))
            else:D.append((g,key[g],0))
    return (ok/n if n else 0,ok,n,D)
for ml in(1,3):
    s=score(A,ml);R=random.Random(1799);gs=[g for g in A];v=[A[g] for g in gs];P=[]
    for _ in range(200):
        R.shuffle(v);P.append(score(dict(zip(gs,v)),ml)[0])
    print('longueur mini',ml,'score %.3f (%d/%d)'%s[:3],'temoins max %.3f moyenne %.3f'%(max(P),sum(P)/200))
    print(' echecs',[d[:2] for d in s[3] if not d[2]])
al=sum(map(len,G));print('groupes',al,'A',sum(g in A for r in G for g in r),'dans la cle',sum(g in K for r in G for g in r))
