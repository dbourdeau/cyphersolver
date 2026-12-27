"""Blind solver used on Vat. gr. 308 pt. 2, f. 361r (sign transcription in V; b, D: readings of doubtful joins).
Needs the MorphGNT text files (*-morphgnt.txt) in the working directory; the OCR folder ../t is optional.
Result 26 Dec 2026: BIBLOS GEORGIO... is the top solution in 3 of 4 seeds, -1.94 a letter; four shuffles gave -2.07 to -2.50."""
import re,sys,glob,unicodedata,math,random,time,collections
from pathlib import Path
from multiprocessing import Pool
def norm(s,ph):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if 'α'<=c<='ω').replace('ς','σ')
    if ph:
        for a,b in(('ου','υ!'),('ει','ι'),('οι','ι'),('αι','ε'),('η','ι'),('ω','ο')): s=s.replace(a,b)
        s=s.replace('υ!','@').replace('υ','ι').replace('@','υ')
    return s
def corpus(ph):
    t=' '.join(l.split()[3] for f in glob.glob('*-morphgnt.txt') for l in open(f,encoding='utf8'))
    t=norm(t,ph)
    c=''.join(' '.join(m) for f in glob.glob('../t/vg*.txt') for m in re.findall(r'(?:[Α-ωἀ-῾]{2,}[ ,.]*){4,}',Path(f).read_text(encoding='utf8')))
    return t*2+norm(c,ph)
def model(ph):
    t=corpus(ph); A=sorted(set(t)); n=len(A); ix={c:i for i,c in enumerate(A)}
    C=[collections.Counter(t[i:i+k] for i in range(len(t)-k+1)) for k in(1,2,3,4)]
    N=len(t); M={}
    def p(g):
        k=len(g)
        if k==1: return (C[0][g]+1)/(N+n)
        den=C[k-2][g[:-1]]; lam=den/(den+6.)
        return lam*(C[k-1][g]/den if den else 0)+(1-lam)*p(g[1:])
    return A,p
def run(a):
    seq,ph,seed,secs=a; A,p=model(ph); random.seed(seed); memo={}
    def sc(t):
        s=0
        for i in range(len(t)):
            g=t[max(0,i-3):i+1]
            v=memo.get(g)
            if v is None: v=memo[g]=math.log(p(g))
            s+=v
        return s
    S=sorted(set(seq)); best=[]; t0=time.time()
    while time.time()-t0<secs:
        L=A[:]; random.shuffle(L); L+=[]; f=lambda: ''.join(L[S.index(c)] for c in seq); idx=[S.index(c) for c in seq]
        g=lambda: ''.join(L[i] for i in idx)
        cur=sc(g()); T=3.
        while T>.12:
            for _ in range(60):
                i=random.randrange(len(S)); j=random.randrange(len(L))
                if i==j: continue
                L[i],L[j]=L[j],L[i]; n=sc(g())
                if n>=cur or random.random()<math.exp((n-cur)/T): cur=n
                else: L[i],L[j]=L[j],L[i]
            T*=.93
        best.append((cur/len(seq),g()))
    return sorted(set(best),reverse=True)[:6]
V={'A':'abacdefgdhfbDsmghpDhbDpcgbfsmDpDnscb','B':'abacdefgdhfbdrsmghpdrhbdrpcgbfsmdrpdrnscb','C':'abacdefgdhfbDsqghpDhbDpcgbksmDpDnscb','D':'abacdefgdhfbdrsqghpdrhbdrpcgbksmdrpdrnscb'}
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    J=[(V[v],ph,s,45) for v in V for ph in(0,1) for s in(1,)]
    with Pool(4) as P:
        for j,r in zip(J,P.imap(run,J)): print([k for k in V if V[k]==j[0]],'phon' if j[1] else 'orth',*['\n   %.2f %s'%x for x in r],flush=True)
