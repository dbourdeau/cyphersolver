import sys,random
from collections import defaultdict
R=[l.split('\t') for l in open(sys.argv[1],encoding='utf8').read().splitlines() if l and l[0]!='#']
pas=defaultdict(list)
for p,w,g,t in R: pas[p[:6].rstrip('abc')]+=list(zip(g.split(),t.split()))
def st(s,P):
  n=h=c=0
  for i in range(len(s)):
    for j in range(i+P,len(s),P):
      a,b=s[i],s[j]
      if '?' in (a[1],b[1]): continue
      if a[1]==b[1]: n+=1; h+=a[0]==b[0]
      elif a[0]==b[0]: c+=1
  return n,h,c
random.seed(2512)
for p,s in pas.items():
  n,h,c=st(s,18); m=[];pi=[i for i,x in enumerate(s) if x[1]!='?']
  for _ in range(200):
    L=[s[i][1] for i in pi];random.shuffle(L);q=list(s)
    for i,l in zip(pi,L): q[i]=(s[i][0],l)
    a,b,_c=st(q,18); m.append(b/a if a else 0)
  print(p,'groupes',len(s),'| P=18 : paires',n,'accords',h,'S',round(h/n,3) if n else None,'C',c,'| temoins max S',round(max(m),3),'moy',round(sum(m)/200,3))
  print('   autres P (paires,accords,C):',{P:st(s,P) for P in range(2,31) if P!=18 and st(s,P)[1]>=2})
