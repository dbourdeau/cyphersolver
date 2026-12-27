# mesures161.py 160|161 compter|mesurer|gloses ; pieces lues dans outils/pieces-<volume>.tsv (nom <tab> langue de|fr <tab> pages), ecrit et hache avec l'addendum
import subprocess,sys,glob,random
sys.path.insert(0,'outils'); V,quoi=sys.argv[1:3]
PIECES=[(r[0],r[1],[q for p in r[2].split() for q in (f'W{V}_{p}',f'W{V}_{p}m')]) for r in (l.rstrip('\n').split('\t') for l in open(f'outils/pieces-{V}.tsv',encoding='utf-8') if l.strip() and l[0]!='#')]
PY=[sys.executable,'-B']; CO={'de':'corpus/corpus-de-pg55171.txt','fr':'corpus/corpus-fr.txt'}
def compte(p):
    r=subprocess.run(PY+['outils/compter_jonctions.py','corpus/cle-S.tsv']+p,capture_output=True,text=True)
    print(r.stdout,r.stderr[-800:]); return [x.split() for x in r.stdout.split(';') if len(x.split())==3]
def mesure(nom,la,p,mini):
    for co in (CO[la],CO['fr' if la=='de' else 'de']):
        for cl in ('corpus/cle-S.tsv','corpus/cle-T.tsv'):
            r=subprocess.run(PY+['outils/mesurer.py',co,str(mini),cl]+p,capture_output=True,text=True)
            for l in (r.stdout+r.stderr[-800:]).splitlines(): print(nom,l,flush=True)
if quoi=='compter':
    for n,la,p in PIECES: print('==',n,la); compte(p)
elif quoi=='mesurer':
    M1=[];L0=PIECES[0][1]
    for q in compte([x for _,la,p in PIECES if la==L0 for x in p]):
        M1.append(q[0])
        if int(q[2])>=100: break
    print('M1 pages',M1); mesure('M1',L0,M1,100)
    for n,la,p in PIECES: mesure(n,la,p,40)
else:
    # gloses concordantes des deux copies contre la cle ; une place compte si le nombre et la glose (normalisee) sont les memes dans les deux copies
    import lire as L
    K={r[0]:r[1:3] for r in (l.rstrip('\n').split('\t') for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:])}
    A,B=[{k:v for f in sorted(glob.glob(f'copies/*-{z}.txt')) for k,v in L.lire(f).items()} for z in 'ab']; P=[]
    for _,_,p in PIECES:
        for q in p:
            for x,y in L.aligner(A.get(q,[]),B.get(q,[])):
                n=L.commun(x,y)
                if n:
                    g,h=L.norm(x[1]),L.norm(y[1])
                    if g and g==h: P.append((q,n,g))
    val=lambda n:{L.norm(z) for z in K[n][0].split('/')}
    s=[x for x in P if x[1] in K and K[x[1]][1]!='D']; ks=sorted((k for k in K if K[k][1]!='D'),key=int)
    acc=sum(g in val(n) for _,n,g in s)/max(len(s),1); r=random.Random(1); T=[]
    for _ in range(200):
        v=ks[:]; r.shuffle(v); m=dict(zip(ks,v)); T.append(sum(g in val(m[n]) for _,n,g in s)/max(len(s),1))
    print('places glosees concordantes',len(P),'dans S',len(s),'accord',round(acc,3),'meilleur de 200',round(max(T),3),'REUSSITE' if len(s)>=60 and acc>=.8 and acc>=max(T)+.3 else 'non atteint')
    for q,n,g in P:
        if n not in K or g not in val(n): print(q,n,'cle',K.get(n),'glose',g)
        elif K[n][1]=='D': print(q,n,'classe D appuyee',K[n],'glose',g)
