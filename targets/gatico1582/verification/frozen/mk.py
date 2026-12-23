import random,re,sys
c=open(sys.argv[1],encoding='utf-8',errors='replace').read().lower()
c=re.sub('[àá]','a',c);c=re.sub('[èé]','e',c);c=c.replace('ì','i').replace('ò','o').replace('ù','u').replace('j','i').replace('y','i').replace('v','u')
c=re.sub('[^abcdefghilmnopqrstuxz]','',c)
T=open('train.txt').read().split()
num=[t for t in T if t[0].isdigit()]
types=sorted(set(num),key=lambda t:-num.count(t))
from collections import Counter
for s in range(10):
    r=random.Random(1000+s)
    p=r.randrange(len(c)-5000); run=c[p:p+len(num)]
    f=Counter(run); let=list(f)
    # homophones : un par lettre puis au plus fort rapport frequence/homophones
    h={l:1 for l in let}
    while sum(h.values())<len(types):
        l=max(let,key=lambda x:f[x]/h[x] if f[x]>h[x] else -1); h[l]+=1
    codes=list(set(num)); codes.sort(); r.shuffle(codes)
    m={}
    for l in let: m[l]=[codes.pop() for _ in range(h[l])]
    enc=[r.choice(m[l]) for l in run]; i=0; out=[]
    for t in T:
        if t[0].isdigit(): out.append(enc[i]); i+=1
        else: out.append(t if t=='|' else t)
    open(f'synth/s{s}.txt','w').write(' '.join(out)+'\n'); open(f'synth/s{s}.key','w').write(run+'\n')
for s in range(20):
    r=random.Random(2000+s); x=num[:]; r.shuffle(x); it=iter(x)
    open(f'shuf/x{s}.txt','w').write(' '.join(next(it) if t[0].isdigit() else t for t in T)+'\n')
