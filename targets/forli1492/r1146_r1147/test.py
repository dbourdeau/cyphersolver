"""The 1492 key, unchanged, on R1146 and R1147; then a diagnostic with nine added values. Run from this folder."""
import random,re
rd=lambda f:{p[0]:p[2] for p in (l.split('\t') for l in open(f).read().splitlines()[1:]) if len(p)>2}
K=rd('../key.tsv'); norm=lambda s:re.sub('[^a-z?]','',s.lower().replace('j','i').replace('v','u'))
def runs(f):
    o=[]
    for l in open(f):
        for r in ' '.join(l.split()[1:]).split('|'):
            r=[t for t in r.split() if t!='~' and t[0]!='{']
            if r: o.append(r)
    return o
def sg(a,b):                      # best passage of b
    p=[0]*(len(b)+1)
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[-1]+1,p[j-1]+(x!=y)))
        p=c
    return min(p)
def score(R,k,C):
    d=[norm(''.join(k.get(t,'?') for t in r)) for r in R]; n=sum(map(len,d)); return 1-sum(sg(x,C) for x in d)/n
def go(name,R,C,k=K,verdict=True):
    L=[x for x in k if x[0] not in '{~']; r=random.Random(20261223); w=[]
    for _ in range(200):
        v=[k[x] for x in L]; r.shuffle(v); w.append(score(R,dict(zip(L,v)),C))
    T=[t for x in R for t in x]; s=score(R,k,C); m=max(w)
    print(f'{name}: signs {len(T)}, not in key {sum(t not in k for t in T)}, agreement {s:.4f}, best control {m:.4f}, {("PASS" if s>=.85 and s>=m+.3 else "FAIL") if verdict else "no verdict"}')
if __name__=='__main__':
    C46=norm(open('clear_v591_opening.txt').read()); C47=norm(open('clear_labancz45_portion.txt').read())
    R46=[sum(runs('trans_r1146_p1_l1-10.txt'),[])]; R47=runs('trans_r1147_p1_l1-16_runs.txt')
    go('R1146',R46,C46); go('R1147',R47,C47)
    for f,R in (('R1146',R46),('R1147',R47)): print(f,' | '.join(''.join(K.get(t,'?') for t in r) for r in R)[:400])
    # diagnostic only: the nine values below were fitted on these same lines
    K2={**K,**{p[0]:p[2] for p in (l.split('\t') for l in open('signs_1491.tsv').read().splitlines()[1:]) if len(p)>2}}
    print('Diagnostic, not a test:'); go('R1146 with 9 added signs',R46,C46,K2,False); go('R1147 with 9 added signs',R47,C47,K2,False)
