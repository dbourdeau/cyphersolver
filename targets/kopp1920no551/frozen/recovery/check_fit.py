from pathlib import Path
import csv,json,sys,hashlib
path=Path(sys.argv[1]);run=Path(sys.argv[2])
rows=list(csv.reader(run.open(),delimiter='\t'))
vals={int(r['trial']):float(r['score']) for r in csv.DictReader((path/'scores.tsv').open(),delimiter='\t')}
assert len(rows)==len(vals) and set(vals)==set(int(x[1]) for x in rows)
for name,t,w,score,key,p in rows:
 assert abs(float(score)-vals[int(t)])<1e-5,(name,t,score,vals[int(t)])
 if int(t):continue
 assert key==','.join(str(i) for i in json.loads((path.parents[1]/'key.json').read_text())['wire_block_for_each_plain_column_zero_based'])
 assert p==(path/'fitted.txt').read_text().strip()
 readout=sorted(range(int(w)),key=list(map(int,key.split(','))).__getitem__)
 assert ''.join(p[j::int(w)] for j in readout)==(path/'streams'/(name+'.txt')).read_text().strip()
 print(name,'all',len(vals),'fits verified, key and inverse exact')
