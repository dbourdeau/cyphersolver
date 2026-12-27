"""Write key v2 in the holdout tool's format (code TAB value): letters and nulls of key/key_v2.tsv, the null range
expanded number by number; name codes left out (they act as breaks for the lex metric, in the real key and the controls alike).
Usage: python3 mk_holdout_key.py <targets/flemming1716/key/key_v2.tsv> <out>"""
import csv,sys
src,out=sys.argv[1:3]; rows=[]
for r in csv.DictReader(open(src,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    n,k,v=r['number'],r['kind'],r['value']
    if k=='code': continue
    if '-' in n:
        a,b=map(int,n.split('-')); rows+= [(str(i),'') for i in range(a,b+1)]
    else: rows.append((n,'' if k=='null' else v))
with open(out,'w',encoding='utf-8') as f:
    f.write('# key v2 of targets/flemming1716 (19 Dec 2026), letters and nulls only, null range expanded; codes left out\n')
    for n,v in rows: f.write(f'{n}\t{v}\n')
print(len(rows),'rows')
