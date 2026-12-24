# usage : compte118.py DOSSIER ; copies/118-n1.txt, 118-n2.txt ; nombres-en-clair.txt = "page.ligne nombre" a retirer
import sys,re
D=sys.argv[1]
K={r[0]:(r[1],r[2]) for r in (l.rstrip('\n').split('\t') for l in open(D+'/cle-publiee.tsv')) if len(r)>2 and r[1] in 'ABC'}
CONJ='et ou mais car ni si puisque parce lorsque quand donc or'.split()
clair={tuple(l.split()[:2]) for l in open(D+'/nombres-en-clair.txt') if l.strip() and l[0]!='#'}
TOK=re.compile(r"\{[^}]*\}|\b[A-Z]\. ?\d+|\b[A-Z]?\d+|[^\W\d_]+['’]?|[.;:?!]|\S")
def lire(f):
    out=[];prev=''
    for l in open(f):
        m=re.match(r'([LR]\.\w+): ?(.*)',l.strip())
        if not m: continue
        for t in TOK.findall(m[2].split('#')[0]):
            if t[0]=='{': out.append(('G',t[1:-1])); continue
            if re.fullmatch(r'[A-Z]?(\. ?)?\d+',t):
                n=re.sub(r'\D(?=\d)','',t) if not t[0].isalpha() else t[0]+re.sub(r'\D','',t)
                if (m[1],n) in clair: continue
                out.append(('N',n));prev='N'
            elif re.fullmatch(r"[^\W\d_]+['’]?",t):
                if len(t)<=2 and prev=='N-': pass          # lettre attachee a un nombre
                else: out.append(('W',t))
                prev='W'
            elif t in '.;:?!':
                if prev=='W': out.append(('C',t))
            elif t=='-' and prev=='N': prev='N-'
    return out
def segs(o):
    s=[[]]
    for k,v in o:
        if k=='C' or (k=='W' and v.lower() in CONJ): s.append([])
        elif k=='N': s[-1].append(v)
    return [x for x in s if x]
o1,o2=lire(D+'/copies/118-n1.txt'),lire(D+'/copies/118-n2.txt')
n1,n2=[v for k,v in o1 if k=='N'],[v for k,v in o2 if k=='N']
import difflib
eq=sum(b.size for b in difflib.SequenceMatcher(None,n1,n2,False).get_matching_blocks())
print('groupes copie 1',len(n1),'copie 2',len(n2),'communs',eq,'; gloses',sum(k=='G' for k,_ in o1),sum(k=='G' for k,_ in o2))
for t,i,j,a,b in difflib.SequenceMatcher(None,n1,n2,False).get_opcodes():
    if t!='equal': print('  ecart',n1[i:j],n2[a:b])
ok=set()
for b in difflib.SequenceMatcher(None,n1,n2,False).get_matching_blocks(): ok|=set(range(b.a,b.a+b.size))
deja=[]
for f in ('123','066','072'):
    q=[a or b for a,b in re.findall(r'\b([A-Z]\d+)|(\d+)',re.sub(r'\{[^}]*\}|^#.*$|^\S+: ',' ',open(f'{D}/copies/{f}.txt').read(),flags=re.M))]
    deja+= [tuple(q[i:i+3]) for i in range(len(q)-2)]
i=n=T=0;N=0
for s in segs(o1):
    r=range(i,i+len(s)); i+=len(s)
    rep=any(tuple(s[j:j+3]) in deja for j in range(len(s)-2))
    a=[x for x,j in zip(s,r) if j in ok and K.get(x,('',))[0]=='A']
    g=[sum(K.get(x,('-',))[0]==c for x in s) for c in 'ABC-']
    print(('EXCLU ' if rep else '')+' '.join(s),'| A:',a,'| A B C ouvert',g)
    if not rep: n+=len(a)>=2; N+=len(s); T+=len(a)
print(f'118 : groupes nouveaux {N}, valeurs A {T}, passages a deux A ou plus {n}')
print(f'total avec 24 et 113 (4) : {n+4} (exige 8) ->','MESURABLE' if n+4>=8 else 'NON MESURABLE')
