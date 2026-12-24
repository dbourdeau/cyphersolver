"""Cle faite APRES le test, sur toutes les pages dechiffrees : A1-A4 et pages tenues a l'ecart (groupes D1 = D2, clair C1). Non testee."""
import re,os,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);C=D+'/../copies/'
import cetto_apprendre as A
from lire import paires,nombres
import difflib
if __name__=='__main__':
    P=[]
    for k in 1,2,3,4:P+=[(p,re.findall('[a-z0-9]+',A.norm(c)),[x for x,_ in g if x]) for p,c,g in paires(C+f'A{k}-paires.txt')]
    T=[];pg=None
    for l in open(C+'C1-clair.txt',encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#':continue
        if l[0]=='@':pg=l[1:];continue
        l=re.sub(r'\[barre[^\]]*\]','',l);l=re.sub(r'\[au-dessus:([^\]]*)\]',r' \1 ',l);T.append((pg,'' if l=='-' else l))
    N={1:{},2:{}}
    for k in 1,2:
        for p,g in nombres(C+f'D{k}-nombres.txt'):N[k].setdefault(p,[]).append([x for x,_ in g])
    i={}
    for p,t in T:
        k=i.get(p,0);i[p]=k+1;a,b=N[1][p][k],N[2][p][k];g=[]
        for u,v,n in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():g+=[x for x in a[u:u+n] if x]
        P.append((p,re.findall('[a-z0-9]+',A.norm(t)),g))
    P.sort(key=lambda p:p[0][:3]+{'S':'0','L':'1','R':'2'}[p[0][3]])
    B=[80,129,159,175,179,191];docs={}
    for p,c,g in P:docs.setdefault([b for b in B if int(p[:3])<=b][0],[]).append(('@'+p,c,[(x,False) for x in g]))
    R,K=A.train(list(docs.values()));K=A.key(K)
    with open(D+'/../cle-toutes-pages.tsv','w') as f:
        f.write('groupe\tgrade\tvaleur\taccord\toccurrences\tautres\n')
        for g in sorted(K):
            q,s,k,n,c=K[g];f.write(f"{g}\t{q}\t{s or '(nul)'}\t{k}\t{n}\t{'; '.join(f'{a or chr(8709)}:{b}' for a,b in sorted(c.items(),key=lambda x:(-x[1],x[0])) if a!=s)}\n")
    print(len(K),sum(v[0]=='A' for v in K.values()),sum(len(r) for r in R))
