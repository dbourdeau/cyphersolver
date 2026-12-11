# Check of issue #1520 (8 Dec 2026): edge-glyph MI within lines vs across line breaks inside paragraphs, ZL locus P.
# Usage: python d1_linebreak.py data/ZL3b-n.words.tsv
import csv,random,math,collections,sys
rows=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
rows=[r for r in rows if r['locus_type']=='P']
def mi(pairs):
    n=len(pairs);a=collections.Counter(x for x,_ in pairs);b=collections.Counter(y for _,y in pairs);c=collections.Counter(pairs)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
within=collections.defaultdict(list);across=collections.defaultdict(list)
prev=None
for r in rows:
    w=[t for t in r['line_words'].split() if t.isalpha()]
    if not w: prev=None;continue
    L=r['lang']
    for i in range(len(w)-1): within[L].append((w[i][-1],w[i+1][0]))
    if prev is not None and r['para_start']!='1' and prev[0]==r['folio']:
        across[L].append((prev[1][-1],w[0][0]))
    prev=(r['folio'],w[-1]) if r['para_end']!='1' else None
random.seed(1)
def excess(d):
    obs=mi([p for L in d for p in d[L]]);nulls=[]
    for _ in range(100):
        s=[]
        for L,ps in d.items():
            ys=[y for _,y in ps];random.shuffle(ys);s+=[(x,y) for (x,_),y in zip(ps,ys)]
        nulls.append(mi(s))
    return obs,sum(nulls)/len(nulls),sum(len(v) for v in d.values())
w=excess(within);a=excess(across)
print('within obs %.3f null %.3f n %d excess %.3f'%(w[0],w[1],w[2],w[0]-w[1]))
print('across obs %.3f null %.3f n %d excess %.3f'%(a[0],a[1],a[2],a[0]-a[1]))
print('retained %.3f'%((a[0]-a[1])/(w[0]-w[1])))
