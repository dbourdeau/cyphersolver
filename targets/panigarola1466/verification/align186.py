import re,random,collections
P="porcivenetianiliqualihaluymoltosulstomachonanchedaaltrenationeitaliane"
def toks(f):
  t=[]
  for l in open(f):
    if re.match(r"\d:",l): t+=l.split(":",1)[1].split()
  return t[:-2]
def agree(t,p):
  d=collections.defaultdict(collections.Counter)
  for a,b in zip(t,p): d[a][b]+=1
  r=[c for c in d.values() if sum(c.values())>1]
  return sum(max(c.values()) for c in r),sum(sum(c.values()) for c in r),len(d),d
random.seed(1466)
for f in("frozen/no186_first_transcription.txt","../transcription_186.txt"):
  t=toks(f);assert len(t)==len(P)==70,(len(t),len(P))
  a=agree(t,P);w=[]
  for i in range(1000):
    p=list(P)
    if i<69: p=p[i+1:]+p[:i+1]
    else: random.shuffle(p)
    w.append(agree(t,p)[0])
  print(f,a[:3],"controls max",max(w),"mean",sum(w)/1000)
for s,c in a[3].items(): print(s,dict(c),end="; ")
