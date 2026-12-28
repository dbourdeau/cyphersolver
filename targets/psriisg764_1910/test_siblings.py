# cles des dossiers PSR freres (origin/main, lecture seule) essayees sur les paires v017 / v027
import csv,subprocess,sys,re,collections,random
D,REPO=sys.argv[1:3];R='refs/remotes/origin/main'
sh=lambda *a:subprocess.run(['git','-C',REPO,*a],capture_output=True,text=True,check=True).stdout
P={}
for v in('v017','v027'):
  P[v]=[(tuple(map(int,g.rstrip('?').split('/'))),b) for r in csv.DictReader(open(f'{D}/pairs-{v}.tsv'),delimiter='\t') for g,b in zip(r['groupes'].split(),r['clair']) if g!='?']
F=lambda s:s.lower().replace('ѣ','е').replace('і','и').replace('й','и').replace('ѳ','ф').replace('ё','е')
T={}
def text(name,rows):
  for hs in(0,1):
    T[name+(' ъ non compte' if hs else '')]={(n,i+1):c for n,l in rows for i,c in enumerate([c for c in F(l) if c.isalpha() and not(hs and c=='ъ')])}
for f in sh('ls-tree','-r','--name-only',R,'targets').split('\n'):
  if not re.match(r'targets/psr.*key.*\.tsv$',f):continue
  L=[l.split('\t') for l in sh('show',f'{R}:{f}').split('\n') if l and l[0]!='#']
  if L[0][:3]==['page','line','text']:
    pg=collections.defaultdict(list)
    for l in L[1:]:
      if l[1].isdigit():pg[l[0]].append((int(l[1]),l[2]))
    for p in pg:text(f[8:]+' p.'+p,pg[p])
  elif L[0][:2]==['line','text']:text(f[8:],[(int(l[0]),l[1]) for l in L[1:] if l[0].isdigit()])
  else:
    d={}
    for l in L[1:]:
      m=re.fullmatch(r'(\d+)/(\d+)',l[0])
      if m and len(l)>1 and l[1]:d[int(m[1]),int(m[2])]=F(l[1])
    if d:T[f[8:]]=d
    else:print('format non teste',f,L[0][:4])
A='абвгдежзиклмнопрстуфхцчшщыюя'
T['ЕЛИЗАВЕТА']={(i+1,j+1):A[A.index(c)+j] for i,c in enumerate('елизавета') for j in range(28-A.index(c))}
print('tables',len(T))
for v in P:
  s=[]
  for n,k in T.items():
    for o in('num=ligne','num=lettre'):
      q=[(k.get(g if o=='num=ligne' else g[::-1]),F(b)) for g,b in P[v]];c=[x for x in q if x[0]]
      s.append((sum(a==b for a,b in c),len(c),n,o))
  s.sort(reverse=True);print(v,'total',len(P[v]))
  for x in s[:5]:print('  %d justes / %d couverts  %s  %s'%x)
  print('  ',[x for x in s if x[2]=='ЕЛИЗАВЕТА'])
