# usage : gloses.py copieA copieB cle.tsv prefixe
import sys,os,re,random,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
def P(f,p):
    o=[]
    for l in open(f,encoding='utf-8'):
        if l.startswith(p):
            t=re.sub(r'\{[^}]*\}|\[barre:[^\]]*\]',' ',l.split(':',1)[1])
            for x in t.split():
                n,_,g=x.partition('='); n=re.sub(r'[^0-9w]','',n).replace('w','8')
                if n: o.append((n,norm(g) if '?' not in g else ''))
    return o
a,b=P(sys.argv[1],sys.argv[4]),P(sys.argv[2],sys.argv[4]); k=cle(sys.argv[3],borne=730)
m=difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False)
pl=[(a[i+q],b[j+q]) for i,j,n in m.get_matching_blocks() for q in range(n)]
g=[(int(x[0]),x[1]) for x,y in pl if x[1] and x[1]==y[1] and int(x[0]) in k]
ok=sum(k[n]==v for n,v in g); ks=sorted(k); r=random.Random(1); T=[]
for _ in range(200):
    v=[k[x] for x in ks]; r.shuffle(v); d=dict(zip(ks,v)); T.append(sum(d[n]==w for n,w in g))
print('nombres',len(a),len(b),'communs',len(pl),'; places retenues',len(g),'; accord',ok,'; meilleur temoin',max(T),'; ecarts',[(n,w,k[n]) for n,w in g if k[n]!=w])
print('NON CONCLUANT' if len(g)<30 else 'REUSSITE' if ok/len(g)>=.8 and ok/len(g)>=max(T)/len(g)+.3 else 'ECHEC')
