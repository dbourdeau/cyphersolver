import sys,re;sys.path.insert(0,'outils')
import mesure2 as q
r=q.refB(); F={y:f'lecteurs/{y}/copie_{y}.tsv' for y in ('y1','y2','y3')}
for y in ('y1','y2'):
    K,_=q.cle(F[y]);d,a,mx,mo=q.mesure(q.jetons(q.lire(F[y],'B')),K,r,200);print(y,'B',round(a,4),'temoin(200)',round(mx,4),'c=',K['c'])
K,_=q.cle(F['y3']); P=q.m.rd(q.T+'clair_C_principal.tsv'); s=' '.join(P[k] for k in sorted(P))
s=re.sub(r'(?i)\bueln?\W*(groot|gro|gr)\W*achtb',' ',s);s=re.sub(r'\buw (groot|gro) achtb',' ',s)
d,a,mx,mo=q.mesure(q.jetons(q.lire(F['y3'],'C')),K,q.norm(s),200);print('y3 C interligne',round(a,4),'temoin(200)',round(mx,4),'long',len(d),len(q.norm(s)))
