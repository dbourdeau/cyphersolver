import sys;exec(open('./sweep.py').read())
files=[l.strip() for l in open(D+'keyfiles.txt')]
keys={}
for p,t in cat(files).items():
    k=parse(t)
    if len(k)>=15: keys[p]=k
keys.update(fiches());seen={}
for p in list(keys):
    s=json.dumps(sorted(keys[p].items()))
    if s in seen: del keys[p]
    else: seen[s]=p
C=corpus();lm=LM(C);print('keys',len(keys),'corpus letters',len(C),hashlib.sha256(C.encode()).hexdigest()[:16])
strip=lambda s:'\n'.join(l for l in s.splitlines() if not l.startswith('#'))
g4=strip(git('show','origin/main:targets/guerra1911/transcriptions/t4.txt').decode())
T={'POS guerra1911 t4':text(g4),'1354.1':text(open(D+'T-1354.txt').read()),'1770.1-4':text(open(D+'T-1770.txt').read())}
HM={149:'o',114:'pu',150:'e',13:'s',127:'ta',49:'l',44:'da',88:'do',7:'s',37:'a',134:'ta',42:'ca',5:'r',78:'no'}
for n,tx in T.items():
    print('\n==',n,len([1 for a in tx if a[0]=='g']),'groups');r=[]
    for p,k in keys.items():
        c=cover(tx,k)
        if c>=(.7): r.append((score(tx,k,lm),c,p))
    r.sort(reverse=True);print('keys with coverage >=0.70:',len(r))
    for s,c,p in r[:12]:
        k=keys[p];rng=random.Random(1462);ks=list(k);w=[score(tx,dict(zip(ks,rng.sample(list(k.values()),len(ks)))),lm) for _ in range(1000)]
        print(f'{s:.3f} C={c:.2f} ctrl max {max(w):.3f} mean {sum(w)/1000:.3f} rank {sum(x>=s for x in w)}/1000 {p}\n    {render(tx,k)[:420]}')
    if n=='1354.1':
        print('HM agreement:',sorted(((sum(k.get(a)==b for a,b in HM.items()),p) for p,k in keys.items()),reverse=True)[:6])
