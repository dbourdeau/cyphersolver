import random,sys,os,collections
d=os.path.dirname(os.path.abspath(__file__))
def load(f):
    o=[]
    for l in open(os.path.join(d,f)):
        if l[0]=='#' or not l.strip(): continue
        a=l.rstrip('\n').split('\t'); g=a[1].split('.'); p=a[2].replace('v','u').replace('j','i').replace('y','i')
        assert len(g)==len(p),(a,len(g),len(p)); o.append((g,p))
    return o
c=collections.defaultdict(collections.Counter)
for g,p in load('spelled59.tsv'):
    for x,y in zip(g,p): c[x][y]+=1
K={x:v.most_common(1)[0][0] for x,v in c.items()}
print('inconsistent in n.59:',{x:dict(v) for x,v in c.items() if len(v)>1})
T=load('spelled60.tsv'); pairs=[(x,y) for g,p in T for x,y in zip(g,p)]
def sc(K): 
    z=[(x,y) for x,y in pairs if x in K]; return sum(K[x]==y for x,y in z)/len(z)
cov=[x in K for x,_ in pairs]; ks=list(K); r=random.Random(1620); w=[]
for _ in range(200):
    v=[K[k] for k in ks]; r.shuffle(v); w.append(sc(dict(zip(ks,v))))
print('table',len(K),'signs',len(pairs),'covered',sum(cov),'accord %.4f'%sc(K),'best control %.4f mean %.4f'%(max(w),sum(w)/200))
print('misses',[(x,K[x],y) for x,y in pairs if x in K and K[x]!=y])
a=collections.defaultdict(collections.Counter)
for f in('spelled59.tsv','spelled60.tsv'):
    for g,p in load(f):
        for x,y in zip(g,p): a[y][int(x)]+=1
for y in sorted(a): print(y,dict(sorted(a[y].items())))
