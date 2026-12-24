"""measure2.py CLE TOKENS CLAIR [N] : groupes de la piece soeur contre son clair, regle fold.py. Une seule fois."""
import sys,os,re,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fold import words,fold
def gclass(g):
    if re.fullmatch(r'\d+',g): n=int(g); return 'S' if n<100 else 'B' if n<=235 else 'W'
    return 'S' if re.fullmatch(r'[a-z]',g) else 'W'
MAXL={'S':2,'B':10,'W':32}
def load(p): return {a[0]:a[1] for a in (l.split('\t') for l in open(p,encoding='utf8').read().split('\n')[1:] if l.strip())}
def score(tk,F,m,key):
    cur=[0]+[-10**9]*m
    for g in tk:
        L=MAXL[gclass(g)]; v=key.get(g); v=fold(v) if v else None; nx=[-10**9]*(m+1)
        for j,b in enumerate(cur):
            if b<0: continue
            for l in range(0,min(L,m-j)+1):
                s=b+(1 if v and F(j,l)==v else 0)
                if s>nx[j+l]: nx[j+l]=s
        cur=nx
    return cur[m],sum(1 for g in tk if g in key)
if __name__=='__main__':
    key=load(sys.argv[1]); tk=open(sys.argv[2]).read().split(); ch=''.join(words(open(sys.argv[3],encoding='utf8').read())); N=int(sys.argv[4]) if len(sys.argv)>4 else 1000
    c={}
    def F(j,l):
        s=ch[j:j+l]
        if s not in c: c[s]=fold(s)
        return c[s]
    s,k=score(tk,F,len(ch),key); acc=s/k; rng=random.Random(1689); ct=[]
    for _ in range(N):
        sh={}
        for cl in 'SBW':
            gs=[g for g in key if gclass(g)==cl]; vs=[key[g] for g in gs]; rng.shuffle(vs); sh.update(zip(gs,vs))
        a,b=score(tk,F,len(ch),sh); ct.append(a/b)
    ct.sort()
    print(f'groupes {len(tk)}, avec valeur {k} ({k/len(tk):.3f}), egaux {s}, accord {acc:.3f}; temoins {N}: mediane {ct[N//2]:.3f}, meilleur {ct[-1]:.3f}')
    print('REUSSI' if acc>=0.85 and acc>=ct[-1]+0.30 else 'ECHOUE')
