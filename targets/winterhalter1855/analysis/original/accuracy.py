from pathlib import Path
for l in ['fr','en','de']:
 a=''.join(Path(l+'.answer').read_text().split())
 for s in ['test','test35-0','test35-1','test35-2']:
  t=Path(l+'.'+s).read_text().split()
  b=''.join(t[6:])
  assert len(a)==len(b)==257
  print(l,s,t[3],sum(i==j for i,j in zip(a,b)),len(a),t[5])
 for name in ['wff','bas-photo']:
  for mode in [0,1,2]:
   d=Path(l+'.'+name+'-'+str(mode)).read_text().splitlines();assert len(d)==11
   print(l,name,mode,d[0].split()[5],max(float(i.split()[5]) for i in d))
