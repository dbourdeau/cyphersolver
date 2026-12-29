# Consensus des deux lectures. Ne lit PAS la cible. A = 1re lecture (v3 : groupes v1 pour 0725-028, v2 pour 0564-004 ; clair compare a la copie). B = 2e lecture gelee.
import csv,collections,re,os,sys
Y=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'   # targets/yanxishan/
O=os.path.join(os.path.abspath(sys.argv[1]),'')   # existing empty output folder
VAR={'関':'關','会':'會','脱':'脫','甯':'寧'}   # variantes graphiques seulement ; 意/竟, 来/耒, 侯/俟 restent differents
def norm(c):
    c=re.sub(r'\(biffé\)|\[|\]|,biffé','',c)
    return ''.join(VAR.get(x,x) for x in c)
def ok(a,b): return all(x==y or '?' in(x,y) for x,y in zip(a,b))
def fus(a,b): return ''.join(x if x!='?' else y for x,y in zip(a,b))
def com(a,b): return sum(x==y!='?' for x,y in zip(a,b))
def dec(a,b):  # memes chiffres, decales d'un rang (au moins 2 communs, aucun conflit)
    return any(ok(a,s) and com(a,s)>=2 for s in('?'+b[:3],b[1:]+'?'))
L={'jinmi':'今密','pingmi':'平密','beimi':'備密'}
R=[]
for f in('0725-028','0564-004'):
    B={(f'p{r[0]}.{r[1]}',r[2]):r for r in(l.rstrip('\n').split('\t') for l in open(Y+f'second-reading-frozen/TRANSCRIPTION-{f}.tsv',encoding='utf-8')) if r[0].isdigit()}
    for l in open(Y+f'single-reader-frozen/TRANSCRIPTION-{f}-v3.tsv',encoding='utf-8'):
        r=l.rstrip('\n').split('\t')
        if r[0][0]!='p' or r[4] not in L: continue
        b=B[r[0],r[1]]; a,g=r[2],b[3].replace('[en clair]','-')
        if g=='???': g='????'
        assert len(a)==len(g)==4,(r,b)
        mc=norm(r[3])==norm(b[4]); m='' if '?' in a+g and not ok(a,g) else ''
        if not ok(a,g): k='decale' if dec(a,g) else 'chiffre'
        elif not mc: k='clair'
        elif a==g and '?' not in a: k='N1'
        elif a==g: k='meme_partiel'
        else: k='N2'
        R.append(dict(piece=f,ligne=r[0],rang=r[1],couche=r[4],A=a,B=g,clair_A=r[3],clair_B=b[4],copie=r[5],memeclair=mc,classe=k,groupe=fus(a,g) if k in('N1','N2','meme_partiel') else '',communs=com(a,g)))
def ecr(n,cols,rows):
    with open(O+n,'x',encoding='utf-8') as h:
        h.write('\t'.join(cols)+'\n')
        for r in rows: h.write('\t'.join(str(x) for x in r)+'\n')
ecr('POSITIONS.tsv',['piece','ligne','rang','code','groupe_A','groupe_B','clair_A','clair_B','copie','classe','groupe_consensus','chiffres_communs'],
    [[r['piece'],r['ligne'],r['rang'],L[r['couche']],r['A'],r['B'],r['clair_A'],r['clair_B'],r['copie'],r['classe'],r['groupe'],r['communs']] for r in R])
def nat(r):
    n={'chiffre':'chiffre','decale':'rang décalé','clair':'clair'}[r['classe']]
    return n+(' + clair' if n!='clair' and not r['memeclair'] else '')
D=[r for r in R if r['classe'] in('chiffre','decale','clair')]
ecr('DESACCORDS.tsv',['groupe_A','groupe_B','clair_A','clair_B','piece','ligne','rang','code','nature'],
    [[r['A'],r['B'],r['clair_A'],r['clair_B'],r['piece'],r['ligne'],r['rang'],L[r['couche']],nat(r)] for r in D])
def paires(p):
    d=collections.defaultdict(list)
    for g,c in p: d[c].append(g)
    q=[(c,v[j],v[i]) for c,v in d.items() for i in range(len(v)) for j in range(i)]
    return sum(ok(a,b) for _,a,b in q),len(q),sorted({x for x in q if not ok(*x[1:])})
