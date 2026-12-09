import json,collections,re
S='/private/tmp/claude-502/s/484349471752/scratchpad/'
P=json.load(open(S+'K/pairs.json'))
def normw(w):
  w=w.lower().replace('ÿ','y').replace('ä','a').replace('ö','o').replace('ü','u').replace('ß','ss')
  w=re.sub(r'[^a-z]','',w); return w.replace('y','i').replace('j','i').replace('v','u')
cands=[]
for p in P:
  o=p['orig']
  if not isinstance(o,list): continue
  d=p['ddec']; g=normw(p['gloss'] or '')
  if len(o)==len(d):
    if '?' in d and len(g)==len(d): d=''.join(g[i] if c=='?' else c for i,c in enumerate(d))
    if '?' not in d: cands.append((o,d))
  elif len(o)==len(g): cands.append((o,g))
def learn(cs):
  cnt=collections.defaultdict(collections.Counter)
  for o,d in cs:
    for n,c in zip(o,d):
      if n.isdigit(): cnt[n][c]+=1
  K={}
  for n,c in cnt.items():
    tot=sum(c.values())
    s=set(c) if tot<=2 else {l for l,k in c.items() if k>=2 and k/tot>=0.10}
    if s: K[n]=''.join(sorted(s))
  return K,cnt
K,cnt=learn(cands)
keep=[]
for o,d in cands:
  ok=sum(1 for n,c in zip(o,d) if n in K and c in K[n])/len(o)
  keep.append((o,d))
K,cnt=learn(keep)
print(len(cands),len(keep))
with open(S+'K/KEY-K1.tsv','w') as f:
  f.write('# Casimir 1631-32 two-digit polyphonic table K1, learned ONLY from the 5 March 1632 dispatch: bare original (R0002222 frames 163-164) aligned word by word with the glossed Doublet (frames 166-168), the Doublet decoded with its own gloss-learned key. Rule: letters seen >=2 times and >=10%% of that number (all letters if seen <=2 times); all aligned equal-length pairs used. number<TAB>letters<TAB>counts\n')
  for n in sorted(K,key=int): f.write(f'{n}\t{K[n]}\t{dict(cnt[n])}\n')
for n in sorted(K,key=int): print(n,K[n],dict(cnt[n]))
json.dump(keep,open(S+'K/construction_pairs.json','w'))
