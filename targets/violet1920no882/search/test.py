from pathlib import Path
import sys,csv,json
f=json.loads(Path("frozen.json").read_text())
scores={int(r['trial']):float(r['score']) for r in csv.DictReader(open('scores.tsv'),delimiter='\t')}
rows=list(csv.reader(open(sys.argv[1]),delimiter='\t'))
assert sorted(scores)==list(range(10))==sorted(int(r[1]) for r in rows)
for name,t,w,score,key,p,gaps,edits in rows:
 assert abs(float(score)-scores[int(t)])<1e-6
 if int(t):continue
 wire=Path('streams/'+name+'.txt').read_text().strip()
 k=list(map(int,key.split(',')))
 assert sorted(k)==list(range(25)) and wire==f['anchored_input'] and k==f['key'] and p==f['reading']
 a=list(enumerate(wire,1))
 for i,d in reversed(list(enumerate([195,371,385,399,413]))):
  j=d+int(edits[i])
  if i in [0,4]:print('excluded',a.pop(j))
  else:a.insert(j,(None,'?'))
 for pos in sorted(map(int,gaps.split(',')),reverse=True):a[5*pos:5*pos]=[(None,'?')]*5
 assert [j for j,c in a]==f['source_indices']
 assert ''.join(c for j,c in a)==f['fitted']==''.join(p[k.index(m)::25] for m in range(25))
print('verified all ten fits and all 494 fitted positions, including excluded and added cells')
