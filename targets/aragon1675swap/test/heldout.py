"""Held-out test. usage: python3 -I heldout.py file   (one manuscript line per line, '#' = note)
Prepared text: <...> (clear by its own look) dropped; [a|b] = a; ? ~ ' ^ . , / : - dropped; [cut] and [blot] break a word; q3 = que; 23 = uos; other groups of
two or more figures, and 1 4 5 6 7 8 9 alone, dropped (they break a word); 2 = i; 3 = os. v = u, j = i. Lines run on; spaces kept only for rule R1."""
import sys,re,gzip,json,math,collections,random
A='abcdefghijklmnopqrstuvwxyz'; C='bcdfglmnprst'; V=set('aeiou')
L={w:n for w,n in json.load(gzip.open('../../../lang/lexicons/es.json.gz','rt',encoding='utf-8')).items() if all(c in A for c in w)}
R=random.Random(2043); ws=list(L); txt=''.join(R.choices(ws,[L[w] for w in ws],k=400000))
tri=collections.Counter(txt[i:i+3] for i in range(len(txt)-2)); bi=collections.Counter(txt[i:i+2] for i in range(len(txt)-2))
lp={a+b+c:math.log((tri[a+b+c]+.1)/(bi[a+b]+2.6)) for a in A for b in A for c in A}
D={w for w,n in L.items() if len(w)>=4 and n>=20}; MAX=max(map(len,D))
def prep(f):
    t=' '.join(l for l in open(f,encoding='utf-8').read().lower().splitlines() if not l.startswith('#'))
    t=re.sub(r'<[^>]*>',' | ',t); t=re.sub(r'\[(cut|blot)[^\]]*\]',' | ',t); t=re.sub(r'\[([^|\]]*)\|[^\]]*\]',r'\1',t); t=re.sub(r'/\s*','',t)
    t=re.sub(r"[?~'^.,:()\-\[\]]",'',t); t=t.replace('q3','que').replace('ß','que'); t=re.sub(r'(?<!\d)23(?!\d)','uos',t); t=re.sub(r'\d{2,}',' | ',t)
    t=t.replace('2','i').replace('3','os'); t=re.sub(r'\d',' | ',t); t=t.replace('ñ','n').replace('v','u').replace('j','i')
    return [re.sub('[^a-z ]','',p).split() for p in t.split('|') if re.sub('[^a-z]','',p)]
def pairings(x):
    if not x: yield {}; return
    for i in range(1,len(x)):
        for r in pairings(x[1:i]+x[i+1:]): yield {x[0]:x[i],x[i]:x[0],**r}
def dec(w,m): return ''.join(m[c] if c in m and i+1<len(w) and w[i+1] in V else c for i,c in enumerate(w))
def run(P,m): return [''.join(dec(w,m) for w in p) for p in P]
def tg(T):
    n=sum(max(len(t)-2,0) for t in T); return sum(lp[t[i:i+3]] for t in T for i in range(len(t)-2))/n
def cov(T):
    c=0
    for t in T:
        b=[0]*(len(t)+1)
        for i in range(1,len(t)+1):
            b[i]=b[i-1]
            for k in range(4,min(MAX,i)+1):
                if t[i-k:i] in D: b[i]=max(b[i],b[i-k]+k)
        c+=b[-1]
    return c/sum(map(len,T))
OUR={}
for a,b in ('tl','rf','mb','dp','cn','sg'): OUR[a]=b; OUR[b]=a
if __name__=='__main__':
    P=prep(sys.argv[1]); ps=list(pairings(C)); o=run(P,OUR); print('letters',sum(map(len,o)))
    for nm,f,qs in (('S1 trigrams',tg,ps),('S2 share of letters in dictionary words of 4+ letters',cov,random.Random(33).sample(ps,2000))):
        s=f(o); v=[f(run(P,m)) for m in qs]; print(nm,'ours %.3f'%s,'rank',1+sum(x>s for x in v),'among',len(v),'best other %.3f'%max(v),'mean %.3f'%(sum(v)/len(v)),'not exchanged %.3f'%f(run(P,{})))
    print(' | '.join(' '.join(dec(w,OUR) for w in p) for p in P))
