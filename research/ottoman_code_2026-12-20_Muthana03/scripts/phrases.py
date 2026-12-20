# Repeated sequences (>=3 groups, in >=2 different telegrams, duplicates of the same text excluded) per numbering.
from corp import *
def phrases(h,minlen=3,maxlen=12):
    seen=collections.defaultdict(set)
    for k,gs in H[h].items():
        for n in range(minlen,maxlen+1):
            for i in range(len(gs)-n+1): seen[tuple(gs[i:i+n])].add(k)
    cand={p:ks for p,ks in seen.items() if len(ks)>=2}
    # keep maximal phrases
    out=[]
    for p,ks in sorted(cand.items(),key=lambda x:(-len(x[0]),-len(x[1]))):
        if any(len(q)>len(p) and len(kq)>=len(ks) and any(q[i:i+len(p)]==p for i in range(len(q)-len(p)+1)) for q,kq in out): continue
        out.append((p,ks))
    return out
if __name__=='__main__':
    for h in ('H1','H2'):
        o=phrases(h)
        with open(f'phrases_{h}.txt','w') as f:
            for p,ks in sorted(o,key=lambda x:(-len(x[1]),-len(x[0]))):
                f.write('%2d tel  %s   [%s]\n'%(len(ks),' '.join(p),' '.join(sorted(ks))))
        print(h,len(o),'maximal repeated phrases')
        for p,ks in sorted(o,key=lambda x:(-len(x[1]),-len(x[0])))[:25]: print('  %2d  %s'%(len(ks),' '.join(p)))
    # terminal statistics
    for h,end in (('H1','8453'),('H2','8421')):
        n=len(H[h]); last=sum(1 for gs in H[h].values() if gs and gs[-1]==end); last2=sum(1 for gs in H[h].values() if end in gs[-3:])
        c=counter(h)[end]
        inlast3=sum(gs[-3:].count(end) for gs in H[h].values())
        print(h,end,'occurs %d times; %d of them within the last three groups of a telegram (%d telegrams of %d)'%(c,inlast3,last2,n))
    first=collections.Counter(gs[0] for gs in H['H1'].values()); print('H1 first groups',first.most_common(6))
    first=collections.Counter(gs[0] for gs in H['H2'].values()); print('H2 first groups',first.most_common(6))
    tails=collections.Counter(T[k]['tail'] for k in T); print('left-over figures after the last full group:',tails.most_common())
