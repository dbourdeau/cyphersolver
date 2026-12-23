import collections
from base import load,segs
n=load('gel/copie_B_4592.txt'); s=segs(n)
T=[l.split(None,1) for l in open('gel/paires_train_v2.txt') if not l.startswith('#')]
A='aeinrwdhmquzcglptybfkosx'
obs=[]
for (k,c),(k2,t) in zip(s,T):
    t=t.replace(' ','').strip().replace('j','i').replace('v','u')
    if len(t)!=len(c): print('LEN',k,len(c),len(t)); continue
    obs+=[(k,x,l) for x,l in zip(c,t) if l!='?']
if __name__=='__main__':
    for r in range(3):
        print('run',r)
        by=collections.defaultdict(list)
        for k,x,l in obs:
            if (x-25)//24==r: by[k].append((x-25-24*r-A.index(l))%24)
        for k in sorted(by): print(k,collections.Counter(by[k]).most_common())
    # offsets for whole 72 range, letter by run