out=['# COMPTES (sortie de construire.py)','']
def o(*x): out.append(' '.join(str(y) for y in x))
TT={}
for lay,zh in L.items():
    X=[r for r in R if r['couche']==lay]; cl=collections.Counter(r['classe'] for r in X)
    E={}
    for r in X:
        if r['classe'] not in('N1','N2'): continue
        E.setdefault((r['groupe'],norm(r['clair_A'])),[]).append(r)
    rows=[]
    for (g,c),v in sorted(E.items()):
        n=1 if any(r['classe']=='N1' for r in v) else 2
        rows.append((g,c,n,'lu' if '?' not in g else 'partiel',','.join(f"{r['ligne']}.{r['rang']}" for r in v),'; '.join(f"{r['A']}/{r['B']}" for r in v),max(r['communs'] for r in v),'/'.join(sorted({r['copie'] for r in v})),'' if n==1 else 'à confirmer'))
    ecr(f'TABLE-CONSENSUS-{lay}.tsv',['groupe','clair','niveau','certitude','occurrences','lectures_A/B','chiffres_communs','copie','statut'],rows)
    TT[lay]=rows
    n1=[r for r in rows if r[2]==1]; n2=[r for r in rows if r[2]==2]; n2c=[r for r in n2 if r[3]=='lu']
    o(f'## {zh} ({lay})'); o('positions',len(X),dict(cl),'dont desaccords avec clair different aussi:',sum(not r['memeclair'] for r in X if r['classe'] in('chiffre','decale')))
    o('niveau 1 : entrees',len(n1),'groupes distincts',len({r[0] for r in n1}),'caracteres distincts',len({r[1] for r in n1}))
    o('niveau 2 : entrees',len(n2),'dont completes',len(n2c),'(caracteres',len({r[1] for r in n2c}),') partielles',len(n2)-len(n2c),'dont 0 chiffre commun',sum(r[6]==0 for r in n2),'; completes avec <=2 chiffres communs',[(r[0],r[1],r[5]) for r in n2c if r[6]<=2])
    o('niveau 1+2 : caracteres distincts, complets',len({r[1] for r in n1+n2c}),'tous',len({r[1] for r in rows}))
    V={(r['groupe'],r['clair']) for r in csv.DictReader(open(Y+f'single-reader-frozen/TABLE-{lay}-v3.tsv',encoding='utf-8'),delimiter='\t') if r['certitude']=='lu'}
    conf,contra,nv=[],[],[]
    for g,c in sorted(V):
        z=[r for r in X if r['A']==g and r['clair_A']==c]; assert z,(g,c)
        ks={r['classe'] for r in z}
        (conf if 'N1' in ks else contra if ks&{'chiffre','decale','clair'} else nv).append((g,c,[(r['B'],r['clair_B'],r['classe']) for r in z]))
    assert {(g,norm(c)) for g,c,_ in conf}=={(r[0],r[1]) for r in n1}
    o('v3 completes',len(V),'confirmees',len(conf),'contredites',len(contra),'non verifiables',len(nv))
    o('  contredites:',contra); o('  non verifiables:',nv); o('  confirmees mais lues autrement ailleurs:',[x for x in conf if {k for *_,k in x[2]}&{'chiffre','decale','clair'}])
    G1={r[0] for r in n1}; G12=G1|{r[0] for r in n2c}; GV={g for g,_ in V}
    o('groupes v3 absents du niveau 1:',len(GV-G1),'; absents du niveau 1+2 complet:',len(GV-G12),sorted(GV-G12),'; groupes complets niveau 2 absents de v3:',len(G12-GV))
    for nom,K in(('niveau 1',('N1',)),('niveau 1+2',('N1','N2'))):
        Q=[(r['groupe'],norm(r['clair_A'])) for r in X if r['classe'] in K and r['groupe'].count('?')<=2]
        a,n,inc=paires(Q); m=collections.defaultdict(set)
        for g,c in Q:
            if '?' not in g: m[g].add(c)
        rep=collections.Counter(q for q in Q if '?' not in q[0])
        o('repetitions',nom,': paires compatibles',a,'/',n,'conflits',inc,'| un groupe, deux caracteres',{g:s for g,s in m.items() if len(s)>1},'| repetitions completes',{k:v for k,v in rep.items() if v>1})
        S=[x for x in Q]; o('  groupes compatibles, caracteres differents (? admis):',sorted({(S[j],S[i]) for i in range(len(S)) for j in range(i) if S[i][1]!=S[j][1] and ok(S[i][0],S[j][0])}))
    o('')
o('desaccords',len(D),collections.Counter((L[r['couche']],nat(r)) for r in D))
allg={k:{r[0] for r in v if r[3]=='lu'} for k,v in TT.items()}
o('groupes complets communs entre codes:',{(a,b):sorted(allg[a]&allg[b]) for a in allg for b in allg if a<b})
# dossiers d'entree pour mesure.py (noms de fichiers attendus par le script d'origine)
import os
for d,K in(('mesure-n1',(1,)),('mesure-n1n2',(1,2))):
    os.mkdir(O+d)
    for lay in L: ecr(f'{d}/TABLE-{lay}.tsv',['groupe','clair','certitude','niveau'],[(r[0],r[1],r[3],r[2]) for r in TT[lay] if r[2] in K])
    for f in('0725-028','0564-004'):
        with open(O+f'{d}/TRANSCRIPTION-{f}.tsv','x',encoding='utf-8') as h:
            h.write('# positions du consensus, '+d+'\n')
            for r in R:
                if r['piece']==f and r['classe'] in(('N1',) if K==(1,) else ('N1','N2')): h.write('\t'.join([r['ligne'],r['rang'],r['groupe'],norm(r['clair_A']),r['couche']])+'\n')
    for n in('CIBLE-0478-062-groupes.txt',):
        with open(O+f'{d}/{n}','xb') as h: h.write(open(Y+'criterion-frozen/'+n,'rb').read())
with open(O+'COMPTES-brut.txt','x',encoding='utf-8') as h: h.write('\n'.join(out)+'\n')
print('\n'.join(out))
