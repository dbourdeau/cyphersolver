import random,csv
def T(f): return list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
P=T('passages.tsv'); K={r['sign']:r['value'] for r in T('key_train.tsv')}
RULE={'fa':'la','cha':'ta','che':'te','cho':'to','xi':'ui','ex':'ne','28':'ma'}
test=[p for p in P if p['part']=='test']
def lcs(a,b):
    d=[0]*(len(b)+1)
    for x in a:
        q=0
        for j,y in enumerate(b): q,d[j+1]=d[j+1],(q+1 if x==y else max(d[j+1],d[j]))
    return d[-1]
def dec(s,k): return ''.join('' if t=='[cut]' else k.get(t,'?') for t in s.split())
def score(k,ps=test):
    m=a=0
    for p in ps:
        x=dec(p['signs'],k); m+=lcs(x,p['clear']); a+=len(x)+len(p['clear'])
    return 2*m/a
def ctl(k,ps=test,n=200):
    R=random.Random(2043); ks=list(k); out=[]
    for _ in range(n):
        v=[k[s] for s in ks]; R.shuffle(v); out.append(score(dict(zip(ks,v)),ps))
    return max(out),sum(out)/n
toks=[t for p in test for t in p['signs'].split() if t!='[cut]']
print('held-out signs',len(toks),'with a training value',sum(t in K for t in toks),'distinct',len(set(toks)),'distinct with value',len({t for t in toks if t in K}))
full=[p for p in test if all(t in K for t in p['signs'].split())]
print('passages',len(test),'fully covered by training values',len(full),'of these exact',sum(dec(p['signs'],K)==p['clear'] for p in full))
print('M1 training values, all held-out passages %.3f'%score(K),'controls best %.3f mean %.3f'%ctl(K))
print('M2 same, covered passages only %.3f'%score(K,full),'controls best %.3f mean %.3f'%ctl(K,full))
K2={**K,**RULE}
print('M3 with row rule, all %.3f'%score(K2),'controls best %.3f mean %.3f'%ctl(K2))
rs=[(p['id'],dec(p['signs'],K),dec(p['signs'],K2),p['clear']) for p in test]
for r in rs: print(*r)
