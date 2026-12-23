# usage: measure.py key.tsv held.txt ; held lines: ref|codes|gloss
import sys,re,random
K={}
for l in list(open(sys.argv[1]))[1:]:
    a=l.split('\t');K[a[0]]=a[1]
R=[l.strip().split('|') for l in open(sys.argv[2]) if l[0]!='#']
def norm(s):
    s=re.sub('[^a-z?]','',s.lower()).replace('j','i').replace('y','i').replace('v','u')
    return re.sub(r'([a-z])\1+',r'\1',s)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def score(K):
    e=n=0
    for r,c,t in R:
        d=norm(''.join(K.get(x,'?') for x in c.split('.')));g=norm(t);e+=lev(d,g);n+=max(len(d),len(g))
    return 1-e/n
s=score(K); random.seed(1712); C=[]
for _ in range(200):
    v=list(K.values());random.shuffle(v);C.append(score(dict(zip(K,v))))
codes=[x for r in R for x in r[1].split('.')]
print('score %.4f best_control %.4f mean_control %.4f codes %d covered %d'%(s,max(C),sum(C)/200,len(codes),sum(x in K for x in codes)))
print('PASS' if s>=.85 and s>=max(C)+.30 else 'FAIL')
for r,c,t in R: print(r,' '.join(K.get(x,'?'+x+'?') for x in c.split('.')),'|',t)
