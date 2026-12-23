import collections,json
d=collections.defaultdict(collections.Counter)
for l in open('n45-v194.txt'):
    if l[0]=='#':continue
    for t in l.split():
        n,g=t.split(':')
        if '?' in n or g in '-?':continue
        d[n][g]+=1
k={n:c.most_common(1)[0][0] for n,c in sorted(d.items())}
json.dump(k,open('cle-v194.json','x'),indent=0)
for n,c in sorted(d.items()):print(n,dict(c))
