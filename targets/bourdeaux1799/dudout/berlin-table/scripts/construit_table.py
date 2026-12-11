import sys,os,re,glob,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','scripts'))
from table_v3 import canon
# construit_table.py SORTIE.tsv T363.tsv ALIGN1.tsv [ALIGN2.tsv ...]   (règle de PREREG-BERLIN)
# Attestation = ligne d'alignement HIGH/MED (code sans '?', valeur canon non vide) ou entrée T363 (une « lettre » T363).
# Valeur retenue = la plus attestée (égalité -> LOW). HIGH : n>=2, >=2 lettres, n/N>=0,8 ; MED : n/N>0,5 ; LOW sinon.
out,t363=sys.argv[1],sys.argv[2]; A=collections.defaultdict(list)
for l in open(t363,encoding='utf-8'):
    q=l.rstrip('\n').split('\t')
    if q[0]=='code' or len(q)<2: continue
    v=canon(q[1])
    if v: A[q[0]].append((v,'T363'))
for a in sys.argv[3:]:
    let=os.path.basename(a).split('-align')[0]
    for l in open(a,encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if len(p)<6 or p[0]=='pos': continue
        code,val,conf=p[3].strip(),p[4],p[5].strip().upper()
        if conf not in ('HIGH','MED') or not re.match(r'^\d{1,3}[=\-~v:+.^"]?$',code): continue
        v=canon(val)
        if v: A[code].append((v,let))
nb=collections.Counter()
with open(out,'w',encoding='utf-8') as f:
    f.write('code\tvaleur\tclasse\tn\tN\tlettres\tconflits\n')
    for code in sorted(A,key=lambda c:(int(re.match(r'\d+',c).group()),c)):
        cnt=collections.Counter(v for v,_ in A[code]); N=sum(cnt.values()); mc=cnt.most_common()
        best,n=mc[0]; tie=len(mc)>1 and mc[1][1]==n
        lets=sorted({l for v,l in A[code] if v==best})
        if tie: k='LOW'
        elif n>=2 and len(lets)>=2 and n/N>=0.8: k='HIGH'
        elif n/N>0.5: k='MED'
        else: k='LOW'
        nb[k]+=1
        f.write('%s\t%s\t%s\t%d\t%d\t%s\t%s\n'%(code,best,k,n,N,','.join(lets),'; '.join('%s:%d'%x for x in mc[1:])))
print(dict(nb),'codes',sum(nb.values()))
