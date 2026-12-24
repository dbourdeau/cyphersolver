# apres.py CLE_117 DOSSIER_TRANSCRIPTIONS SORTIE_CLE : APRES LE TEST. Erratum d'apres les mots d'epoque des vues 26 et 27 (Wien 714), puis comptes en mots avant et apres.
import sys,re,collections
G='clear text of the time above the number, Gesandtschaft Wien 714'
N='''1219 A je|503 A veux|580 A me|866 B dou|922 B ter|1185 A sentimens|S87 A l'Empereur|G164 A l'Impératrice|632 A fait|864 A signer|205 A act|1129 A droit|137 A réel|383 A n'|129 A étoit|850 A pas|97 A tel|599 A re|1104 B pous|172 A ser|1058 A voye'''
R={'866':G+'; division of the word not certain','922':G+'; division of the word not certain','1104':G+'; first figure crossed by a letter, perhaps 104','S87':G+'; one gloss over four groups','G164':G+'; one gloss over four groups','205':G+'; written 205-e'}
L=[l.rstrip('\n') for l in open(sys.argv[1])];E={}
for l in L:
    r=l.split('\t')
    if len(r)>3 and r[1] in('A','B','C'): E[r[0]]=r
av={k:v[1] for k,v in E.items()}
# occurrences : gardees telles quelles pour les anciennes valeurs (pieces de Wien 713), la vue 714 est citee a part
neuf=[]
for x in N.split('|'):
    n,g,v=x.split(' ',2);assert n not in E;E[n]=[n,g,v,R.get(n,G),'',' -'.strip()];neuf.append(n)
occ=collections.Counter()
for l in open(sys.argv[2]+'/letter_24jan1778.txt'):
    if l[0]!='#': occ.update(re.findall(r'[A-Z]?\d+',re.sub(r'\b([A-Z])\. ?(?=\d)',r'\1',re.sub(r'\{[^}]*\}|^\w\.\d+:','',l))))
P='PS_undated PS_before_11dec1778 18mar1778 letter_before_18mar1778 PS_feb1778 letter_7mar1778'.split()
def nb(t): return re.findall(r'[A-Z]?\d+',re.sub(r'\b([A-Z])\. ?(?=\d)',r'\1',t))
tout=collections.Counter()
for p in P:
    for l in open(f'{sys.argv[2]}/{p}.txt'):
        if l[0]!='#': tout.update(nb(re.sub(r'\{[^}]*\}','',l.split(': ',1)[1])))
for n in neuf: E[n][4]=str(occ[n])
for n,why in(('964','the only number under the word par'),('582','the other number of jusqu\'ici par, 964 being par')):
    E[n][1]='A';E[n][3]='clear text of the time, image 74, and Gesandtschaft Wien 714: '+why
E['828'][5]='un';E['1009'][5]='des'
def cle(n): return (n[0].isalpha(),int(n) if n.isdigit() else 0,n)
w=open(sys.argv[3],'x')
w.write('''# Munich to Ritter (Vienna), 1778, BayHStA Gesandtschaft Wien 713 and 714. PROPOSED, NOT VALIDATED outside the pieces with a clear text of the time: checked against the clear text of the undated P.S. (image 74, not a kept-out test); on a letter kept out (Wien 714, images 26 and 27) 13 of 15 places were right, too few places for the test (25 required).
# A = written above the number at the time, or given by a clear text of the time, or found from context by two solvers blind to each other and fitting two places or more; B = a clear text gives the word but not how it is divided, or context, one place; C = disputed, or one solver only.
# occurrences: in the Wien 713 pieces; for values resting only on Wien 714, in that letter.
# The key as it was before the letter of Wien 714 was opened: verification/suite-w714/cle-117.tsv.
''')
w.write('number\tgrade\tvalue\tbasis\toccurrences\tother_reading\n')
for n in sorted(E,key=cle): w.write('\t'.join(E[n])+'\n')
w.close()
ap={k:v[1] for k,v in E.items()}
print('APRES LE TEST. Valeurs ajoutees',len(neuf),':',', '.join(f'{n} {E[n][2]} ({E[n][1]})' for n in neuf))
print('Relevees de B a A : 964 par, 582 jusqu\'ici. Autre lecture notee : 828 un (une ailleurs), 1009 des (les ailleurs). Grades',dict(collections.Counter(ap.values())),'total',len(ap))
s713=set(tout);s=s713|set(occ)
print('nombres distincts : Wien 713',len(s713),'sans valeur avant',len(s713-set(av)),'apres',len(s713-set(ap)),'; avec Wien 714',len(s),'sans valeur',len(s-set(ap)),'dont lettre et nombre',sum(x[0].isalpha() for x in s-set(ap)),'; nombres de Wien 714 deja vus en 713',len(set(occ)&s713),'/',len(occ))
print('valeurs neuves presentes en Wien 713 :',[(n,tout[n]) for n in neuf if tout[n]])
def compte(K,strict):
    Z=collections.Counter();H=collections.Counter()
    for p in P+['letter_24jan1778']:
        t=''
        for l in (x.strip() for x in open(f'{sys.argv[2]}/{p}.txt') if x[0]!='#'):
            k,x=l.split(': ',1);t+=(' §' if p=='PS_undated' and 'b2.2'<=k<='c4.2' else ' ¤')+x
        t=re.sub(r'\b([A-Z])\. ?(?=\d)',r'\1',t);t=re.sub(r'-\s*([§¤])','-',t)
        if p=='letter_24jan1778': t=t.replace('. 992. aux','. aux')   # nombre biffe
        c=collections.Counter();h=collections.Counter();z=False
        for m in re.finditer(r"([§¤])|([A-Z]?\d+(?:-(?:[A-Z]?\d+|[a-z]{1,3}\b))*)-?\.?(\{[^}]*\})?",t):
            if m[1]: z=m[1]=='§';continue
            g=re.findall(r'[A-Z]?\d+',m[2]);q=max(K.get(x,'ouvert') for x in g)
            if (m[3] or z) and not(strict and p=='letter_24jan1778'): q='clair'
            c[q]+=1
            if g[0].isdigit(): h[q]+=1
        print('  ',p,sum(c.values()),dict(c),'; hors noms',sum(h.values()),dict(h));Z+=c;H+=h
    for n,c in(('TOTAL',Z),('TOTAL hors noms',H)):
        s=sum(c.values());a=c['clair']+c['A'];print('  ',n,s,dict(c),'clair ou A',a,round(a/s,3),'; sans clair',s-c['clair'],'dont A',c['A'],round(c['A']/(s-c['clair']),3))
print('== cle a 117 valeurs, mots d\'epoque de Wien 714 NON comptes (ce que la cle seule donnait)');compte(av,1)
print('== cle apres erratum, mots d\'epoque comptes');compte(ap,0)
