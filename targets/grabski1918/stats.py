import re,collections,sys
t=''.join(l.strip().replace(' ','') for l in open(__file__.replace('stats.py','ct.txt')) if l[0]!='#')
C=collections.Counter
print(len(t)); print(C(t).most_common())
n=len(t);c=C(t);print('IC',sum(v*(v-1) for v in c.values())/n/(n-1)*26)
print(C(t[i:i+2] for i in range(n-1)).most_common(60))
for L in(6,8,10,12):
  print(L,[x for x in C(t[i:i+L] for i in range(n-L)).most_common(14)])
# successor sets
for a in sorted(c):
  s=C(t[i+1] for i in range(n-1) if t[i]==a); print(a,c[a],s.most_common(12))
