# seconde passe. usage : mesure2.py copie.tsv  (cle tiree de A, essai sur B) ; memes normalisation, reference et temoins que mesure.py
import sys,re,json,random,importlib.util,os
T=os.environ.get('TRAVAIL','../travail/'); N=os.environ.get('N1','../lecteurs/n1/')
def mod(n,f):
    s=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=mod('cle',T+'outils/cle.py')
norm=None
exec(re.search(r'(?s)def norm.*?\n(?=FORM)',open(T+'outils/mesure.py').read()).group(0))
exec(re.search(r'(?s)def lev.*?\n(?=def mesure)',open(T+'outils/mesure.py').read()).group(0))
FORM=re.compile(r'^(g[vq]s|plt|%3d(ez?)?)$')
def lire(f,l): return {k:v.replace('"','').replace('”','') for k,v in m.rd(f).items() if k[0]==l}
def jetons(C): return [w for k in sorted(C) for w in m.chif(C[k]) if not FORM.match(w)]
def dec(W,K): return norm(''.join(K.get(x,'x') for w in W for x in w))
def cle(f,garde=None):
    A=lire(f,'A'); Nb,_=m.apprend(A,m.rd(T+'clair_A_principal.tsv'))
    return {x:v.most_common(1)[0][0] for x,v in Nb.items() if sum(v.values())>0},Nb
def refB():
    z=open(N+'zeelande_n1.txt').read(); t=z[z.index('Also den'):]; t=t[:t.index('en blyve')+8]; return norm(re.sub(r'(?m)^## .*$','',t))
def mesure(W,K,ref,n):
    d=dec(W,K);a=accord(d,ref);s=sorted(K);r=random.Random(1703);t=[]
    for _ in range(n):
        v=[K[x] for x in s];r.shuffle(v);t.append(accord(dec(W,dict(zip(s,v))),ref))
    return d,a,(max(t) if t else None),(sum(t)/n if t else None)
if __name__=='__main__':
    f=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else 2000
    K,Nb=cle(f);r=refB();d,a,mx,mo=mesure(jetons(lire(f,'B')),K,r,n)
    print('cle',json.dumps(K,sort_keys=True));print('B accord',round(a,4),'meilleur temoin',mx and round(mx,4),'moyen',mo and round(mo,4),'long',len(d),len(r));print(d);print(r)
