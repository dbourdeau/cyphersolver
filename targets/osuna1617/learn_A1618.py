import sys,math,collections,re,pickle,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import keytest as K
base=os.path.dirname(os.path.abspath(__file__))+'/'
T=K.toks(base+'T_019_cipher.txt')
C=K.norm(open(base+'T_020_clear.txt',encoding='utf-8').read().split('\n',1)[1])
n,M=len(T),len(C)
SEED={'26':'que','hur':'co','92':'ta','v':'n','95':'to','fer':'la','68':'re','far':'clu','78':'si','14':'o','ed':'de','77':'ese'}
shape=re.compile(r'^(?:[bcdfgklmnpqrstuxz]|ch|ll|qu|rr|[bcdfgpt][lr])?[aeiou]{1,2}[nsrlmdz]?$')
def shp(s):
    if len(s)==0: return -3.0
    if len(s)==1: return 0.0
    if shape.match(s): return 0.0
    return -5.0
cnt=collections.defaultdict(collections.Counter)
W=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
def lp(t,s):
    c=cnt[t]; tot=sum(c.values())
    l=math.log((c[s]+0.5)/(tot+0.5*30))
    if t in SEED and SEED[t]==s: l+=4
    return l*W+shp(s)
def align():
    NEG=-1e18
    dp=[[NEG]*(M+1) for _ in range(n+1)]; bp=[[None]*(M+1) for _ in range(n+1)]
    dp[0][0]=0
    for j in range(1,M+1): dp[0][j]=-3-0.5*j; bp[0][j]=('skip',j)
    for i in range(1,n+1):
        t=T[i-1]
        for j in range(M+1):
            for L in range(0,5):
                if j-L<0: continue
                v=dp[i-1][j-L]
                if v==NEG: continue
                v+=lp(t,C[j-L:j])
                if v>dp[i][j]: dp[i][j]=v;bp[i][j]=('tok',L)
        for j in range(M+1):
            for k in range(1,min(j,40)+1):
                v=dp[i][j-k]
                if v==NEG or bp[i][j-k] is None or bp[i][j-k][0]!='tok': continue
                v+=-5-0.5*k
                if v>dp[i][j]: dp[i][j]=v;bp[i][j]=('skip',k)
    j=max(range(M+1),key=lambda j:dp[n][j]); end=dp[n][j]
    ass=[None]*n;i=n
    while i>0:
        b=bp[i][j]
        if b[0]=='skip': j-=b[1]; b=bp[i][j]
        L=b[1]; ass[i-1]=C[j-L:j]; j-=L; i-=1
    return ass,end
for it in range(10):
    ass,sc=align(); cnt.clear()
    for t,s in zip(T,ass): cnt[t][s]+=1
    print(it,round(sc,1),file=sys.stderr)
pickle.dump((T,ass),open('ass2.pkl','wb'))
# print by line
lines=[l.split() for l in open(base+'T_019_cipher.txt',encoding='utf-8') if not l.startswith('#')]
k=0
for ln in lines:
    print(' '.join(f'{t}={ass[k+i]}' for i,t in enumerate(ln))); k+=len(ln); print()
