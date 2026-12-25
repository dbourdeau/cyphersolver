"""Derive the letter table from the glossed runs of the first copy. Usage: python3 derive.py copy_A.tsv"""
import csv, sys, collections
def norm(g): return g.lower().replace('ij','i').replace('y','i').replace('j','i').replace(' ','')
def runs(path):
    out=[]
    for r in csv.DictReader(open(path,encoding='utf-8'),delimiter='\t'):
        c=r['cipher'].split(); g=norm(r['gloss'] or '')
        if len(c)==len(g) and g.isalpha() and all(int(x.strip('?'))<100 for x in c):
            out.append((r['view'],c,g))
    return out
def table(rs):
    v=collections.defaultdict(collections.Counter)
    for _,c,g in rs:
        for n,l in zip(c,g):
            if not n.endswith('?'): v[int(n)][l]+=1
    return v
def key(rs): return {n:c.most_common(1)[0][0] for n,c in table(rs).items()}
if __name__=='__main__':
    t=table(runs(sys.argv[1])); print('number\tletter\ttimes\tother')
    for n in sorted(t):
        m=t[n].most_common(); print(n,m[0][0],m[0][1],';'.join(f'{a}x{b}' for a,b in m[1:]),sep='\t')
