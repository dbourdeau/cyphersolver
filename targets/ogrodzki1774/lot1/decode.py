import csv,sys,re
K={r['code']:r['value'] for r in csv.DictReader(open('../key/key_spa_v5.tsv'),delimiter='\t')}
def d(g):
    g=g.rstrip('?'); c,_,s=g.partition('_'); v=K.get(c)
    if v is None: return '·'
    n=' abcdef'.index(s) if s else 0
    return v[:len(v)-n] if n else v
for f in sys.argv[1:]:
    print('##',f)
    for l in open(f):
        if l.strip() and l[0]!='#':
            a,*g=l.split(); print(a,' '.join(d(x) for x in g))
