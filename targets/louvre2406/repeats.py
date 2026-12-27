"""Do groups of signs repeat more than chance? usage: python repeats.py <signs file>"""
import sys,random,collections
S=[l.split()[1:] for l in open(sys.argv[1]) if l[0]!='#']
def stat(S):
    r=[];d=0
    for n in (2,3,4):
        c=collections.Counter(tuple(l[i:i+n]) for l in S for i in range(len(l)-n+1) if '?' not in ''.join(l[i:i+n])); r.append(sum(v*(v-1)//2 for v in c.values()))
    return r
r=stat(S);F=[t for l in S for t in l];random.seed(1);R=[]
for _ in range(20000):
    random.shuffle(F);it=iter(F);R.append(stat([[next(it) for _ in l] for l in S]))
print(sys.argv[1],len(F),'signs,',len({t.rstrip('?') for t in F}),'kinds')
for k,n in enumerate((2,3,4)): print(' groups of',n,': repeats',r[k],'; shuffled mean %.2f'%(sum(x[k] for x in R)/len(R)),'; share of shuffles as high %.5f'%(sum(x[k]>=r[k] for x in R)/len(R)))
