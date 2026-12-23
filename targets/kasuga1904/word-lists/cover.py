import sys, re, random, unicodedata, pathlib, bisect
L=pathlib.Path(sys.argv[1]); K=pathlib.Path(sys.argv[2])
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
def key(f): return [l.split('\t')[0] for l in (K/f).read_text(encoding='utf-8').splitlines()[1:]]
def decoy(words):
    r=random.Random(7); out=[]
    for w in words:
        v=[i for i,c in enumerate(w) if c in 'aeiou']
        i=r.choice(v) if v else r.randrange(len(w))
        out.append(w[:i]+r.choice([c for c in 'aeiou' if c!=w[i]])+w[i+1:])
    return out
B={n:key(f) for n,f in (('book1','key.tsv'),('book2','key2.tsv'))}
for p in sorted(L.glob('*/*_djvu.txt')):
    toks=set(re.findall(r'[a-z]+',norm(p.read_text(encoding='utf-8',errors='replace'))))
    toks={t for t in toks if 3<=len(t)<=12}
    row=[p.parent.name, str(len(toks))]
    for n,w in B.items():
        row.append(f'{n} {sum(x in toks for x in w)/len(w):.1%} (decoy {sum(x in toks for x in decoy(w))/len(w):.1%})')
    print(' | '.join(row))
