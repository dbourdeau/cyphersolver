# mesurer.py DOSSIER : mesure unique de PROTOCOLE.md (regle de moermann1726c, formes fixees d'avance)
import sys,os,re,random,importlib.util
from collections import Counter,defaultdict
D=sys.argv[1]; sp=importlib.util.spec_from_file_location('l',D+'/outils/lire159g.py'); L=importlib.util.module_from_spec(sp); sp.loader.exec_module(L); norm=L.norm
F=defaultdict(list)
Z='''425 elector electeur churfurst ; 428 kurprinz churprinz prielect ; 456 colln collen cologne ; 521 eugeni eugene ; 523 engelland angleterre ; 561 frankreich france ; 601 graf comte ; 625 herzog duc ; 627 hof cour ; 632 heurat mariage ; 672 sae ; 673 sa ; 670 smi ; 715 kaiser empereur ; 725 konig roi ; 727 krieg guerre ; 766 lothringen lorraine ; 783 minister ministre ; 800 monsieur mr mons monsr ; 830 negotiation ; 857 grandchambellan grachamb ; 880 pottschafter ambassad ; 888 preussen prusse ; 1030 saintsaphorin stsapho ; 1061 spanien espagne ; 1082 sinzendorff ; 1152 unertl ; 1173 wienn uienne ; 785 ministere ; 886 pologne polen ; 885 pfaltz palatin ; 1060 sachsen saxe ; 400 bayern baviere ; 355 aber mais ; 622 hoffnung esperance'''
V=open(D+'/PROTOCOLE.md',encoding='utf-8').read(); V=V[V.index('72 s ; 102'):V.index('\n\n## Décision')]
for z in (Z+' ; '+V).split(';'): w=z.split(); F[w[0]]+=[norm(x) for x in w[1:]]
VIS=set('72 102 157 250 356 415 553 562 587 610 760 1021 1166 381 386 405 462 563 608 653 678 680 772 787 827 828 1065 4 9'.split())
K={};G={}
for l in open(D+'/key-torring1726-gelee.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=sorted({norm(x) for x in r[1].split('/')}|set(F.get(r[0],[]))); G[r[0]]=r[2].split()[-1]
S={n:v for n,v in K.items() if G[n] in 'AB' and n not in VIS}
juste=lambda g,V:any(g==v or min(len(g),len(v))>=3 and (g.startswith(v) or v.startswith(g)) for v in V)
x,y=L.lire(D+'/copies/a.txt'),L.lire(D+'/copies/b.txt'); P=[];seul=[];nb=0;com=0
for p in sorted(set(x)|set(y)):
    for a,b in L.aligner(x.get(p,[]),y.get(p,[])):
        n=L.commun(a,b)
        if not n:
            if any(q not in(None,'#') and q[0]&VIS for q in(a,b)): print('nombre vise, discordant',p,a,b)
            continue
        com+=1; g,h=norm(a[1]),norm(b[1])
        if g and g==h: P.append((n,g,p[5:]))
        else: seul.append((n,a[1],b[1],p[5:]))
Q=[q for q in P if q[0] in S]; ks=sorted(S,key=int); f=lambda W:sum(juste(g,W[n]) for n,g,_ in Q); R=f(S); r=random.Random(1);T=[]
for _ in range(200): v=[S[k] for k in ks]; r.shuffle(v); T.append(f(dict(zip(ks,v))))
q=len(Q); print('nombres communs',com,'gloses concordantes',len(P)); print('controle',R,'/',q,int(1000*R/q)/1000,'meilleur temoin',max(T),int(1000*max(T)/q)/1000,'REUSSITE' if q>=60 and R/q>=.8 and R/q>=max(T)/q+.3 else 'ECHEC')
print('ecarts',Counter((n,g,'/'.join(S[n])) for n,g,_ in Q if not juste(g,S[n])).most_common(40))
print('== nombres vises'); F2={k:v for k,v in F.items()}
for n,g,p in P:
    if n in VIS: print(n,g,p,'ok' if juste(g,F2.get(n,[])+K.get(n,[])) else 'autre')
for s in seul:
    if s[0] in VIS: print('discordant ou sans glose',s)
