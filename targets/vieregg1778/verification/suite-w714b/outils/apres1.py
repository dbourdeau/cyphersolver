# apres1.py CLE_138 SORTIE : APRES LE TEST. Cle etendue d'apres le clair des vues 128 droite et 129 gauche (Wien 714).
import sys,re,collections
S='clear text of the time, Gesandtschaft Wien 714, images 128-129'
A="""910 l'|1018 embarras|692 Cour|200 être|1255 car|171 comme|1100 nt|610 donner|11 assurance|622 concours|1109 us|564 déclaration|432 égard|932 exposer|1035 ennemi|V470 l'armée Impériale|411 il|154 est|1266 fort|616 jetté|348 qu'en|1088 pareil|195 démarche|1113 part|38 é|989 ement|1053 possible|466 tendre|447 s'|372 agi|361 oit|1167 lettre|S97 l'Electeur|57 reçu|169 situation|26 ajouter|P313 Prince de Kaunitz|1032 vous|939 expliqués|M294 Baron de Groschlag|147 dire|1098 toi"""
B="861 mé|554 dioc|819 pou|1008 vons|723 po|847 si|800 ti|883 proposi|1215 on|1188 ef|1063 fi|237 ca|465 favor|45 able|965 sui|878 te|33 per|619 met|364 cl|1106 air"
N={'P313':'; the letter may be L','M294':'; "Quant M294" = Quant au Baron de Groschlag'}
UP={'1209':'confirmed alone','139':'confirmed in entraîneroit','866':'922 confirmed in écarter','922':'confirmed in écarter'}
AL={'266':'craindre','923':'aux','590':'s','967':'Palatin','771':'trai'}
E={r[0]:r for r in (l.rstrip('\n').split('\t') for l in open(sys.argv[1])) if len(r)>5 and r[1] in('A','B','C')};n0=len(E)
occ=collections.Counter(p for l in open('unites.tsv') if not l.rstrip().endswith('clair') for p in l.split('\t')[1].split('-'));occ['P313']=occ.pop('313')
for g,t in(('A',A),('B',B)):
    for x in t.split('|'):
        n,v=x.split(' ',1);assert n not in E and occ[n],n
        E[n]=[n,g,v,S+N.get(n,'')+('; division of the word not certain' if g=='B' else ''),str(occ[n]),'-']
for n,w in UP.items(): assert E[n][1]=='B';E[n][1]='A';E[n][3]=E[n][3].split('; division')[0]+f'; {S}: {w}'
for n,v in AL.items(): assert E[n][5]=='-',n;E[n][5]=v
manque=[n for n in occ if n not in E and re.search(r'\d',n)];assert not manque,manque
w=open(sys.argv[2],'x')
w.write('''# Munich to Ritter (Vienna), 1778, BayHStA Gesandtschaft Wien 713 and 714. The 138 values known before the P.S. of Wien 714, images 127-128, were checked on that P.S., kept out of the key: 67 of 75 places right (0.893), best of 5,000 shuffled keys 0.333. The values resting on images 128-129 were added after that test.
# A = written above the number at the time, or given by a clear text of the time, or found from context by two solvers blind to each other and fitting two places or more; B = a clear text gives the word but not how it is divided, or context, one place; C = disputed, or one solver only.
# occurrences: in the pieces of Wien 713; for values resting only on Wien 714, in the piece they come from.
# The key as it was before images 127-128 were opened: verification/suite-w714b/cle-138.tsv.
number\tgrade\tvalue\tbasis\toccurrences\tother_reading
''')
for n in sorted(E,key=lambda n:(n[0].isalpha(),int(n) if n.isdigit() else 0,n)): w.write('\t'.join(E[n])+'\n')
print('APRES LE TEST. Valeurs avant',n0,'; ajoutees',len(E)-n0,'(A',len(A.split('|')),', B',len(B.split('|')),') ; relevees de B a A',', '.join(UP),'; autre lecture notee',', '.join(f'{k} {v}' for k,v in AL.items()),'; aucune changee')
print('Grades',dict(collections.Counter(r[1] for r in E.values())),'total',len(E))
for p in 'PS_before_11dec1778 18mar1778 letter_before_18mar1778 PS_feb1778 letter_7mar1778'.split():
    t=''.join(l.split(': ',1)[1] for l in open(f'../../transcription/{p}.txt') if l[0]!='#');t=re.sub(r'\b([A-Z])\. ?(?=\d)',r'\1',t);t=re.sub(r'-\s*\n','-',t)
    print(p,'valeurs nouvelles presentes :',', '.join(f'{x} {E[x][2]}' for x in dict.fromkeys(re.findall(r'[A-Z]?\d+',t)) if x in E and S in E[x][3] and x not in UP) or 'aucune')
