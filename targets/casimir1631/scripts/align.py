import re,collections,sys,json
S='/private/tmp/claude-502/s/484349471752/scratchpad/'
def firstalt(s): return re.sub(r'\{([^|}]*)\|[^}]*\}',r'\1',s)
def normw(w):
  w=w.lower().replace('ÿ','y').replace('ä','a').replace('ö','o').replace('ü','u').replace('ß','ss')
  w=re.sub(r'[^a-z]','',w); return w.replace('y','i').replace('j','i').replace('v','u').replace('th','t').replace('ck','k').replace('ff','f').replace('dt','t')
# --- doublet entries
D=[];clair=[]
sec='T'
for l in open(S+'C2/T-doublet-0305.txt'):
  if l.startswith('# DOUTES'): sec='X'
  if l.startswith('# CLAIR'): sec='C'; continue
  if l.startswith('#') : continue
  p=l.rstrip('\n').split('\t')
  if sec=='T' and len(p)>=5 and not p[0].endswith(('_M','_M2')):
    nums=[x for x in re.findall(r'\d+|\?',firstalt(p[2]).replace('{','').replace('}',''))]
    g=p[3].strip()
    gl=None
    if g!='--' and not g.startswith('(') :
      g2=re.sub(r'\[[^\]]*\]','',g); g2=re.sub(r'\([^)]*\)','',g2); g2=re.sub(r'\{([^}]*?)\??\}',r'\1',g2).strip()
      if g2 and '[sur' not in g and '+' not in g: gl=g2
    D.append(dict(id=p[0],nums=nums,gl=gl))
  elif sec=='C' and len(p)>=2: clair.append((p[0],p[1]))
# doublet key from glosses (exact length, single gloss)
cnt=collections.defaultdict(collections.Counter)
for d in D:
  if d['gl']:
    w=normw(d['gl'].replace(' ',''))
    if len(w)==len(d['nums']):
      for n,c in zip(d['nums'],w): cnt[n][c]+=1
dk={n:c.most_common(1)[0][0] for n,c in cnt.items()}
print('doublet key',len(dk),' '.join(f'{n}={dk[n]}' for n in sorted(dk,key=lambda x:int(x) if x.isdigit() else 0)))
amb={n:dict(c) for n,c in cnt.items() if len(c)>1}
print('doublet ambig',amb)
# doublet word stream
it=iter(D); ds=[]
for lid,t in clair:
  for tok in re.findall(r'‹C›|\S+',t):
    if tok=='‹C›':
      try: d=next(it)
      except StopIteration: d=None
      if d: ds.append(('C',d))
    else:
      w=normw(tok)
      if w: ds.append(('W',w))
# original word stream
os_=[]
for l in open(S+'C1/T-original-0305.txt'):
  if l.startswith('#') or '\t' not in l: continue
  lid,s=l.rstrip('\n').split('\t',1)
  if lid.endswith(('_M1','_M2','_M3')): continue
  s=firstalt(s).replace('(','')
  for part in re.split(r'(\[[^\]]*\])',s):
    if part.startswith('['):
      for w in part[1:-1].split():
        w=normw(w)
        if w: os_.append(('W',w))
    else:
      for run in re.split(r'[,\s]+',part):
        run=run.strip('.-; ')
        if not run: continue
        for sub in re.split(r'-',run):
          g=[x for x in sub.split('.') if x]
          if not g: continue
          # split codes out
          cur=[]
          for x in g:
            if len(x)>=3 and x.isdigit():
              if cur: os_.append(('C',cur)); cur=[]
              os_.append(('K',x))
            else: cur.append(x)
          if cur: os_.append(('C',cur))
print(len(os_),len(ds))
# DP alignment
import difflib
def sim(a,b): return difflib.SequenceMatcher(None,a,b).ratio()
n,m=len(os_),len(ds)
INF=1e9
cost=[[INF]*(m+1) for _ in range(n+1)]; bp=[[None]*(m+1) for _ in range(n+1)]
cost[0][0]=0
for i in range(n+1):
  for j in range(m+1):
    c=cost[i][j]
    if c>=INF: continue
    if i<n and cost[i+1][j]>c+1: cost[i+1][j]=c+1; bp[i+1][j]=(i,j,'o')
    if j<m and cost[i][j+1]>c+1: cost[i][j+1]=c+1; bp[i][j+1]=(i,j,'d')
    if i<n and j<m:
      a,b=os_[i],ds[j]; mc=None
      if a[0]=='W' and b[0]=='W': s=sim(a[1],b[1]); mc=0 if s>0.75 else (1.5 if s>0.5 else None)
      elif a[0]=='C' and b[0]=='C':
        la,lb=len(a[1]),len(b[1]['nums']); mc=0.2+0.3*abs(la-lb)
      elif a[0]=='K' and b[0]=='C': mc=0.6
      if mc is not None and cost[i+1][j+1]>c+mc: cost[i+1][j+1]=c+mc; bp[i+1][j+1]=(i,j,'m')
i,j=n,m; pairs=[]
while (i,j)!=(0,0):
  pi,pj,t=bp[i][j]
  if t=='m': pairs.append((os_[pi],ds[pj]))
  i,j=pi,pj
pairs.reverse()
out=[]
for a,b in pairs:
  if a[0] in 'CK' and b[0]=='C':
    d=b[1]; dec=''.join(dk.get(x,'?') for x in d['nums'])
    out.append(dict(orig=a[1],did=d['id'],dnums=d['nums'],gloss=d['gl'],ddec=dec))
json.dump(out,open(S+'K/pairs.json','w'),indent=0)
for o in out: print(o['did'],'.'.join(o['orig']) if isinstance(o['orig'],list) else o['orig'],'|',o['gloss'],'|',o['ddec'])
