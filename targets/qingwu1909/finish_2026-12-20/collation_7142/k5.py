"""K5 from the hand collation of 7142 (collation_manual_7142.tsv): one row per code read at one or more places from the
period texts (item 10, item 8). Compares with key.tsv, K4 and Jason Yao's key. Writes K5_7142_collation.tsv and k5_compare.txt."""
import csv,collections,sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0,os.path.join(HERE,'..','scripts')); from common import k4, yao, k1_frozen, T, _rows
V={'烟':'煙','于':'於'}; nv=lambda c:V.get(c,c)
rows=list(csv.DictReader(open('collation_manual_7142.tsv',encoding='utf8'),delimiter='\t'))
K5=collections.defaultdict(collections.Counter)
for r in rows:
    if r['class'].startswith('read') and r['source'] in ('B','10','8'): K5[r['code']][r['clear']]+=1
# earlier layers, read from their own files (key.tsv itself now carries K5)
km={}
for r in _rows(os.path.join(T,'data','K2_wu_key.tsv')):
    if r.get('grade')=='I' or list(r.values())[2]=='I': km[r['code']]=(r['char'],'K2-I')
for r in _rows(os.path.join(T,'data','K3_wu_key.tsv')): km[r['code']]=(r['char'],'K3-'+r['support'])
for c,(ch,g) in k1_frozen().items():
    if g in 'AB': km[c]=(ch,'K1-'+g)
K4=k4(); Y=yao(); lines=[]
out=[]
for c in sorted(K5):
    ch,n=K5[c].most_common(1)[0]; old=km.get(c)
    tag='new' if old is None else ('same as '+old[1] if nv(old[0])==nv(ch) else f'CHANGES {old[1]} {old[0]}')
    out.append((c,ch,n,tag))
with open('K5_7142_collation.tsv','w',encoding='utf8') as f:
    f.write('# K5: codes of catalogue 7142 whose character is fixed by the hand collation with the Ministry text (item 10) and the taotai text (item 8); collation_manual_7142.tsv. One row per code; places = body groups read with it.\ncode\tchar\tplaces\tagainst_K1_K3_K2\n')
    for o in out: f.write('\t'.join(map(str,o))+'\n')
lines.append(f"K5 codes {len(out)}: new {sum(o[3]=='new' for o in out)}, same as K1/K3/K2 {sum(o[3].startswith('same') for o in out)}, changing K1/K3/K2 {sum(o[3].startswith('CHANGES') for o in out)}")
lines+= [f'  change: {o}' for o in out if o[3].startswith('CHANGES')]
k5={o[0]:o[1] for o in out}
d=[(c,ch,k5[c]) for c,ch in sorted(K4.items()) if c in k5 and nv(k5[c])!=nv(ch)]
lines.append(f"K4 (41 values): agree {sum(1 for c,ch in K4.items() if c in k5 and nv(k5[c])==nv(ch))}, differ {len(d)}, not in K5 {[c+K4[c] for c in sorted(K4) if c not in k5]}")
lines+= [f'  K4 {c} {a} -> collation {b}' for c,a,b in d]
ya=[c for c in k5 if c in Y and nv(Y[c]['char'])==nv(k5[c])]; yd=[c for c in k5 if c in Y and nv(Y[c]['char'])!=nv(k5[c])]
lines.append(f"Jason Yao's key: shares {len(ya)+len(yd)} codes with K5, agrees on {len(ya)}, differs on {len(yd)} {yd}")
open('k5_compare.txt','w').write('\n'.join(lines)+'\n'); print('\n'.join(lines))
