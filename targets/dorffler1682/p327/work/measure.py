import re,random,difflib
from collections import defaultdict
key={}
for f in('../../key.tsv','../../key_corrections.tsv'):
  for l in open(f):
    p=l.rstrip('\n').split('\t')
    if l[0]!='#' and p[0].isdigit(): key[p[0]]=p[1]
def L(f):return [ [x.strip() for x in l.split('|',1)] for l in open(f) if '|' in l]
C=L('consensus.txt');G=dict(L('blind/B_gloss.txt'))
def n(s):
  s=re.sub(r'\{[^}]*\}|\[[^\]]*\]|\([^)]*\)','',s).lower()
  for a,b in(('ä','a'),('ö','o'),('ü','u'),('ß','s'),('ÿ','i'),('y','i'),('j','i'),('v','u'),('w','w'),('ck','k'),('tz','z')): s=s.replace(a,b)
  s=re.sub('[^a-z]','',s); return re.sub(r'(.)\1',r'\1',s)
def dec(t,k,m=False):
  c=t.endswith('~');t=t.rstrip('~');v=k.get(t,'')
  if not v and not(int(t)<14 or int(t)==155 or int(t)>=349): v='?'
  return v+('~' if c else '') if m else v
def score(k,p):
  a=n(''.join(dec(t,k) for i,b in C if i.startswith(p) for t in b.split('.')));b=n(' '.join(G[i] for i,_ in C if i.startswith(p)))
  return difflib.SequenceMatcher(None,a,b,False).ratio()
rng=random.Random(1683);cl=defaultdict(list)
for k,v in key.items(): cl[len(v)].append(k)
def shuf():
  o={}
  for ks in cl.values():
    vs=[key[k] for k in ks];rng.shuffle(vs);o.update(zip(ks,vs))
  return o
ctr=[shuf() for _ in range(200)]
for p in('327','326L'):
  c=[score(k,p) for k in ctr];print(p,round(score(key,p),4),'controls max',round(max(c),4),'mean',round(sum(c)/200,4))
for i,b in C: print(i,'-'.join(dec(t,key,1) for t in b.split('.')));print('        G:',G[i])
