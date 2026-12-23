import re,random
K=dict(l.split('\t') for l in open('key_l1-4.tsv').read().splitlines()[1:])
P=[l.split('\t') for l in open('c192_l5-13.txt').read().splitlines()]
nz=lambda s:re.sub('[^a-z]','',s.lower().replace('v','u'))
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def sc(K):
    d=n=0
    for a,b in P:
        s=nz(''.join(K.get(x,'') for x in a.split())); b=nz(b); d+=lev(s,b); n+=max(len(s),len(b))
    return 1-d/n
s=sc(K); r=random.Random(1550); w=[]
for _ in range(200):
    v=list(K.values()); r.shuffle(v); w.append(sc(dict(zip(K,v))))
t=[x for a,_ in P for x in a.split()]
print('groups',len(t),'covered',sum(x in K for x in t),'agreement %.4f best of 200 %.4f mean %.4f'%(s,max(w),sum(w)/200),'PASS' if s>=.85 and s>=max(w)+.3 else 'FAIL')
for a,b in P: print(' '.join(K.get(x,'['+x+']') for x in a.split()),'|',b)
