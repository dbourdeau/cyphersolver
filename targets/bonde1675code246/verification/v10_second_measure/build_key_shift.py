#!/usr/bin/python3 -I
"""Construit key_v10_shift.tsv à partir de KEY_v10.tsv (inchangée). Règle de décalage fixée sur la CLÉ D'APPRENTISSAGE
(training_key.tsv, 113R L01-L18 + 114L), jamais sur H :
  codes 9-32 -> v10[n+10] ; 33-160 -> v10[n+9] ; 161-169 -> v10[168+(n-161)%3] (å ä ö) ; autres : pas de valeur.
Normalisation orthographique (v10 n'a pas de v, notre apprentissage n'a pas de w) : w -> v.
Les lignes de v10 dont la valeur est un commentaire entre crochets (tier W) sont ignorées."""
import os,sys
D=os.path.dirname(os.path.abspath(__file__))
v10={}
for l in open(os.path.join(D,'KEY_v10.tsv'),encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    f=l.rstrip('\n').split('\t')
    v10[int(f[0])]=f[1].strip()
def mapn(n):
    if 9<=n<=32: return n+10
    if 33<=n<=160: return n+9
    if 161<=n<=169: return 168+(n-161)%3
out=[]
for n in range(1,400):
    m=mapn(n)
    if m is not None and m in v10 and not v10[m].startswith('['):
        out.append((n,v10[m].replace('w','v'),m))
with open(os.path.join(D,'key_v10_shift.tsv'),'w',encoding='utf8',newline='\n') as f:
    f.write('# KEY_v10 (McBratney, md5 f780c0f3) decalee: code_113R -> code_v10 (3e col.); regle fixee sur training_key.tsv; w->v\n')
    for n,v,m in out: f.write(f'{n}\t{v}\tv10:{m}\n')
print(len(out),'codes')
