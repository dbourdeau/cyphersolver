"""Test: are the parts of a doubled character (upper, lower) a phrase? Counts how often upper+lower stand side by side in the plain text of the Taiping jing,
against 5,000 shuffles of the lower parts. python fuwen_pairs.py <dir with Kanripo text files> [pair list]"""
import sys,re,os,random,math
sys.stdout.reconfigure(encoding='utf-8')
P=[l for l in open(os.path.join(os.path.dirname(__file__),sys.argv[2] if len(sys.argv)>2 else 'fuwen_pairs.txt'),encoding='utf-8').read().split() if len(l)==2]
t=''
for f in sorted(os.listdir(sys.argv[1])):
    s=open(os.path.join(sys.argv[1],f),encoding='utf-8').read()
    s=re.sub(r'<[^>]*>|^#.*$','',s,flags=re.M); t+=re.sub(r'[^\u3400-\u9fff]','',s)+'|'
v=str.maketrans('爲徃氣恠絶','為往氣怪絕'); t=t.translate(v)
from collections import Counter
bi=Counter(t[i:i+2] for i in range(len(t)-1)); N=len(t)
def score(ps,rev=False): 
    c=[bi[(b+a) if rev else (a+b)] for a,b in ps]; return sum(math.log(1+x) for x in c), sum(x>0 for x in c)
Q=sorted(set(P)); Q=[p for p in Q if p[0]!=p[1]]; print('corpus characters',N,'pairs',len(P),'distinct, unlike halves',len(Q))
for rev in (False,True):
    s=score(Q,rev); R=[]; H=[]
    up=[p[0] for p in Q]; lo=[p[1] for p in Q]
    random.seed(7)
    for _ in range(5000):
        random.shuffle(lo); x=score(list(zip(up,lo)),rev); R.append(x[0]); H.append(x[1])
    print('lower+upper' if rev else 'upper+lower','score %.1f, shuffled mean %.1f, p=%.4f'%(s[0],sum(R)/5000,sum(r>=s[0] for r in R)/5000),'| attested',s[1],'shuffled mean %.1f, p=%.4f'%(sum(H)/5000,sum(h>=s[1] for h in H)/5000))
print('attested lower+upper:',' '.join('%s%d'%(p[1]+p[0],bi[p[1]+p[0]]) for p in sorted(Q,key=lambda p:-bi[p[1]+p[0]]) if bi[p[1]+p[0]]))
print('attested upper+lower:',' '.join('%s%d'%(p,bi[p]) for p in sorted(Q,key=lambda p:-bi[p]) if bi[p]))
