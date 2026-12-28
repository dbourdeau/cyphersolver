import re,random,sys,glob,os
from collections import Counter
import math
txt=''
for f in glob.glob(sys.argv[1]+'/*'):
    if os.path.isfile(f): txt+=' '+open(f,encoding='utf8',errors='ignore').read()
t=re.sub('[^a-z]','',txt.lower().replace('v','u').replace('j','i'))[:3000000]
print(len(t)); N=23;A='abcdefghiklmnopqrstuxyz'
c3=Counter(t[i:i+3] for i in range(len(t)-2));c2=Counter(t[i:i+2] for i in range(len(t)-2))
def sc(s): return sum(math.log((c3[s[i:i+3]]+.5)/(c2[s[i:i+2]]+11)) for i in range(len(s)-2))/max(1,len(s)-2)
G=['necruocniotesrosco','laeilant','deantaue','oiuoittepe','eiuerapeneag','cteqtcoase','osach','indisnauxmiceui','pruloum','ecosrum','isarsescouisaeeocecexisuxosis']
def total(f): 
    v=[f(g) for g in G]; return sum(sc(x)*(len(x)-2) for x in v)/sum(len(x)-2 for x in v)
print('plain',total(lambda s:s),'reversed',total(lambda s:s[::-1]))
def shift(k): return lambda s:''.join(A[(A.index(c)+k)%N] if c in A else c for c in s)
print(sorted([(round(total(shift(k)),2),k) for k in range(1,23)],reverse=True)[:4])
print('atbash',total(lambda s:''.join(A[N-1-A.index(c)] if c in A else c for c in s)))
r=[]
for j in range(500):
    def f(s):
        l=list(s);random.shuffle(l);return ''.join(l)
    r.append(total(f))
r.sort();print('shuffled mean',sum(r)/500,'95%',r[475],'max',r[-1])
w=random.Random(1);print('real Latin',sum(sc(t[i:i+12]) for i in [w.randrange(len(t)-20) for _ in range(500)])/500)
