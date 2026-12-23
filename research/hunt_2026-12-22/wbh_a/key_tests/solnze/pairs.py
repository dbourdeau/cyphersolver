"""Held pair tables on digit streams. Each table is tried at both pair phases (and, for NATISK, all 100 shifts;
Niemiedlenno with its six column shifts at every phase and unshifted; Bandit with its alternating additive
repeated on the stream). Control: the same search with the table's letters reassigned at random to its cells
(300 times); rank = how many random tables score as well."""
import sys,json,re,random,csv
from ru import score
T='C:/Users/dbour/cypher-hunt500b/targets/'
def tsv(f,a,b):
    d={}
    for l in open(f,encoding='utf8'):
        if l.startswith('#'): continue
        p=l.rstrip('\n').split('\t')
        if len(p)>max(a,b) and re.fullmatch(r'\d\d',p[a]) : d[p[a]]=p[b]
    return d
NAT=json.load(open(T+'natisk1920/frozen/key.json',encoding='utf8'))['sibling']
TABLES={'natisk1920':NAT,'sevastopol1921no53':tsv(T+'sevastopol1921no53/key.tsv',0,1),'burja1921':tsv(T+'burja1921/key.tsv',0,1),
        'konsul1921':json.load(open(T+'konsul1921/key.json',encoding='utf8'))['map'],'bandit1920':tsv(T+'bandit1920/key.tsv',0,1)}
for k in ['kaspij1921','sevastopol1921no53']:
    pass
try: TABLES['kaspij1921']=tsv(T+'kaspij1921/key.tsv',0,1)
except Exception: pass
SEV=[0,13,14,3,13,11]
def variants(name,stream):
    for ph in (0,1):
        s=stream[ph:]; ps=[s[i:i+2] for i in range(0,len(s)-1,2)]
        if name=='natisk1920':
            for sh in range(100): yield f'phase{ph} shift{sh}',[('%02d'%((int(p)+sh)%100)) for p in ps]
        elif name=='sevastopol1921no53':
            yield f'phase{ph} unshifted',ps
            for c0 in range(6): yield f'phase{ph} col{c0}',['%02d'%((int(p)+SEV[(i+c0)%6])%100) for i,p in enumerate(ps)]
        elif name=='bandit1920':
            add='164320023461'
            for c0 in range(0,12,2):
                a=add[c0:]+add[:c0]; ad=[a[i:i+2] for i in range(0,12,2)]
                yield f'phase{ph} add{c0}',['%02d'%((int(p)-int(ad[i%6]))%100) for i,p in enumerate(ps)]
            yield f'phase{ph} noadd',ps
        else: yield f'phase{ph}',ps
def best(mp,name,stream):
    r=(-9,'','')
    for lab,ps in variants(name,stream):
        t=''.join(mp.get(p,'') for p in ps)
        v=score(t)
        if v>r[0]: r=(v,lab,t)
    return r
def load(fn):
    out={};cur=None
    for l in open(fn,encoding='utf8'):
        l=l.strip()
        if l.startswith('#'): cur=l[1:].split('|')[0].strip(); out[cur]=''
        elif cur and l: out[cur]+=re.sub(r'\D','',l)
    return out
if __name__=='__main__':
    rng=random.Random(9); N=int(sys.argv[2]) if len(sys.argv)>2 else 100
    for lab,st in load(sys.argv[1]).items():
        for name,mp in TABLES.items():
            v,how,t=best(mp,name,st); cells=list(mp.values()); keys=list(mp)
            null=[]
            for _ in range(N if name!='natisk1920' else max(20,N//5)):
                rng.shuffle(cells); null.append(best(dict(zip(keys,cells)),name,st)[0])
            print(f'{lab} {name}: {len(st)} digits, best {v:.3f} ({how}), random-table max {max(null):.3f}, rank {sum(x>=v for x in null)}/{len(null)} | {t[:50]}',flush=True)
