# cle_clair.py : erratum d'apres le clair de la vue 74 ; entree cle-corrigee.tsv, sortie cle-clair.tsv et ERRATUM.txt
A={'1033':'consister','636':'faire','299':'haut','967':'Palatinat','R410':'Sultzbach','18':'accommodement','1304':'Puissances','488':'celles','832':'qui','763':'sont','557':'guerre','109':'sur','35':'rien','512':'espérer','306':'faut','477':'nos','1039':'maison','834':'contre','770':"qu'",'875':'elle','1173':'des','424':'non','98':'compris','851':'traité','1290':'partage','1322':'mille','1315':'cent','1324':'cinquante','936':'troupes','721':'général','95':'sion','921':'n','860':'mediat','1038':'der','1258':'parti','585':'blo','34':'t'}
B={'1209':'pour','139':'roit','369':'Na','469':'be','1284':'ta','1151':'pi','846':'quel','526':'con','726':'é','1072':'change','582':"jusqu'ici",'964':'par','493':'Impérial'}
CTX='100 472 478 621 674 722 735 828 865 867 942 962 976 992 1001 1164 1250 1314'.split()
occ={};import re,collections
c=collections.Counter(re.findall(r'[A-Z]?\d+',re.sub(r'(?m)^Lettre.*$','',open('texte-chiffre.txt').read())))
rows={};head=[]
for l in open('cle-corrigee.tsv'):
    l=l.rstrip('\n')
    if l[0]=='#': continue
    r=l.split('\t')
    if r[0]!='number': rows[r[0]]=r
out=open('ERRATUM.txt','w');n=collections.Counter()
import unicodedata
nn=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
for g,d in(('A',A),('B',B)):
    for k,v in d.items():
        o=rows.get(k);ob='sans valeur' if not o else f'{o[2]} ({o[1]})'
        t='ajoutee' if not o else 'confirmee' if nn(o[2])==nn(v) else 'changee'
        n[t]+=1;print(k,ob,'->',f'{v} ({g})',t,sep='\t',file=out)
        rows[k]=[k,g,v,'clear text of the time, image 74'+('' if g=='A' else '; division of the word not certain' if k not in('582','964','493') else '; which number holds which word not certain' if k!='493' else '; the clear text has the abbreviation Imples'),str(c[k]),'-']
for k in CTX: rows[k][3]='context, both; confirmed by the clear text of image 74'
rows['1001'][3]+="; written d' before a vowel"
print(dict(n),'; valeurs A de contexte confirmees',len(CTX),file=out)
with open('cle-clair.tsv','w') as f:
    print('# Munich to Ritter (Vienna), 1778, BayHStA Gesandtschaft Wien 713. Checked against the clear text of the time for the coded passage of the undated P.S. (images 72 right to 73, clear on image 74 right); not tested on any other piece.',file=f)
    print('# A = written above the number at the time, or given by the clear text of image 74, or found from context by two solvers blind to each other and fitting two places or more; B = the clear text of image 74 gives the word but not how it is divided, or context, one place; C = disputed, or one solver only.',file=f)
    print('# The key as it was before image 74 was opened: verification/suite-074/cle-publiee.tsv and cle-corrigee.tsv.',file=f)
    print('number\tgrade\tvalue\tbasis\toccurrences\tother_reading',file=f)
    for k in sorted(rows,key=lambda v:(v[0].isalpha(),0 if v[0].isalpha() else int(v),v)): print('\t'.join(rows[k]),file=f)
print(collections.Counter(r[1] for r in rows.values()),len(rows),file=out)
