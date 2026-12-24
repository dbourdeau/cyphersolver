# apres2.py CLE_200 SORTIE : APRES LE SECOND TEST. Cle etendue d'apres le clair des vues 140 droite et 141 gauche (Wien 714).
import sys,re,collections
S='clear text of the time, Gesandtschaft Wien 714, images 140-141'
A="""330 éviter|608 prendre|426 quoi|453 dont|1211 reprocher|940 puisque|971 jamais|155 autre|779 raison|710 porter|739 l'Empire|1029 écrire|V476 Roi de Prusse|597 Prince|1180 paroît|630 avoir|956 vouloir|434 sa|569 faveur|334 même|166 c'|438 cela|191 ons|858 cri|318 justi|367 a|41 ci|174 f|420 présen|76 a|536 bout|275 ven|506 dit|106 vu|1077 dernier|761 renoncer|767 union|84 e|21 persuad|362 s"""
B="887 é|825 car|138 al|72 légu|1186 conclu|663 m|927 protes|856 tant|1092 ob|886 tien|331 ma|1274 jo|715 marg|561 gra|69 vi|201 Fran|2 co"
# valeur changee : numero -> (note, valeur, raison)
C={'800':('A','i','a-bout-i-roit, pos-it-i-ves, propos-i-tions'),'1215':('A','tion','con-ven-tion, propos-i-tion-s twice'),'883':('A','propos','propos-i-tion-s, once with i in clear'),
   '847':('B','sit','po-sit-i-ves; division of the word not certain'),'878':('B','tes','suites twice; division of the word not certain'),
   '376':('A','eu','eu; yeux in the P.S. before 11 December is from context'),'1149':('A','engager','engager')}
UP={'1063':'ef-fi-ca-ce, sacri-fi-ce, justi-fi-er','1188':'ef-fi-ca-ce, 1063 being fi','237':'ef-fi-ca-ce, 1063 being fi','1008':'a-vons, pou-vons','819':'pou-vons, 1008 being vons','526':'con-ven-tion, quel-con-que','1200':'avec','Q372':'France'}
AL={'632':'faite','488':'celle','1231':'su','376':'eux','1149':'engagemens','847':'-','1178':'tée','761':'-'}
E={r[0]:r for r in (l.rstrip('\n').split('\t') for l in open(sys.argv[1])) if len(r)>5 and r[1] in('A','B','C')};n0=len(E)
occ=collections.Counter(p for l in open('unites.tsv') if not l.rstrip().endswith('clair') for p in l.split('\t')[1].split('-'))
for g,t in(('A',A),('B',B)):
    for x in t.split('|'):
        n,v=x.split(' ',1);assert n not in E and occ[n],n
        E[n]=[n,g,v,S+('; division of the word not certain' if g=='B' else ''),str(occ[n]),'-']
ch=[]
for n,(g,v,w) in C.items(): ch.append(f'{n} {E[n][2]} ({E[n][1]}) -> {v} ({g})');E[n][1:4]=[g,v,f'{S}: {w}']
for n,w in UP.items(): assert E[n][1] in'BC',n;E[n][1]='A';E[n][3]=E[n][3].split('; division')[0]+f'; {S}: {w}'
for n,v in AL.items(): E[n][5]=v
m=[n for n in occ if n not in E and re.search(r'\d',n)];assert not m,m
w=open(sys.argv[2],'x')
w.write('''# Munich to Ritter (Vienna), 1778, BayHStA Gesandtschaft Wien 713 and 714. Checked twice on pages kept out of the key, each with its clear text of the time (Wien 714): 138 values on images 127-128, 67 of 75 places right (0.893; shuffled keys at most 0.333); 200 values on images 138-139, 85 of 93 (0.914; at most 0.194). The values resting on images 140-141 were added after these tests.
# A = written above the number at the time, or given by a clear text of the time, or found from context by two solvers blind to each other and fitting two places or more; B = a clear text gives the word but not how it is divided, or context, one place; C = disputed, or one solver only.
# occurrences: in the pieces of Wien 713; for values resting only on Wien 714, in the piece they come from.
# The keys as they were before each test: verification/suite-w714b/cle-138.tsv and verification/suite-w714c/cle-200.tsv.
number\tgrade\tvalue\tbasis\toccurrences\tother_reading
''')
for n in sorted(E,key=lambda n:(n[0].isalpha(),int(n) if n.isdigit() else 0,n)): w.write('\t'.join(E[n])+'\n')
print('APRES LE SECOND TEST. Valeurs avant',n0,'; ajoutees',len(E)-n0,'(A',len(A.split('|')),', B',len(B.split('|')),') ; relevees a A',', '.join(UP))
print('Changees',len(ch),':','; '.join(ch));print('Grades',dict(collections.Counter(r[1] for r in E.values())),'total',len(E))
