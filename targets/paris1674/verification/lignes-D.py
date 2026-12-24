import collections,random,re
rows=[l.rstrip('\n').split('\t') for l in open('comparaison-ABC.tsv')][1:]
L=collections.OrderedDict()
for r in rows: L.setdefault((r[0],re.sub(r'(L\d+)[a-z]',r'\1',r[1])),[]).append(r)
need=set(k for k,v in L.items() if any(r[7]=='non' for r in v)); pos=collections.Counter(); ec=set()
for l in open('lecture-suite-AVANT.tsv'):
    a=l.rstrip('\n').split('\t')
    if a[0]=='piece': continue
    n=len(a[2].split('.')); rg=range(pos[a[0]],pos[a[0]]+n); pos[a[0]]+=n
    if 'ecart de lettre' in a[6]:
        # ordre des mots de 0053 : rejets L14c placés après L15, retrouvé par les nombres
        rr=[r for r in rows if r[0]==a[0]]
        if a[0]=='0053':
            j=[r for r in rr if r[1]=='L14c']; rr=[r for r in rr if r[1]!='L14c']; e=max(i for i,r in enumerate(rr) if r[1]=='L15'); rr[e+1:e+1]=j
        for i in rg: ec.add((a[0],re.sub(r'(L\d+)[a-z]',r'\1',rr[i][1])))
rest=[k for k in L if k not in need|ec]; random.seed(20261223); t=set(random.sample(rest,round(len(rest)/3)))
o=open('lignes-D.tsv','w'); o.write('piece\tligne\tmotif\n')
for k in L:
    if k in need|ec|t: o.write(f"{k[0]}\t{k[1]}\t{'non fixe' if k in need else 'ecart' if k in ec else 'temoin'}\n")
print(len(L),len(need),len(ec-need),len(t))
for p in dict.fromkeys(k[0] for k in L): print(p,' '.join(k[1] for k in L if k[0]==p and k in need|ec|t))
