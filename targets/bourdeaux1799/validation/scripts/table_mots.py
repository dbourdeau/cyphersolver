import sys,collections,re
# table_mots.py OUT.tsv ALIGN... : table d'entraînement figée par règle : confiance HIGH/MED ; valeurs mot entier
# (pas d'affixe '-', pas d'espace, pas de '?', pas de <...>) ; code sans '?' ; majorité stricte sur les témoins HIGH/MED.
out=sys.argv[1]; C=collections.defaultdict(collections.Counter); src=collections.defaultdict(list)
for a in sys.argv[2:]:
    for l in open(a,encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if len(p)<6 or p[0]=='pos' or l.startswith('#'): continue
        code,val,conf=p[3].strip(),p[4].strip(),p[5].strip().upper()
        if conf not in ('HIGH','MED') or code.endswith('?') or not val: continue
        if val.startswith('<') or '?' in val or '-' in val or ' ' in val: continue
        C[code][val.lower()]+=1; src[code].append(a.split('/')[-1][:3])
n=0
with open(out,'w',encoding='utf-8') as f:
    f.write('code\tvaleur\tn\ttemoins\n')
    for code in sorted(C):
        mc=C[code].most_common()
        if len(mc)>1 and mc[0][1]==mc[1][1]: continue
        if len(mc)>1 and mc[0][1]<=sum(x[1] for x in mc[1:]): continue
        f.write('%s\t%s\t%d\t%s\n'%(code,mc[0][0],mc[0][1],','.join(sorted(set(src[code]))))); n+=1
print('entrées',n)
