import random,unicodedata,re,json
random.seed(41)
def clean(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)); return re.sub(r'\s+',' ',s).strip()
P=['in nomine domini nostri ihesu christi amen hic liber est','qui scripsit hunc librum uiuat in celis cum deo','contra febres scribe hec nomina in folio lauri et liga','ego frater petrus indignus monachus hoc opus compleui','si uis ut mulier te amet accipe cor columbe et tere','thesaurus absconditus est sub altari sancti laurentii iuxta murum']
A='abcdefghilmnopqrstuxyz'
def mono(t,r):
    p=list(A); r.shuffle(p); m=dict(zip(A,p)); return ''.join(m.get(c,c) for c in t)
def signs(t,r):   # invented signs as the machine reader would garble them: each sign to one of two look-alikes, no word breaks
    S=['o+','4','7','3','x','H','Z','8','ȝ','Λ','9','⁊','T','+','V','h7','oo','N','Θ','2','6','ll','P']; r.shuffle(S)
    m=dict(zip(A,S)); return ''.join(m.get(c,' ' if r.random()<.5 else '') if r.random()>.1 else r.choice(S) for c in t)
def next1(t,r): return ''.join(A[(A.index(c)+1)%22] if c in A else c for c in t)
F=dict(mono=mono,signs=signs,next1=next1)
key=[]
for kind,n in (('odd',2),('runs',7)):
    B=clean_books=[]; cur=None
    for l in open(f'd_{kind}.txt',encoding='utf8'):
        l=clean(l)
        if l.startswith('#'): cur=[l]; B.append(cur)
        elif cur: cur.append(l)
    tot=sum(len(x)+1 for b in B for x in b); lim=tot/n; C=[[]]; k=0
    for b in B:
        if k>lim and len(C)<n: C.append([]); k=0
        C[-1].append(b); k+=sum(len(x)+1 for x in b)
    for q,c in enumerate(C):
        r=random.Random(f'{kind}{q}')
        for f in ('mono','signs','next1'):
            big=[b for b in c if 3<=len(b)<40]; b=r.choice(big); t=F[f](r.choice(P),r)
            if kind=='runs': w=t.split(' '); t=' / '.join(' '.join(w[i:i+3]) for i in range(0,len(w),3))
            ln=r.randint(100,9000); b.insert(r.randint(1,len(b)),f'{ln} {t[:80 if kind=="odd" else 90]}'); key.append((f'{kind}{q}',b[0],ln,f,t))
        fn=f'chunks/{kind}{q}.txt'; s='\n'.join(x for b in c for x in b)+'\n'; open(fn,'w',encoding='utf8').write(s); print(fn,len(c),'books',s.count('\n'),'lines',len(s))
json.dump(key,open('plants.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
