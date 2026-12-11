import sys,collections
# table_v2.py OUT.tsv ALIGN... — règle PREREG-L0109 : mot entier ; code sans '?' ; valeur retenue si >=1 HIGH
# ou >=2 MED venant d'au moins 2 lettres ; majorité stricte sur les témoins retenus.
out=sys.argv[1]; H=collections.defaultdict(collections.Counter); M=collections.defaultdict(lambda: collections.defaultdict(set)); Mn=collections.defaultdict(collections.Counter)
for a in sys.argv[2:]:
    let=a.split('/')[-1].split('-align')[0]
    for l in open(a,encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if len(p)<6 or p[0]=='pos' or l.startswith('#'): continue
        code,val,conf=p[3].strip(),p[4].strip().lower(),p[5].strip().upper()
        if code.endswith('?') or not val or val.startswith('<') or '?' in val or '-' in val or ' ' in val: continue
        if conf=='HIGH': H[code][val]+=1
        elif conf=='MED': Mn[code][val]+=1; M[code][val].add(let)
n=0
with open(out,'w',encoding='utf-8') as f:
    f.write('code\tvaleur\tn\tregle\n')
    for code in sorted(set(H)|set(Mn)):
        keep=collections.Counter()
        for v in set(H[code])|set(Mn[code]):
            if H[code][v]>=1 or (Mn[code][v]>=2 and len(M[code][v])>=2): keep[v]=H[code][v]+Mn[code][v]
        if not keep: continue
        mc=keep.most_common()
        if len(mc)>1 and mc[0][1]<=sum(x[1] for x in mc[1:]): continue
        f.write('%s\t%s\t%d\t%s\n'%(code,mc[0][0],mc[0][1],'H' if H[code][mc[0][0]] else 'M2')); n+=1
print('entrées',n)
