"""python scripts/check.py   -> counts for the runs and the key table (key.tsv), both made from runs.tsv"""
import pathlib,collections
H=pathlib.Path(__file__).resolve().parent.parent
R=[l.rstrip('\n').split('\t') for l in open(H/'runs.tsv',encoding='utf8') if l[0]!='#']
runs={r[0]:[t.split('=') for t in r[2].split()] for r in R}
new=('E2','F2','M2'); K=collections.defaultdict(lambda:collections.defaultdict(list))
for i,t in runs.items():
    for n,v in t:
        if v!='.': K[n][v.rstrip('?')].append(i+('?' if '?' in v else ''))
G=[(i,n,v) for i,t in runs.items() if i not in new for n,v in t if v!='.']
val=collections.defaultdict(set); [val[n].add(v.rstrip('?')) for i,n,v in G]
print('glossed runs:',len(G),'signs,',len(val),'different numbers,',sum(len(v) for v in val.values()),'number=value pairs')
occ=collections.Counter((n,v) for i,n,v in G if '?' not in v); print('signs whose value comes back elsewhere in the glossed runs:',sum(c for c in occ.values() if c>1))
print('one value:',sum(len(v)==1 for v in val.values()),' more than one:',sum(len(v)>1 for v in val.values()))
for i in new:
    t=runs[i]; sure=[x for x in t if x[1]!='.' and '?' not in x[1]]; att=[x for x in sure if x[1] in val[x[0]]]
    print(i,len(t),'signs; read',len(sure),'; doubtful',sum('?' in v for n,v in t),'; open',sum(v=='.' for n,v in t),'; read with a value from the glossed runs',len(att),'; new values',[x for x in sure if x not in att])
key=lambda n:(int(n) if n.isdigit() else 999,n)
with open(H/'key.tsv','w',encoding='utf8',newline='\n') as f:
    f.write('number\tvalues (runs; ? = not sure)\n')
    for n in sorted(K,key=key): f.write(n+'\t'+'; '.join(f"{v} ({', '.join(w)})" for v,w in K[n].items())+'\n')
