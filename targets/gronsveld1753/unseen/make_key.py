"""KEY.tsv = rebuilt key of gronsveld1753 (commit abe265e46) + key of gronsvelt1754 (Dudout), nothing else. Run once before the freeze."""
import csv,pathlib,re
T=pathlib.Path(__file__).resolve().parents[2]/'wt/targets'
K={}
for r in csv.DictReader(open(T/'gronsveld1753/key.tsv'),delimiter='\t'):
    t={'824^':'A',"348'":'B',"821'''":'C','word list':'W'}[r['table']]
    K[t,r['code']]=(r['value'],'gronsveld1753: '+r['source'])
def conv(g):
    m=re.fullmatch(r"('{1,3}|\^|v|=|:)?(\d+)(~?)",g)
    if not m: return None
    p={'=':'-',None:''}.get(m[1],m[1]); return m[2]+p+('_' if m[3] else '')
skip=[]
for r in csv.DictReader([l for l in open(T/'gronsvelt1754/key.tsv') if l[0]!='#'],delimiter='\t'):
    for g in r['group'].split('|'):
        c=conv(g)
        if not c or not r['value']: skip.append(g); continue
        t='C' if c.isdigit() and int(c)<230 else 'W'
        if (t,c) in K:
            if K[t,c][0]!=r['value'].split('|')[0]: skip.append((t,c,K[t,c][0],r['value']))
            continue
        K[t,c]=(r['value'],'gronsvelt1754')
with open('KEY.tsv','w') as f:
    f.write('table\tcode\tvalue\tfrom\n'); [f.write(f'{t}\t{c}\t{v}\t{s}\n') for (t,c),(v,s) in sorted(K.items(),key=lambda x:(x[0][0],int(re.match(r'\d+',x[0][1])[0]),x[0][1]))]
import collections; print(collections.Counter(t for t,_ in K),'not taken over:',skip)
