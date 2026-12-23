import sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from c_load import *
from collections import defaultdict,Counter
toks=[t for k,t in load(sys.argv[1]) if k=='n']
seq=[];cnt=defaultdict(Counter)
for line in open(sys.argv[2],encoding='utf-8'):
    if line.startswith('#'): continue
    f=line.rstrip('\n').split('\t')
    if len(f)<3 or f[1]=='-': continue
    g=[x for x in f[1].split() if x!='[y]']; seq+=g
    lit=f[2]
    # découpe littérale avec digrammes ch/ll si nb groupes < nb lettres
    letters=list(lit)
    if '?' in lit: continue
    if len(letters)!=len(g):
        # essai ll / ch comme une unité
        L=[];i=0
        while i<len(lit):
            if lit[i:i+2] in ('ll',) : L.append('ll'); i+=2
            else: L.append(lit[i]); i+=1
        letters=L
    if len(letters)!=len(g): print('skip',f[0],g,lit); continue
    for a,b in zip(g,letters): cnt[a][b]+=1
print('séquence identique au chiffré :', seq==toks, len(seq), len(toks))
if seq!=toks:
    for i,(a,b) in enumerate(zip(seq,toks)):
        if a!=b: print('diverge',i,a,b,seq[i-3:i+3],toks[i-3:i+3]); break
with open(sys.argv[3],'w') as o:
    o.write('# K0 : nombre -> lettre(s), tirée de la paire p.5-6/p.7 (mots lus littéralement seulement) ; n = occurrences\n')
    for a in sorted(cnt,key=int):
        o.write(f"{a}\t{'/'.join(b for b,_ in cnt[a].most_common())}\t{dict(cnt[a])}\n")
print(open(sys.argv[3]).read())
