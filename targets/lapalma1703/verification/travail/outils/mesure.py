import sys,re,json,random,importlib.util
sp=importlib.util.spec_from_file_location('cle','outils/cle.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
K=json.load(open('cle_gelee.json'))['cle']
def norm(s):
    s=s.lower().replace('uedga',' ').replace('ck','k').replace('ij','i')
    s=re.sub(r'[^a-z]','',re.sub(r'\d+',' ',s)); return s.replace('y','i').replace('j','i').replace('v','u')
FORM={'gvs','plt','%3dez','%3d'}
def jetons(C): return [w for k in sorted(C) for w in m.chif(C[k]) if w not in FORM]
def dec(W,K): return norm(''.join(K.get(x,'#') if x in K else '?' for w in W for x in w).replace('?','x').replace('#','x'))
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def accord(a,b): return 1-lev(a,b)/max(len(a),len(b))
def mesure(C,ref,n=2000):
    W=jetons(C); d=dec(W,K); a=accord(d,ref); s=sorted(K); r=random.Random(1703); T=[]
    for _ in range(n):
        v=[K[x] for x in s]; r.shuffle(v); T.append(accord(dec(W,dict(zip(s,v))),ref))
    return d,a,max(T),sum(T)/n
