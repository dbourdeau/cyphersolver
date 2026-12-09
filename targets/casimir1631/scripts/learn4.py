# K2: K1 + DP alignment of unequal-length word pairs, iterated; construction letter (5 March 1632) only.
import json,collections,re,sys
S='/private/tmp/claude-502/s/484349471752/scratchpad/'
P=json.load(open(S+'K/pairs.json'))
MINC=int(sys.argv[1]) if len(sys.argv)>1 else 2; PCT=float(sys.argv[2]) if len(sys.argv)>2 else 0.08
def normw(w):
  w=w.lower().replace('ÿ','y').replace('ä','a').replace('ö','o').replace('ü','u').replace('ß','ss')
  w=re.sub(r'[^a-z]','',w); return w.replace('y','i').replace('j','i').replace('v','u')
cands=[]
for p in P:
  o=p['orig']
  if not isinstance(o,list): continue
  for d in {p['ddec'], normw(p['gloss'] or '')}:
    if d and '?' not in d and abs(len(d)-len(o))<=2: cands.append((o,d))
def align(o,d,K):
  n,m=len(o),len(d); INF=9e9
  C=[[INF]*(m+1) for _ in range(n+1)]; B=[[None]*(m+1) for _ in range(n+1)]; C[0][0]=0
  for i in range(n+1):
    for j in range(m+1):
      if C[i][j]>=INF: continue
      if i<n and j<m:
        c=C[i][j]+(0 if d[j] in K.get(o[i],d[j]) else 1)
        if c<C[i+1][j+1]: C[i+1][j+1]=c; B[i+1][j+1]=(i,j)
      if i<n and C[i][j]+1<C[i+1][j]: C[i+1][j]=C[i][j]+1; B[i+1][j]=(i,j)
      if j<m and C[i][j]+1<C[i][j+1]: C[i][j+1]=C[i][j]+1; B[i][j+1]=(i,j)
  out=[];i,j=n,m
  while (i,j)!=(0,0):
    pi,pj=B[i][j]
    if i-pi==1 and j-pj==1: out.append((o[pi],d[pj]))
    i,j=pi,pj
  return C[n][m],out
K={}
for l in open(S+'K/KEY-K1.tsv'):
  if not l.startswith('#'): p=l.split('\t'); K[p[0]]=p[1]
for it in range(3):
  cnt=collections.defaultdict(collections.Counter); used=0
  for o,d in cands:
    c,al=align(o,d,K)
    if c<=1+abs(len(o)-len(d)) and c/len(o)<=0.35:
      used+=1
      for n,ch in al:
        if n.isdigit() and len(n)==2: cnt[n][ch]+=1
  K2={}
  for n,c in cnt.items():
    tot=sum(c.values())
    s=set(c) if tot<=2 else {l for l,k in c.items() if k>=MINC and k/tot>=PCT}
    if s: K2[n]=''.join(sorted(s))
  K=K2
with open(S+'K/KEY-K2.tsv','w') as f:
  f.write(f'# K2 = K1 extended by DP alignment of equal and unequal (<=2) word pairs original<->Doublet (decoded or glossed), 3 iterations; rule count>={MINC} and >={PCT} share. Construction letter of 5 March 1632 only.\n')
  for n in sorted(K,key=int): f.write(f'{n}\t{K[n]}\t{dict(cnt[n])}\n')
print(used,' '.join(f'{n}={K[n]}' for n in sorted(K,key=int)))
