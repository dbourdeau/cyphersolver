import glob
exec(open('./sweep.py').read())
C=corpus();lm=LM(C)
Z={}
for f in sorted(glob.glob(D+'zenodo/x-claves/claves/*.json')):
    j=json.load(open(f))
    if isinstance(j,dict):
        k={int(a):norm(str(b)) for a,b in j.items() if re.fullmatch(r'\d{1,3}',a) and norm(str(b))}
        if k: Z[f.split('/')[-1]]=k
print('zenodo keys',len(Z))
g4='\n'.join(l for l in git('show','origin/main:targets/guerra1911/transcriptions/t4.txt').decode().splitlines() if l[:1]!='#')
for n,tx in (('POS guerra1911 t4',text(g4)),('1354.1',text(open(D+'T-1354.txt').read())),('1770.1-4',text(open(D+'T-1770.txt').read()))):
    r=sorted(((score(tx,k,lm),cover(tx,k),p) for p,k in Z.items()),reverse=True)
    ok=[x for x in r if x[1]>=.7];print('\n==',n,'coverage>=0.70:',len(ok),'max coverage %.2f'%max(x[1] for x in r))
    for s,c,p in ok[:4]:
        k=Z[p];rng=random.Random(1462);ks=list(k);w=[score(tx,dict(zip(ks,rng.sample(list(k.values()),len(ks)))),lm) for _ in range(1000)]
        print(f'{s:.3f} C={c:.2f} ctrl max {max(w):.3f} rank {sum(x>=s for x in w)}/1000 {p}\n    {render(tx,k)}')
# addendum 2 : formulaire renuméroté
tx=text(open(D+'T-1354.txt').read())
F={'clave2':parse(git('show','origin/main:targets/guerra1911/key.tsv').decode()),'clave109':parse(git('show','origin/main:targets/rubio1913/key.tsv').decode()),
 'clave99':parse(git('show','origin/main:targets/veracruz1914/clave99-key.tsv').decode()),'huerta1914':parse(git('show','origin/main:targets/veracruz1914/huerta-key.tsv').decode()),'clave0':parse(git('show','origin/main:targets/ornelas1914/plan/frozen_run/keys/clave0_words.tsv').decode())}
need=sorted({v for k,v in tx if k=='g'})
def fam(vals,N):
    best=(-9,None)
    for w in range(1,21):
        order=[i for r in range(w) for i in range(r,N,w)]
        for rev in (0,1):
            o=order[::-1] if rev else order
            for sh in range(N):
                k={g:vals[o[(g-1+sh)%N]] for g in need if vals[o[(g-1+sh)%N]]}
                if len(k)<21: continue
                s=score(tx,k,lm)
                if s>best[0]: best=(s,(w,rev,sh),k)
    return best
def job(a):
    n,seed=a;d=F[n];lo=min(d);N=max(max(d)-lo+1,150);v=[d.get(i+lo) for i in range(N)]
    if seed: random.Random(seed).shuffle(v)
    b=fam(v,N);return n,seed,b[0],b[1],render(tx,b[2]) if b[1] else ''
if __name__=='__main__':
    import multiprocessing as mp
    with mp.get_context('fork').Pool(8) as p: R=p.map(job,[(n,s) for n in F for s in range(0,31)],chunksize=1)
    print('\n== renumbered-form family on 1354.1 (20 widths x 2 directions x all shifts), 30 shuffled controls each')
    for n in F:
        t=[r for r in R if r[0]==n and r[1]==0][0];c=[r[2] for r in R if r[0]==n and r[1]]
        print(f'{n}: best {t[2]:.3f} {t[3]} controls max {max(c):.3f} beaten by {sum(x>=t[2] for x in c)}/30\n    {t[4]}')
