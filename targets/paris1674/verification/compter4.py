# Recompte strict selon REGLE-CORRECTIF.md. Lit lecture-suite-3.tsv, les clés, tests-2312/ ; écrit lecture-suite-4.tsv et comparaison-0076.tsv
import collections,re,unicodedata
K={}
for f in ('cle-etendue-1.tsv','cle-contexte-2.tsv'):
    for l in open(f,encoding='utf8'):
        if l[0]!='#': a=l.rstrip('\n').split('\t'); K[a[0]]=(a[1],a[2])
CTX={k for k,v in K.items() if v[1] in 'CcD'}
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return re.sub('[^a-z]','',s).replace('j','i').replace('v','u')
def pairs(a,b):
    n,m=len(a),len(b); P={}
    for i in range(n+1):
        for j in range(m+1):
            c=[(0,0,'')] if i==j==0 else []
            if i and j: c.append((P[i-1,j-1][0]+(a[i-1]!=b[j-1]),P[i-1,j-1][1]-(a[i-1]==b[j-1]),'d'))
            if i: c.append((P[i-1,j][0]+1,P[i-1,j][1],'u'))
            if j: c.append((P[i,j-1][0]+1,P[i,j-1][1],'l'))
            P[i,j]=min(c,key=lambda x:x[:2])
    i,j,r=n,m,[]
    while i or j:
        d=P[i,j][2]
        if d=='d': i-=1;j-=1;r.append((i,b[j]))
        elif d=='u': i-=1;r.append((i,None))
        else: j-=1
    return r
rows=[l.rstrip('\n').split('\t') for l in open('lecture-suite-3.tsv',encoding='utf8')][1:]
clair=[l.rstrip('\n').split('\t')[1] for l in open('tests-2312/apres-T2-glose.txt',encoding='utf8')]
clair=['Comte' if x=='Conte' else x for x in clair]   # copie B et relecture de l'image : Comte
r76=[r for r in rows if r[0]=='0076']; assert len(r76)==len(clair)==49
E=collections.defaultdict(lambda:[0,[],[]])   # valeur : juste, autre lettre (nombre fixé), autre lettre (nombre ouvert)
def face(nums,clear,ou):
    d=[K.get(x[:3],('?',''))[0] for x in nums]
    for i,c in pairs(d,norm(clear)):
        k=nums[i][:3]
        if k in CTX and c is not None:
            if d[i]==c: E[k][0]+=1
            else: E[k][2 if nums[i].endswith('?') else 1].append(f'{ou} {d[i]}/{c}')
for r,c in zip(r76,clair): face(r[2].split('.'),c,'0076 '+r[1])
# 0019 : copie A, texte continu, 189 en fin de L1 (après mesure) ; ne sert qu'à relever les valeurs de contexte
rd=lambda f:' '.join(l.split('\t')[1] for l in open('tests-2312/'+f,encoding='utf8'))
face([m[1]+(m[2] or '') for m in re.finditer(r'(?<![\d\[])(\d{3})(\?)?',rd('apres-copie-A-189.txt'))],rd('apres-glose-continu.txt'),'0019')
print('valeurs de contexte vues en face d un clair (justes / autre lettre, fixé / autre lettre, ouvert)')
for k in sorted(E): print(' ',k,K[k][0],E[k][0],E[k][1],E[k][2])
strict={k for k,v in E.items() if v[0]==0 and (v[1] or v[2])}; fixe={k for k,v in E.items() if v[0]==0 and v[1]}
print('contredites, règle sévère :',sorted(strict),'; nombres fixés seulement :',sorted(fixe))
o=open('lecture-suite-4.tsv','w',encoding='utf8'); o.write('piece\tligne\tnombres\tdecode\tmot\tstatut\tmotif\tavant\n')
T=collections.defaultdict(collections.Counter); ch=[]
for r in rows:
    r=r[:7]; av=r[5]; bad={x[:3] for x in r[2].split('.')}&strict
    m=[x for x in r[6].split('; ') if x]
    if r[0]=='0076' and r[4]=='conn': r[4]='comte'; m+=['mot pris du clair 0067']
    if bad and av!='trou': m.append('valeur contredite'); r[5]='probable'
    r[6]='; '.join(m)
    if r[5]!=av: ch.append((r[0],r[1],r[4],sorted(bad)))
    T[r[0]]['av '+av]+=1; T[r[0]][r[5]]+=1; o.write('\t'.join(r+[av])+'\n')
o.close()
print('mots sûrs devenus probables',len(ch),ch)
G=collections.OrderedDict([('0014',['0014']),('0016-0017',['0017b']),('0029-0030',['0029','0030d','0030g']),('0052-0053',['0052','0053']),('0074-0075',['0074','0075g','0075d']),('0076 (clair 0067)',['0076'])])
S=collections.Counter()
for g,ps in G.items():
    c=sum((T[p] for p in ps),collections.Counter()); n=c['sur']+c['probable']+c['trou']
    print(f"{g}\t{n} mots\t{c['av sur']} -> {c['sur']} sûrs\t{100*c['sur']/n:.1f} %\tprobables {c['probable']}, non lus {c['trou']}")
    if g[:4]!='0076': S.update({'n':n,**c})
print(f"SANS CLAIR VU : {S['sur']} sur {S['n']} = {S['sur']/S['n']:.3f} ; avant retrait {S['av sur']} ; probables {S['probable']}, non lus {S['trou']}")
fx=[l.rstrip('\n').split('\t') for l in open('nombres-fixes.tsv',encoding='utf8')][1:]
a=[x for x in fx if x[0]!='0076']; print('nombres : ',len(fx),'dont ouverts',sum(x[7]!='oui' for x in fx),'; hors 0076 :',len(a),'dont ouverts',sum(x[7]!='oui' for x in a))
# 0076 contre 0067, statut actuel
eq=lambda s:norm(s).replace('y','i')
o=open('comparaison-0076.tsv','w',encoding='utf8'); o.write('line\tnumbers\tletters_from_key\tstatus\tclear_text_scan_0067\tresult\n'); R=collections.Counter()
EN={'sur':'certain','probable':'probable'}
for r,c in zip([l.rstrip('\n').split('\t') for l in open('lecture-suite-4.tsv',encoding='utf8') if l[:4]=='0076'],clair):
    v='same letters' if norm(r[3])==norm(c) else 'letters differ, word confirmed' if r[4]!='comte' else 'word not confirmed by the letters'
    R[r[5],v]+=1; o.write('\t'.join([r[1],r[2],r[3],EN[r[5]],c,v])+'\n')
o.close(); print('0076 contre 0067 :',dict(R))
