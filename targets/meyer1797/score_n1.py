"""N° 1 of 1796 read by script alone, with two tables that had not seen it, and set against the clear copy of the time
(contemporary.txt, heading and signature left out). Nothing is chosen by hand: no cut, no spelling, no value.
  python3 score_n1.py   (about three minutes of computing, split over the processor's cores; needs numpy)   writes frozen/N1_1796_scores.txt
A word of the clear copy is
  right  = every letter of it is matched in place by table letters, and no foreign letter stands inside it
  wrong  = its place is covered by values, but they do not give the word, or a wrong value overlaps it
  open   = a sign without a value stands at the place of the word
Alignment: letter by letter (match +2, mismatch -2, gap -1; a sign without a value may cover 0 to 22 letters).
In the output: word = right, [word] = open, <word> = wrong. Control: each table with its values shuffled, 20 times.
The third part scores in the same way the reading written down at 04:08 on 2 January 2027, before the clear copy was opened."""
import os, random, re, unicodedata
def K(f): return {r[0]:('' if r[1][0]=='(' else r[1]) for r in (l.rstrip('\n').split('\t') for l in open(f)) if r[0]!='sign'}
b=lambda t:re.sub(r'[_.:;]+$','',t) if not t.endswith('-_') else t[:-1]
n=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFD',s).lower().replace('ij','y').replace('ii','y'))
def score(T,G,W):
    import numpy as np
    p=[]                                   # stream: letters, or '?' for an open sign
    for g in G: p+= ['?'] if g not in T else list(n(T[g]))
    s=''.join(W); N,M=len(p),len(s); D=np.full((N+1,M+1),-1e9); B=np.zeros((N+1,M+1),int); D[0]=-np.arange(M+1); B[0]=-1
    for i in range(1,N+1):
        D[i,0]=D[i-1,0]-1; B[i,0]=-2
        for j in range(1,M+1):
            if p[i-1]=='?':
                best=D[i-1,j]-1; w=0
                for k in range(1,min(22,j)+1):
                    v=D[i-1,j-k]-1+.001*0-.02*k
                    if v>best: best=v; w=k
                D[i,j]=best; B[i,j]=1000+w
                if D[i,j-1]-1>D[i,j]: D[i,j]=D[i,j-1]-1; B[i,j]=-1
            else:
                o=[(D[i-1,j-1]+(2 if p[i-1]==s[j-1] else -2),0),(D[i,j-1]-1,-1),(D[i-1,j]-1,-2)]; D[i,j],B[i,j]=max(o)
    st=['-']*M; ins=set(); i,j=N,M
    while i or j:
        x=B[i,j]
        if x>=1000:
            for k in range(j-(x-1000),j): st[k]='?'
            j-=x-1000; i-=1
        elif x==0: i-=1; j-=1; st[j]='=' if p[i]==s[j] else 'x'
        elif x==-1: j-=1
        else: i-=1; ins.add(j)
    c=dict(right=0,wrong=0,open=0); out=[]; k=0
    for w in W:
        r=st[k:k+len(w)]; bad=any(q in ins for q in range(k+1,k+len(w)))
        z='right' if set(r)=={'='} and not bad else 'open' if '?' in r else 'wrong'
        c[z]+=1; out.append(w if z=='right' else f'[{w}]' if z=='open' else f'<{w}>'); k+=len(w)
    return c,' '.join(out)

def job(a): return score(*a)

if __name__=='__main__':
    H=os.path.dirname(os.path.abspath(__file__))+'/'
    part=lambda f:re.split(r'^# ',open(H+f,encoding='utf-8').read(),flags=re.M)
    G=[b(t) for x in part('transcription.txt') if x.startswith('96N1\n') for t in x.split('\n',1)[1].split()]
    t=next(x for x in part('contemporary.txt') if x.startswith('96N1:')).split('\n',1)[1].strip()
    t=re.sub(r'=\s*\n','',t).replace('\n',' ')
    for x,y in (('aange moedigd','aangemoedigd'),('trou pes','troupes'),('Vij anden','Vijanden')): assert x in t; t=t.replace(x,y)
    t=t.replace('28e','agt en twintigste').replace('31e','een en dertigste')      # figures in the clear copy, words in the cipher
    W=[w for w in (n(x) for x in t.split()) if w]
    from multiprocessing import Pool
    random.seed(1); jobs=[]; names=[]; out=[f'# {len(G)} signs, {len(W)} words in the clear copy']
    for name,f in (('table of the other 22 letters (key_22.tsv)','key_22.tsv'),('table of N° 2 to 12 of 1797 (key_twelve.tsv)','key_twelve.tsv')):
        T=K(H+'frozen/'+f); names.append((name,sum(g in T for g in G))); jobs.append((T,G,W))
        for _ in range(20): v=list(T.values()); random.shuffle(v); jobs.append((dict(zip(T,v)),G,W))
    r=open(H+'frozen/N1_1796_reading.txt',encoding='utf-8').read().split('\n',1)[1].replace('(empty signs)',' ')
    g=[x if n(x) else '?' for x in re.sub(r'\[\.\.\.\]|\[\?\]',' ? ',re.sub(r'-\s*','',r)).split() if n(x) or '?' in x]
    jobs.append(({x:x for x in g if x!='?'},g,W))
    with Pool() as P: R=P.map(job,jobs,chunksize=1)
    for q,(name,h) in enumerate(names):
        c,o=R[21*q]; z=[x[0]['right'] for x in R[21*q+1:21*q+21]]
        out.append(f"# {name}: {h} signs with a value; words right {c['right']}, wrong {c['wrong']}, open {c['open']}; shuffled tables: right at most {max(z)}\n{o}"); print(out[-1].split('\n')[0])
    c,o=R[-1]
    out.append(f"# the reading of 04:08, with its guesses: words right {c['right']}, wrong {c['wrong']}, open {c['open']}\n{o}"); print(out[-1].split('\n')[0])
    open(H+'frozen/N1_1796_scores.txt','w',encoding='utf-8').write('\n\n'.join(out)+'\n')
