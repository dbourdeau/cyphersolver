import sys,re,random,unicodedata,csv
def norm(s):
    s=unicodedata.normalize('NFD',s.lower());return re.sub(r'[^a-z0-9]','',''.join(c for c in s if not unicodedata.combining(c)))
def load(f):
    T='';occ=[]
    for l in open(f):
        if l[0]=='P':a=len(T);T+=norm(l[2:]);b=len(T)
        elif l[0]=='C':
            g=l[2:].split()
            for i,x in enumerate(g):occ.append((x,a+(b-a)*(i+.5)/len(g)))
    return T,occ
key={r['group']:(r['grade'],r['value'].split('|')) for r in csv.DictReader(open('data/key.tsv'),delimiter='\t')}
def score(T,occ,K,tol=60):
    # DP : best[p] = max caracteres places, texte consomme jusqu'a p
    M=len(T);best=[0]*(M+1);tot=0
    for g,x in occ:
        if g not in K:continue
        vs=K[g];tot+=sum(map(len,vs))/len(vs)
        nb=best[:]
        for v in vs:
            p=T.find(v,max(0,int(x-tol)))
            while p!=-1 and p<=x+tol:
                c=best[p]+len(v)
                if c>nb[p+len(v)]:nb[p+len(v)]=c
                p=T.find(v,p+1)
        for i in range(1,M+1):
            if nb[i]<nb[i-1]:nb[i]=nb[i-1]
        best=nb
    return best[M]/tot if tot else 0
if __name__=='__main__':
    T,occ=load(sys.argv[1]);tol=int(sys.argv[2]) if len(sys.argv)>2 else 60
    nn=[o for o in occ if key.get(o[0],('',))[0]!='N']
    for name,gr in (('A','A'),('A+B','AB')):
        K={g:v for g,(q,v) in key.items() if q in gr and q!='N'}
        cov=sum(g in K for g,_ in nn);s=score(T,nn,K,tol)
        rnd=random.Random(777);ks=sorted(K);w=[]
        for _ in range(200):
            vs=[K[k] for k in ks];rnd.shuffle(vs);w.append(score(T,nn,dict(zip(ks,vs)),tol))
        K3={g:v for g,v in K.items() if len(v[0])>=3}
        print(f'{name}: couverts {cov}/{len(nn)}  score {s:.3f}  temoins max {max(w):.3f} moy {sum(w)/200:.3f}  | >=3 lettres: {sum(g in K3 for g,_ in nn)} occ, {score(T,nn,K3,tol):.3f}')
