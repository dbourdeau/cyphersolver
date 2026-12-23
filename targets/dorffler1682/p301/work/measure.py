import re,random,difflib
from collections import defaultdict
key={}
import os
P='../../' if os.path.exists('../../key.tsv') else './'
for f in(P+'key.tsv',P+'key_corrections.tsv'):
  for l in open(f,encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if l[0]!='#' and p[0].isdigit(): key[p[0]]=p[1]
def L(f):return [[x.strip() for x in l.split('|',1)] for l in open(f,encoding='utf-8') if '|' in l]
C=[[i,re.sub(r'\{[^}]*\}','.',b)] for i,b in L('consensus.txt')];G=dict(L('blind/B_gloss.txt'))
T=lambda b:[t for t in re.split(r'[.\s]+',b) if t]
def n(s):
  s=re.sub(r'\{[^}]*\}|\[[^\]]*\]|\([^)]*\)','',s).lower()
  for a,b in(('ä','a'),('ö','o'),('ü','u'),('ß','s'),('ÿ','i'),('y','i'),('j','i'),('v','u'),('ck','k'),('tz','z')): s=s.replace(a,b)
  s=re.sub('[^a-z]','',s); return re.sub(r'(.)\1',r'\1',s)
def dec(t,k,m=False):
  c=t.endswith('~');t=t.rstrip('~');v=k.get(t,'')
  if not v and not(int(t)<14 or int(t)==155 or int(t)>=349): v='?'
  return v+('~' if c else '') if m else v
def score(k,ps):
  a=n(''.join(dec(t,k) for i,b in C if i[:4] in ps for t in T(b)));b=n(' '.join(G.get(i,'') for i,_ in C if i[:4] in ps))
  return difflib.SequenceMatcher(None,a,b,False).ratio()
rng=random.Random(1682);cl=defaultdict(list)
for k,v in key.items(): cl[len(v)].append(k)
def shuf():
  o={}
  for ks in cl.values():
    vs=[key[k] for k in ks];rng.shuffle(vs);o.update(zip(ks,vs))
  return o
ctr=[shuf() for _ in range(200)]
for name,ps in(('held out 302R+304L',('302R','304L')),('working 301R+302L+303L',('301R','302L','303L'))):
  c=[score(k,ps) for k in ctr];print(name,round(score(key,ps),4),'controls max',round(max(c),4),'mean',round(sum(c)/200,4))
if __name__=='__main__':
  for i,b in C: print(i,'-'.join(dec(t,key,1) or '0' for t in T(b)));print('        G:',G.get(i,''))
