import csv,sys,random
sys.path.insert(0,'.')
from common import norm, mark
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
def key(v): 
    v=norm(v); return v[:4]
SEC={}
for r in R:
    if r['status'] not in ('aligned-multi','aligned+1808'): continue
    if r['value'].startswith('-'): continue   # only word starts
    n,mk=mark(r['code'])
    if n is None: continue
    SEC.setdefault(mk,[]).append((n,key(r['value']),r['value']))
def tau(L):
    c=d=0
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            a=(L[i][0]-L[j][0]); b=(L[i][1]>L[j][1])-(L[i][1]<L[j][1])
            s=(a>0)-(a<0)
            if s*b>0:c+=1
            elif s*b<0:d+=1
    return (c-d)/max(1,c+d)
random.seed(1)
for mk,L in sorted(SEC.items()):
    L.sort()
    t=tau(L)
    ctrl=[]
    for _ in range(200):
        ks=[x[1] for x in L]; random.shuffle(ks); ctrl.append(tau([(x[0],k,'') for x,k in zip(L,ks)]))
    first=''.join(sorted(set(x[1][0] for x in L if x[1])))
    print(repr(mk),len(L),'tau=%.2f ctrlmax=%.2f'%(t,max(ctrl)),'letters:',first)
    if len(sys.argv)>2: print('   ',' '.join('%d=%s'%(x[0],x[2]) for x in L))
