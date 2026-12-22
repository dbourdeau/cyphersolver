"""NUMBERS_papers.tsv: every group changed on 21 Dec 2026, with who read it."""
from pathlib import Path
import csv,json
H=Path(__file__).resolve().parent.parent
b='RULE_NUMBERS.md, reader C'
N=[('0053L','6','26','228','238',b),('0056R','2','19','228','238',b),('0056R','3','23','160','180',b+' ({180|280})'),('0056R','4','17','228','238',b),('0058L','4','1','x260','x210',b),('0058L','8','39','{36|363|368}','363',b),('0068R','5','35','259','239',b),('0068R','7','0','229','339',b+' ({339|239})'),('0068R','10','15','229','239',b)]
b='RULE_LOOKS.md, reader C'
N+=[('0110R','1','7','x210','x218',b),('0110R','2','14','x217','x212',b),('0110R','2','41','x218','x208',b),('0088R','3','18','x260','x210',b),('0088R','3','33','x216','x218',b)]
Q=H/'settle/CALLS_Q.tsv'
if Q.exists():
    call={r[0]:r for r in csv.reader(open(Q),delimiter='\t',quoting=csv.QUOTE_NONE)}
    loc=json.load(open(H/'settle/LOC_Q.json'))
    for q,(pg,r,g,old) in loc.items():
        c=call[q]; new=c[1].strip()
        if new!=old.lstrip('~'): N.append((pg,r,str(g),old,new,f'RULE_0069.md, judge B1 ({c[2]}), {q}'))
call={r[0]:r for r in csv.reader(open(H/'settle/CALLS_Q3.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
for q,(pg,r,g,old) in json.load(open(H/'settle/LOC_Q3.json')).items():
    c=call[q]
    if c[2]!='open' and c[1]!=old: N.append((pg,r,str(g),old,c[1],f'RULE_LOOKS.md second set, judge B1 ({c[2]}), {q}'))
N.append(('0110R','2','138','{~34|~94}','~34','both readings are of a number the clerk deleted: dropped either way'))
# one group may have been changed twice: keep one row, first value -> last value
D={}
for x in N:
    k=x[:3]
    D[k]=(*k,D[k][3],x[4],D[k][5]+'; '+x[5]) if k in D else x
N=list(D.values())
(H/'pkg/reading/NUMBERS_papers.tsv').write_text('page\trun\tgroup\tbefore\tnow\trule and reader\n'+''.join('\t'.join(x)+'\n' for x in N))
