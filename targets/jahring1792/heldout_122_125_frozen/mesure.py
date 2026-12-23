import sys,re,random,math
from collections import Counter
A='abcdefghijklmnopqrstuvwxyz'; KEY='constantinopolitanus'
def load(p): return dict(l.rstrip('\n').split('\t') for l in open(p,encoding='utf8') if l.strip())
def toks(s):
    s=re.sub(r'\[[^\]]*\]','',s); return re.findall(r'\([^)]*\)|.',s)
RUNS=[('123.1',['123-01']),('123.2',['123-02','123-03']),('123.3',['123-04']),('124.1',['124-01']),('124.2',['124-02','124-03']),
('124.3',['124-04:0:8']),('124.4',['124-04:8:15']),('124.5',['124-05','124-06']),('124.6',['124-07','124-08']),('124.7',['124-09','124-10']),
('124.8',['124-11','124-12']),('124.9',['124-13','124-14']),('124.10',['124-15']),('124.11',['124-16','125-01']),('125.1',['125-02']),
('125.2',['125-03:0:7']),('125.3',['125-04','125-05']),('125.4',['125-06']),('125.5',['125-07']),('125.6',['125-08']),('125.7',['125-09','125-10']),
('125.8',['125-11']),('125.9',['125-12','125-13']),('125.10',['125-14']),('125.11',['125-15']),('125.12',['125-16'])]
def norm(t): return {'D':'f','S':'s'}.get(t,t)
def consensus(a,b):
    out=[]
    for r,parts in RUNS:
        s=''
        for p in parts:
            n,*z=p.split(':'); x,y=toks(a[n]),toks(b[n]); assert len(x)==len(y),(n,len(x),len(y))
            if z: x,y=x[int(z[0]):int(z[1])],y[int(z[0]):int(z[1])]
            s+=''.join(norm(i) if i==j and norm(i) in A else '?' for i,j in zip(x,y))
        out.append((r,s))
    return out
def porta(c,k):
    k=A.index(k)//2;c=A.index(c); return A[13+(c+k)%13] if c<13 else A[(c-13-k)%13]
def vig(c,k): return A[(A.index(c)-A.index(k))%26]
def bea(c,k): return A[(A.index(k)-A.index(c))%26]
def dec(s,f,key): return ''.join('?' if c=='?' else f(c,key[i%len(key)]) for i,c in enumerate(s))
def model(p):
    t=open(p,encoding='utf8').read(); t=re.sub(r'===.*?===|<[^>]*>|\{\{[^{}]*\}\}|\[\[[^\]]*\]\]',' ',t).lower()
    for x,y in (('ä','a'),('ö','o'),('ü','u'),('ß','ss')): t=t.replace(x,y)
    t=re.sub('[^a-z]','',t); b=Counter(zip(t,t[1:])); u=Counter(t[:-1])
    return {(x,y):math.log((b[x,y]+1)/(u[x]+26)) for x in A for y in A},len(t)
if __name__=='__main__':
    R=consensus(load(sys.argv[1]),load(sys.argv[2])); M,n=model(sys.argv[3])
    def score(f,key):
        v=[M[x,y] for _,s in R for d in [dec(s,f,key)] for x,y in zip(d,d[1:]) if '?' not in (x,y)]; return sum(v)/len(v),len(v)
    print('corpus',n,'lettres ; chiffre',sum(len(s) for _,s in R),'signes, notés',sum(c!='?' for _,s in R for c in s))
    s0,nb=score(porta,KEY); rnd=random.Random(1792); c=[]
    while len(c)<200:
        k=list(KEY); rnd.shuffle(k); c.append(score(porta,''.join(k))[0])
    print(f'Porta vraie cle {s0:.4f} sur {nb} bigrammes'); m=sum(c)/200; sd=(sum((x-m)**2 for x in c)/200)**.5
    print(f'200 temoins : moyenne {m:.4f} ecart-type {sd:.4f} max {max(c):.4f} ; temoins >= vraie cle : {sum(x>=s0 for x in c)}')
    print(f'Vigenere {score(vig,KEY)[0]:.4f} Beaufort {score(bea,KEY)[0]:.4f}')
    print('REUSSI' if s0>max(c) else 'ECHEC')
    for r,s in R: print(r,s,dec(s,porta,KEY),sep='\t')
