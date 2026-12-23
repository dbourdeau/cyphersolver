# Frozen rule (PREREG.md, 3): mean Spanish trigram log-probability of the decode, true key vs 200 letter-shuffled keys.
import json,sys,re,math,random,unicodedata
from collections import Counter
K=json.load(open('key_v2_frozen.json'));k={int(a):b for d in K.values() for a,b in d.items()}
t=unicodedata.normalize('NFD',open(sys.argv[1],encoding='utf8',errors='ignore').read().lower())
t=re.sub('[^a-z]','',t.replace('j','i').replace('v','u'))
T=Counter(t[i:i+3] for i in range(len(t)-2));N=sum(T.values());V=24**3
lp=lambda s:sum(math.log((T[s[i:i+3]]+.5)/(N+.5*V)) for i in range(len(s)-2))/(len(s)-2)
g=[int(x.strip('^')) for l in open('cipher_A.txt') if l[0]!='#' for x in l.split('|')[1].split() if x not in './']
dec=lambda k:''.join(k.get(x,'') for x in g)
r=lp(dec(k));random.seed(1676);c=[]
for _ in range(200):
    v=list(k.values());random.shuffle(v);c.append(lp(dec(dict(zip(k,v)))))
print('corpus letters',len(t));print('groups',len(g),'without a key value',sum(x not in k for x in g))
print('true key %.4f'%r);print('200 shuffled keys: max %.4f mean %.4f'%(max(c),sum(c)/200));print('passed',r>max(c))
