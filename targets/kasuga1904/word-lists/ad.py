import sys, re, random, unicodedata, pathlib, bisect
exec(pathlib.Path(sys.argv[3]).read_text().split("B={'book1'")[0])
def decoy(w,r):
    v=[i for i,c in enumerate(w) if c in 'aeiou']; i=r.choice(v) if v else 0
    return w[:i]+r.choice([c for c in 'aeiou' if c!=w[i]])+w[i+1:]
def cov(ws,s):
    r=random.Random(7); return sum(w in s for w in ws)/len(ws), sum(decoy(w,r) in s for w in ws)/len(ws)
B1=key('key.tsv'); B2=key('key2.tsv')
lieb=toks('liebersstandard00liebgoog'); allport=set().union(*(toks(d.name) for d in L.iterdir() if d.is_dir() and not d.name.startswith('.') and 'diccion' in d.name))
codes=set().union(*(toks(d.name) for d in L.iterdir() if d.is_dir() and not d.name.startswith('.') and 'diccion' not in d.name))
for lab,ws in (('book1 a-d',[w for w in B1 if w[0] in 'abcd']),('book1 e-t',[w for w in B1 if w[0] not in 'abcd']),('book2',B2)):
    for n,s in (('Lieber',lieb),('all code lists',codes),('all Portuguese dict.',allport),('everything',codes|allport)):
        c,d=cov(ws,s); print(f'{lab} ({len(ws)}) in {n}: {sum(w in s for w in ws)} = {c:.1%}, decoy {d:.1%}')
full=codes|allport
print('book1 not found anywhere, by initial group a-d:',' '.join(w for w in B1 if w not in full and w[0] in 'abcd'))
print('book1 not found e-t:',' '.join(w for w in B1 if w not in full and w[0] not in 'abcd'))
print('book2 not found:',' '.join(w for w in B2 if w not in full))
