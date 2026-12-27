import sys,re,collections,glob
exec(open('./sweep.py').read())
L=list('abcdefghijlmnñopqrstuvxyz')+['ch','ll','rr'];V='aeiou'
U=set(L)|{c+v for c in 'bcdfghjklmnñpqrstvxyz' for v in V}|{c+v for c in ('ch','ll','rr','br','bl','cr','cl','dr','fr','fl','gr','gl','pr','pl','tr','qu','gu') for v in V}
U|=set('en an in on un al el es ar er or as os con cion ente que'.split())
from functools import lru_cache
@lru_cache(None)
def cut(w,n):
    if n==0: return ((),) if not w else ()
    r=[]
    for k in range(1,min(5,len(w))+1):
        if w[:k] in U: r+= [(w[:k],)+x for x in cut(w[k:],n-1)]
    return tuple(r)
def pat(codes,w,fix):
    out=[]
    for c in cut(w,len(codes)):
        d=dict(fix);ok=1
        for g,u in zip(codes,c):
            if d.setdefault(g,u)!=u: ok=0;break
        if ok: out.append(d)
    return out
diary=[]
for p in range(329,343):
    ls=sorted((l.split('\t') for l in open(D+f'sedena63/t2/p-{p}.txt') if '\t' in l),key=lambda x:int(x[0].split(',')[1]))
    diary.append(' '.join(x[1].strip() for x in ls))
dt=re.sub(r'- ','',' '.join(diary));dw=[norm(x) for x in re.split(r'[^\wñáéíóúüÁÉÍÓÚÑ]+',dt)];dw=[w for w in dw if w]
B=(13,149,49,44,88,7);C=(37,83,117,42,88,7)
def two(a,b): return [d2 for d in pat(B,a,{7:'s'}) for d2 in pat(C,b,d)]
pairs=list(zip(dw,dw[1:]));hit=[p for p in pairs if two(*p)]
print('diary words',len(dw),'pairs',len(pairs),'pairs that fit',len(hit),sorted(set(hit)))
txt=open(D+'zenodo/quijote.txt',encoding='utf8').read()+' '+dt*5
for f in glob.glob(D+'sedena63/t2/*.txt'): txt+=' '+' '.join(l.split('\t')[-1] for l in open(f))
ps=[p for p in git('ls-tree','-r','--name-only','origin/main','targets').decode().split('\n') if re.search(r'targets/\w*(19[012]\d|18[789]\d)\w*/.*reading.*\.md$',p)]
txt+=' '.join(cat(ps).values())
cnt=collections.Counter(norm(w) for w in re.split(r'[^\wñáéíóúüÁÉÍÓÚÑ]+',txt));voc=[w for w,c in cnt.items() if c>=5 and len(w)>1]
print('vocabulary',len(voc))
w1=[w for w in voc if w.endswith('s') and pat(B,w,{7:'s'})];w2=[w for w in voc if w.endswith('s') and pat(C,w,{7:'s'})]
print('single words that fit run 1:',len(w1),' run 2:',len(w2))
am=[w for w in w1 if two(w,'americanas') or two(w,'americanos')];print('before americanas/os:',len(am),sorted(am,key=lambda w:-cnt[w])[:60])
A=(37,134,42,5,78,7);inf=[w for w in voc if re.search('(ar|er|ir)$',w)];ws=[w+x for w in inf for x in ('los','las','nos','les')]
memo={}
def fits(d):
    k=(d[37],d[42])
    if k not in memo: memo[k]={w[:-3] for w in ws if pat(A,w,{7:'s',37:d[37],42:d[42]})}
    return memo[k]
rng=random.Random(1462);n=hit=0;sz=[];tries=0
while n<5000:
    tries+=1;a,b=rng.choice(w1),rng.choice(w2);ds=two(a,b)
    if not ds: continue
    n+=1;v=set().union(*(fits(d) for d in ds));hit+=bool(v);sz.append(len(v))
print('infinitives',len(inf),'random fitting pairs',n,'of',tries,'drawn; with at least one verb:',hit,hit/n,'mean verbs',sum(sz)/n)
