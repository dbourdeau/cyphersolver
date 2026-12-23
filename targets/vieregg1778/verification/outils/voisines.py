import csv,random,subprocess,unicodedata,re
def nz(s): return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()))
g={r[0]:nz(r[1]) for r in csv.reader(open('cle-gelee.tsv'),delimiter='\t') if r[2]=='G' and r[0].isdigit()}
def sh(p): return subprocess.run(['git','-C','<cyphersolver>','show','origin/main:'+p],capture_output=True,text=True).stdout
src={'reichlin1798':open('../bayhsta-wien2/cle-A.tsv').read(),'vieregg1798':open('../bayhsta-wien2/cle-B.tsv').read(),'mirandola1723':open('../bayhsta-wien2/cle-C.tsv').read(),'preysing1762':open('../preysing1762/cle-finale.tsv').read(),'torring1718':open('../torring1718/cle-toutes-pages.tsv').read(),'cetto1799 (Montgelas) key':sh('targets/cetto1799/key.tsv'),'cetto1799 key_2':sh('targets/cetto1799/key_2.tsv'),'cetto-elargi':open('../cetto-elargi/cle-gelee.tsv').read()}
for n,t in src.items():
    k={}
    for l in t.splitlines():
        c=l.split('\t')
        if len(c)>2 and c[0].isdigit(): k[c[0]]=nz(c[2] if c[1] in('A','B') else c[1])
    com=[x for x in g if x in k]; ok=[x for x in com if g[x]==k[x]]
    r=random.Random(1); ks=list(k); vs=list(k.values()); m=0
    for _ in range(1000):
        r.shuffle(vs); q=dict(zip(ks,vs)); m=max(m,sum(q[x]==g[x] for x in com))
    print(n,'valeurs',len(k),'communs',len(com),'accords',len(ok),ok,'max temoins',m)
