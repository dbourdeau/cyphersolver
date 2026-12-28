"""Counts the numbers of both letters after the re-reading of 27 Dec 2026. Reads transcription_v2.txt and exceptions.tsv
(every number that is not plainly sure), writes status.tsv and prints the totals. Rule: CRITERION.md."""
import pathlib,random,collections
H=pathlib.Path(__file__).resolve().parent
tr={}
for l in (H/'transcription_v2.txt').read_text(encoding='utf-8').splitlines():
    if l and l[0]!='#':
        k,v=l.split('\t'); tr[k]=v.split()
ex={}
for l in (H/'exceptions.tsv').read_text(encoding='utf-8').splitlines():
    if l and l[0]!='#':
        k,n,occ,st,why=l.split('\t'); ex[(k,n,int(occ))]=(st,why)
used=set(); out=[]; C=collections.defaultdict(collections.Counter)
for k,v in tr.items():
    seen=collections.Counter()
    for n in v:
        seen[n]+=1; e=(k,n,seen[n]); st,why=ex.get(e,('S',''))
        if e in ex: used.add(e)
        C[k.split('.')[0]][st]+=1; out.append(f'{k}\t{n}\t{st}\t{why}')
assert used==set(ex),set(ex)-used
(H/'status.tsv').write_text('# line\tnumber\tstatus: S sure by the rule, T only the opening (or the sound) of the entry fits, G gap\twhy\n'+'\n'.join(out)+'\n',encoding='utf-8')
tot=collections.Counter()
for L,c in C.items():
    n=sum(c.values()); tot+=c; print(L,n,dict(c),f"S {c['S']/n:.3f}  S+T {(c['S']+c['T'])/n:.3f}")
n=sum(tot.values()); print('both',n,dict(tot),f"S {tot['S']/n:.3f}  S+T {(tot['S']+tot['T'])/n:.3f}")
# control 2: values expected from the sense before the table was opened, against the blind cell readings
E={'1085':['u','cu','ou'],'598':['ba'],'934':['bi'],'343':['li','l'],'44':['che'],'1186':['se','see'],'759':['peu'],'559':['com','comp'],
'1036':['le','re'],'839':["qu'il",'il'],'1134':['san'],'162':['vi'],'495':['cen'],'1195':['pi'],'852':['son'],'1006':['le'],'208':['for'],
'372':['me','ner'],'981':['me','ner'],'266':['c','nc'],'88':['au'],'62':['ser']}
B={'1085':'ue','598':'bas','934':'ju','343':'corsaire','44':'cheval','1186':'ce','759':'tout','559':'compagnie','1036':'avis','839':'haut',
'1134':'san','162':'vis','495':'cen','1195':'pille','852':'sont','1006':'flo','208':'quel','372':'cer','981':'na','266':'naples','88':'tenir','62':'ga'}
K=list(E); hit=lambda p:sum(any(B[b].startswith(x) for x in E[a]) for a,b in zip(K,p))
random.seed(1812); r=[]
for _ in range(1000):
    p=K[:]; random.shuffle(p); r.append(hit(p))
r.sort(); print('control 2: hits',hit(K),'of',len(K),'; 1000 deals: mean',sum(r)/1000,'p99',r[989],'max',r[-1])
