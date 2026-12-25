import sys,os,math,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from runs import runs
D=[]
for f in('copies/k1.txt','copies/k2.txt'): 
    for r in runs(f,('006R',)):
        n=[x.rstrip('~') for x in r['n']]
        t=r['g'].replace(' * ','*').replace('* ','*').replace(' *','*')
        if t: D.append((f[7:9]+' '+r['id'],n,t))
# text with spaces; a value is a substring w/o crossing constraints; boundary bonus
P={}
def score(g,s,l,rr,T):
    if s=='': return -7.0
    if '*' in s: return -3.0 if s=='*' else -9.0
    w=s.replace(' ','')
    base=-0.75*len(w)-(1.5 if ' ' in s else 0)-1.0*(not l)-1.0*(not rr)-abs(len(w)-4)*0.25
    c=P.get(g)
    if c:
        tot=sum(c.values()); q=c.get(w,0)/(tot+2.0)
        if q>0: return max(base,math.log(q)-0.2*(not l)-0.2*(not rr))
        return base-0.6*min(tot,4)
    return base
def vit(n,t):
    N,L=len(n),len(t); 
    best=[[-1e9]*(L+1) for _ in range(N+1)]; bk=[[None]*(L+1) for _ in range(N+1)]; best[0][0]=0
    for i in range(N):
        for a in range(L+1):
            v=best[i][a]
            if v<-1e8: continue
            for b in range(a,min(L,a+15)+1):
                s=t[a:b].strip(); l=a==0 or t[a-1] in' *' or t[a:a+1]in' *'; rr=b==L or t[b] in' *' or t[b-1:b]in' *'
                sc=v+score(n[i],s,l,rr,None)
                if sc>best[i+1][b]: best[i+1][b]=sc; bk[i+1][b]=a
            # '*' may be shared by several groups
            if a<L and t[a]=='*' :
                sc=v-3.0
                if sc>best[i+1][a]: best[i+1][a]=sc; bk[i+1][a]=a
    out=[];b=L
    if best[N][L]<-1e8:
        return None
    for i in range(N,0,-1):
        a=bk[i][b]; out.append((n[i-1],t[a:b].strip())); b=a
    return out[::-1]
for it in range(12):
    C=collections.defaultdict(collections.Counter); al=[]
    for id_,n,t in D:
        r=vit(n,t)
        if not r: continue
        al.append((id_,r))
        for g,s in r:
            if '?' not in g and s and '*' not in s: C[g][s.replace(' ','')]+=1
    P=C
mode=sys.argv[1]
if mode=='al':
    for id_,r in al: print(id_,' '.join('%s=%s'%(g,s.replace(' ','_') or '-') for g,s in r))
else:
    for g in sorted(C,key=lambda g:int(g)):
        if sum(C[g].values())>1: print(g,dict(C[g].most_common(5)))
