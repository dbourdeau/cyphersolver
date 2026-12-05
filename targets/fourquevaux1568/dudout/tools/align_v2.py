# Alignement entraînement v2 : lit UNIQUEMENT P1-L01..P1-L30.
import json,sys,re,unicodedata,collections
D=sys.argv[1]; key=json.load(open(sys.argv[2]))
def nc(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha() and ord(c)<128)
    return s.replace('v','u').replace('j','i').replace('y','i')
toks=[]
for l in open(D+'/transcription/RELEVE-V2.txt'):
    tag,s=l.rstrip('\n').split('\t')
    if not ('P1-L01'<=tag<='P1-L30'): continue
    for t in s.split():
        if t=='/': continue
        if t.startswith('{'): toks.append(('CLAIR',t.strip('{}'),tag)); continue
        toks.append(('S',t.rstrip('?') or '?',tag))
R=nc(open(D+'/TRAIN-V2.txt').read())
# chaîne décodée avec origine
dec=[];orig=[]
for i,(k,v,tag) in enumerate(toks):
    s=nc(v) if k=='CLAIR' else (key.get(v,'#'))
    if s=='#': s='#'
    for c in nc(s) if s!='#' else '#': dec.append(c);orig.append(i)
n,m=len(dec),len(R)
import array
INF=10**9
# DP global avec '#' joker (coût 0 pour 1 lettre, 0.5 par lettre supplémentaire absorbée)
dp=[[0]*(m+1) for _ in range(n+1)]; bt=[[0]*(m+1) for _ in range(n+1)]
for j in range(1,m+1): dp[0][j]=j; bt[0][j]=2
for i in range(1,n+1):
    dp[i][0]=i; bt[i][0]=1
    a=dec[i-1]
    for j in range(1,m+1):
        sub=dp[i-1][j-1]+(0 if (a==R[j-1] or a=='#') else 1)
        dele=dp[i-1][j]+1; ins=dp[i][j-1]+(0.4 if a=='#' else 1)
        b=min(sub,dele,ins); dp[i][j]=b; bt[i][j]=0 if b==sub else (1 if b==dele else 2)
i,j=n,m; got=collections.defaultdict(str)
while i>0 or j>0:
    t=bt[i][j]
    if t==0: got[orig[i-1]]=R[j-1]+got[orig[i-1]]; i-=1;j-=1
    elif t==1: i-=1
    else:
        if i>0: got[orig[i-1]]=R[j-1]+got[orig[i-1]]
        j-=1
print('distance',dp[n][m],'n',n,'m',m)
tally=collections.defaultdict(collections.Counter)
for idx,(k,v,tag) in enumerate(toks):
    if k=='S': tally[v][got.get(idx,'')]+=1
for v,c in sorted(tally.items(),key=lambda x:-sum(x[1].values())):
    print(v,key.get(v,'-'),sum(c.values()),c.most_common(6))
if len(sys.argv)>3:
    cur=None;line=''
    for idx,(k,v,tag) in enumerate(toks):
        if tag!=cur:
            if cur: print(cur,line)
            cur=tag;line=''
        line+=f'{v}={got.get(idx,"")} '
    print(cur,line)
