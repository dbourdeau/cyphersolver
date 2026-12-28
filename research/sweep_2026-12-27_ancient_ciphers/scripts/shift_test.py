"""Simple systems on Tab. Sulis 14 and Brit. 53.35: 23 shifts x (plain, atbash) x (forward, reversed), 23-letter Latin
alphabet, letter 4-grams. Control: Latin of the same length and the same gaps put through a random one of the 92 systems.
usage: python -X utf8 -I shift_test.py corpus.txt [corpus.txt ...]"""
import sys,re,math,random
from collections import Counter
A='abcdefghiklmnopqrstuxyz'; N=len(A)
def norm(t): return re.sub('[^a-z]','',t.lower().replace('j','i').replace('v','u').replace('w','uu'))
raw=''.join(norm(open(f,encoding='utf8',errors='replace').read()) for f in sys.argv[1:])
cut=int(len(raw)*.8); tr,te=raw[:cut],raw[cut:]
C=[Counter(tr[i:i+k] for i in range(len(tr)-k+1)) for k in range(1,5)]
def lp(g):
    p=1/N
    for k in range(1,len(g)+1):
        s=g[-k:]; ctx=C[k-2][s[:-1]] if k>1 else len(tr)
        p=(C[k-1][s]+5*p)/(ctx+5)
    return math.log(p)
memo={}
def score(segs):
    t=n=0
    for s in segs:
        for i in range(len(s)):
            g=s[max(0,i-3):i+1]
            if g not in memo: memo[g]=lp(g)
            t+=memo[g];n+=1
    return t/n
def ap(segs,sh,at,rv):
    f=lambda c:A[((N-1-A.index(c)) if at else A.index(c))+sh-N if ((N-1-A.index(c)) if at else A.index(c))+sh>=N else ((N-1-A.index(c)) if at else A.index(c))+sh]
    return [''.join(map(f,(s[::-1] if rv else s))) for s in segs]
SYS=[(s,a,r) for s in range(N) for a in(0,1) for r in(0,1)]
def best(segs): return sorted(((score(ap(segs,*k)),k) for k in SYS),reverse=True)
T={'Tab. Sulis 14':'luciumio cittimediu uibec traceos estaidimaui tittlemmacatacimluci lendiierandant miotouesulara irando mnottanou eleubarrau staginemse luio'.split(),
   'Brit. 53.35':'detodesuoue luaterose uiresibeno sibre'.split()}
random.seed(1)
for name,segs in T.items():
    b=best(segs); L=sum(map(len,segs)); print(name,L,'letters'); 
    for sc,k in b[:3]: print('  %.3f'%sc,k,' '.join(ap(segs,*k)))
    lat=[];hit=0;shf=[]
    for _ in range(200):
        ss=[(lambda i,l:te[i:i+l])(random.randrange(len(te)-40),len(s)) for s in segs]
        k=random.choice(SYS); bb=best(ap(ss,*k)); lat.append(bb[0][0]); hit+=(ap(ap(ss,*k),*bb[0][1])==ss)
        x=list(''.join(segs));random.shuffle(x);y=[];p=0
        for s in segs:y.append(''.join(x[p:p+len(s)]));p+=len(s)
        shf.append(best(y)[0][0])
    lat.sort();shf.sort()
    print('  control: enciphered Latin recovered %d/200, best score 5%%/50%% %.3f/%.3f; shuffled letters 50%%/95%% %.3f/%.3f'%(hit,lat[10],lat[100],shf[100],shf[190]))
