"""eBL dump: fragments sharing rare sign n-grams (3-5 signs) with a given tablet. siblings.py dump ID"""
import json,sys,collections
d=json.load(open(sys.argv[1],encoding='utf8')); T=sys.argv[2]
def grams(f,n):
    s=set()
    for l in (f.get('signs') or '').split('\n'):
        w=l.split()
        for i in range(len(w)-n+1):
            g=tuple(w[i:i+n])
            if 'X' not in g and len(set(g))>1: s.add(g)
    return s
t=next(f for f in d if f['_id']==T)
for n in (5,4,3):
    df=collections.Counter(); G=[]
    want=grams(t,n)
    for f in d:
        g=grams(f,n)&want; df.update(g)
        if g and f['_id']!=T: G.append((f,g))
    r=sorted(((sum(1/df[x] for x in g),len(g),f['_id'],(f['description'] or '')[:80].replace('\n',' '),[' '.join(x) for x in g][:3]) for f,g in G),reverse=True,key=lambda x:x[:2])
    print('n',n,'grams',len(want),'others',len(G))
    for x in r[:12]: print('  ',x)
