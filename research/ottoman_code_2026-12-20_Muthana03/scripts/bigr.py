from corp import *
import sys
def table(h,top=45,k=7):
    c=counter(h); pre=collections.defaultdict(collections.Counter); suc=collections.defaultdict(collections.Counter)
    pos=collections.defaultdict(list)
    for kk,gs in H[h].items():
        n=len(gs)
        for i,g in enumerate(gs):
            pre[g][gs[i-1] if i else '^^^^']+=1; suc[g][gs[i+1] if i+1<n else '$$$$']+=1
            pos[g].append(i/max(1,n-1))
    for g,n in c.most_common(top):
        print('%s %3d  ntel %2d  pre: %s'%(g,n,sum(1 for gs in H[h].values() if g in gs),' '.join('%s×%d'%(x,m) for x,m in pre[g].most_common(k))))
        print('                    suc: %s   (#distinct pre %d suc %d)'%(' '.join('%s×%d'%(x,m) for x,m in suc[g].most_common(k)),len(pre[g]),len(suc[g])))
if __name__=='__main__': table(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 45)
