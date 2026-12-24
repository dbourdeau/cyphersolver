"""Mesure unique, regle de cetto1799 : groupes lus pareil dans D1 et D2, grade A ; valeur trouvee dans l'ordre dans le clair de C1, meme ligne plus ou moins une."""
import re,sys,os,random,difflib
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);C=os.path.join(D,'..','copies','')
from cetto_apprendre import norm
from lire import nombres
K={}
for l in list(open(D+'/../cle.tsv'))[1:]:
    p=l.rstrip('\n').split('\t');K[p[0]]=(p[1],p[2])
A={g:v for g,(q,v) in K.items() if q=='A' and v!='(nul)'}
T={};pg=None
for l in open(C+'C1-clair.txt',encoding='utf8'):
    l=l.strip()
    if not l or l[0]=='#': continue
    if l[0]=='@': pg=l[1:];T[pg]=[];continue
    l=re.sub(r'\[barre[^\]]*\]','',l);l=re.sub(r'\[au-dessus:([^\]]*)\]',r'\1',l)
    T[pg].append('' if l=='-' else re.sub('[^a-z0-9]','',norm(l)))
N={}
for k in 1,2:
    for p,g in nombres(C+f'D{k}-nombres.txt'): N.setdefault(p,{}).setdefault(k,[]).append([x for x,_ in g])
lignes=[];tot=0
for p in T:
    a,b=N[p][1],N[p][2];assert len(a)==len(b)==len(T[p]),(p,len(a),len(b),len(T[p]))
    for x,y,t in zip(a,b,T[p]):
        tot+=len(x);c=[]
        for i,j,n in difflib.SequenceMatcher(None,x,y,autojunk=False).get_matching_blocks(): c+=[g for g in x[i:i+n] if g]
        lignes.append((p,c,t))
off=[0]
for _,_,t in lignes: off.append(off[-1]+len(t))
X=''.join(t for *_,t in lignes)
def score(key,ml=1):
    ptr=ok=n=0;D=[]
    for i,(p,r,_) in enumerate(lignes):
        lo=off[max(0,i-1)];hi=off[min(len(lignes),i+2)]
        for g in r:
            if g not in key or len(key[g])<ml: continue
            n+=1;j=X.find(key[g],max(ptr,lo),hi)
            if j>=0: ok+=1;ptr=j+len(key[g])
            else: D.append((p,g,key[g]))
    return ok/n if n else 0,ok,n,D
al=[g for _,r,_ in lignes for g in r]
print('groupes',tot,'concordants',len(al),'grade A',sum(g in A for g in al),'dans la cle',sum(g in K for g in al))
for ml in 1,3:
    s=score(A,ml);R=random.Random(1811);gs=sorted(A);v=[A[g] for g in gs];P=[]
    for _ in range(200): R.shuffle(v);P.append(score(dict(zip(gs,v)),ml)[0])
    print('longueur mini',ml,'score %.3f (%d/%d)'%s[:3],'temoins max %.3f moyenne %.3f'%(max(P),sum(P)/200),'<- REGLE' if ml==1 else '(sans critere)')
    if ml==1: print('REUSSITE' if s[0]>=.8 and s[0]-max(P)>=.3 and s[2]>=60 else 'ECHEC')
    print(' echecs',s[3])
