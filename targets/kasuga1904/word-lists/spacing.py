import sys, re, random, unicodedata, pathlib, bisect, collections
L=pathlib.Path(sys.argv[1]); K=pathlib.Path(sys.argv[2])
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
def key(f): return [l.split('\t')[0] for l in (K/f).read_text(encoding='utf-8').splitlines()[1:]]
def toks(i): return {t for t in re.findall(r'[a-z]+',norm((L/i/(i+'_djvu.txt')).read_text(encoding='utf-8',errors='replace'))) if 3<=len(t)<=12}
B={'book1':key('key.tsv'),'book2':key('key2.tsv')}
T={d.name:toks(d.name) for d in sorted(L.iterdir()) if d.is_dir() and not d.name.startswith('.')}
def decoy(w,r):
    v=[i for i,c in enumerate(w) if c in 'aeiou']; i=r.choice(v) if v else 0
    return w[:i]+r.choice([c for c in 'aeiou' if c!=w[i]])+w[i+1:]
def cov(ws,s):
    r=random.Random(7); return sum(w in s for w in ws)/len(ws), sum(decoy(w,r) in s for w in ws)/len(ws)
port=[n for n in T if 'diccion' in n]; multi=[n for n in T if n not in port]
for bk,ws in B.items():
    for name,ids in (('code lists united',multi),('Portuguese dictionaries united',port),('all',list(T))):
        u=set().union(*(T[i] for i in ids)); c,d=cov(ws,u); print(f'{bk} {name}: {c:.1%} decoy {d:.1%} ({len(u)} strings)')
for bk,lst in (('book1','liebersstandard00liebgoog'),('book2','novodiccionariod00michuoft')):
    ws=B[bk]; s=T[lst]
    srt=sorted(t for t in s if len(t)>=4)
    if bk=='book1': srt=[t for t in srt if 5<=len(t)<=10]
    hits=sorted(bisect.bisect_left(srt,w) for w in ws if w in s and w in set(srt))
    print(f'\n{bk} in {lst}: {len(hits)} of {len(ws)} found; list {len(srt)} strings')
    print(' coverage by initial (n words, share found):',' '.join(f"{a}:{n}:{sum(w in s for w in ws if w[0]==a)/n:.0%}" for a,n in sorted(collections.Counter(w[0] for w in ws).items()) if n>=10))
    lett=collections.Counter(srt[h][0] for h in hits)
    rng={a:(bisect.bisect_left(srt,a),bisect.bisect_left(srt,chr(ord(a)+1))) for a in lett}
    def stats(h):
        g=sorted(b-a for a,b in zip(h,h[1:])); return (sum(x<=3 for x in g)/len(g), sum(x<=10 for x in g)/len(g), g[len(g)//2])
    rnd=random.Random(1904); sim=[]
    for _ in range(200):
        h=[]
        for a,n in lett.items(): h+=rnd.sample(range(*rng[a]),n)
        sim.append(stats(sorted(h)))
    obs=stats(hits)
    for i,n in enumerate(('gaps <=3','gaps <=10','median gap')):
        v=sorted(x[i] for x in sim); print(f' {n}: observed {obs[i]:.3f} ; random draws median {v[100]:.3f}, range {v[0]:.3f}-{v[-1]:.3f}')
