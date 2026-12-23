import re,random,itertools
K=dict(l.rstrip('\n').split('\t') for l in open('key_build.tsv').read().splitlines()[1:])
R={}
for l in open('../runs.tsv').read().splitlines()[1:]:
    a=(l+'\t\t').split('\t'); R[a[0].rstrip('~')]=(a[2],a[3])
def units(s):
    s=s.replace('?','')
    t=[x for x in s.split() if x!='~']; t=[{'e=':'e','e=_':'e','d_':'d','E3_':'E3'}.get(x,x) for x in t]
    j=' '+' '.join(t)+' '
    for n in (' t o r t a r . ',' t a r . ',' t o r . ',' d e l . ',' g e l . ',' d d e l . '):
        j=j.replace(n,' ')
    t=j.split(); o=[]; i=0
    while i<len(t):
        if t[i]+(t[i+1] if i+1<len(t) else '') in ('gl','ap','my','mp'): o.append(t[i]+t[i+1]); i+=2
        else:
            if t[i]!='.': o.append(t[i])
            i+=1
    return o
def nz(s):
    s=re.sub('[^a-z]','',s.lower().replace('à','a').replace('è','e').replace('v','u')); return ''.join(k for k,_ in itertools.groupby(s))
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
H=[(['1r:16'],'Ferrara'),(['1v:03'],'Ferrara'),(['1v:06'],"Il voler dell Impre"),(['1v:07'],'Salviati è inclinato a Francia'),(['1v:08b','1v:09a','1v:09b'],'La tardezza del scrivere a S Mta')]
def sc(K):
    d=n=0
    for r,g in H:
        s=nz(''.join(K.get(u,'') for x in r for u in units(R[x][0]))); g=nz(g); d+=lev(s,g); n+=max(len(s),len(g))
    return 1-d/n
if __name__=='__main__':
    s=sc(K); r=random.Random(1549); w=[]; ks=list(K)
    for _ in range(200):
        v=[K[k] for k in ks]; r.shuffle(v); w.append(sc(dict(zip(ks,v))))
    m=s-max(w); print('agreement %.4f best of 200 %.4f mean %.4f margin %.4f'%(s,max(w),sum(w)/200,m),'VALIDEE' if s>=.85 and m>=.3 else 'PARTIELLE' if m>=.3 else 'ECHEC')
    for x in R: print(x,' '.join(K.get(u,'['+u+']') for u in units(R[x][0])),'|',R[x][1])
