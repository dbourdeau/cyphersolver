# mesures159d.py compter | mesurer | contexte ; pieces-tout.tsv = nom <tab> pages (093G ...), ecrit et hache avant les copies
import subprocess, sys, random; sys.path.insert(0,'outils')
PC=[l.split('\t') for l in open('pieces-tout.tsv',encoding='utf-8').read().splitlines() if l and l[0]!='#']
PC=[(a,[f'W159_{q}{m}' for q in b.split() for m in ('','m')]) for a,b in PC]; PY=[sys.executable,'-B']; mode=sys.argv[1]
def compte(p):
    r=subprocess.run(PY+['outils/compter_jonctions.py','corpus/cle-S.tsv']+p,capture_output=True,text=True)
    print(r.stdout,r.stderr[-800:]); return [x.split() for x in r.stdout.split(';') if len(x.split())==3]
def mesure(nom,p,mini):
    for co in ('corpus/corpus-de-pg55171.txt','corpus/corpus-fr.txt'):
        for cl in ('corpus/cle-S.tsv','corpus/cle-T.tsv'):
            r=subprocess.run(PY+['outils/mesurer.py',co,str(mini),cl]+p,capture_output=True,text=True)
            for l in (r.stdout+r.stderr[-800:]).splitlines(): print(nom,l,flush=True)
if mode=='compter':
    for n,p in PC: print('==',n); compte(p)
elif mode=='mesurer':
    M1=[]
    for q in compte([x for _,p in PC for x in p]):
        M1.append(q[0])
        if int(q[2])>=100: break
    print('M1 pages',M1); mesure('M1',M1,100)
    for n,p in PC: mesure(n,p,40)
else:
    # mesure 3 : jonctions qui touchent une des 15 valeurs ; 200 temoins (graine 1) : ces nombres recoivent des valeurs tirees de S, le reste de la cle ne bouge pas
    sys.argv=['x','corpus/corpus-de-pg55171.txt','corpus/cle-SC.tsv']
    import mesure137 as M, lire as L, glob
    from geler_cle159d_liste import C
    A,B=[{k:v for f in sorted(glob.glob(f'copies/*-{z}.txt')) for k,v in L.lire(f).items()} for z in 'ab']; S=[]
    for _,p in PC:
        for q in p: S.append(['#' if x=='#' or y=='#' else L.commun(x,y) for x,y in L.aligner(A.get(q,[]),B.get(q,[]))])
    occ={c:sum(s.count(c) for s in S) for c in C}; print('M3 places par nombre',occ)
    J=[(u,v) for u,v in M.paires(S) if u in C or v in C]; reste=[M.cle[k] for k in sorted(M.cle,key=int) if k not in C]
    def bat(J,cs):
        s=M.score(J,M.cle); r=random.Random(1); n=0
        for _ in range(200):
            k=dict(M.cle); k.update(zip(cs,r.sample(reste,len(cs)))); n+=M.score(J,k)<s
        return s,n
    if J: s,n=bat(J,C); print('M3 jonctions',len(J),'score',round(s,3),'temoins battus',n,'/200','NON MESURE (moins de 10 jonctions)' if len(J)<10 else 'REUSSITE' if n>=190 else 'ECHEC')
    else: print('M3 aucune jonction')
    for c in C:
        Q=[p for p in J if c in p]
        if Q: s,n=bat(Q,[c]); print('  info',c,M.cle[c],len(Q),'jonctions, battus',n,'/200')
