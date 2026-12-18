from layout import *
from pathlib import Path
import csv
def J(n):return json.loads(Path(n+'.json').read_text())
a=J('layout')['photo']['overlap']['perm']
assert a['observed']==17 and a['tail']==27 and a['total']==362880
assert abs(a['mean']-70/9)<1e-8
assert J('windows')['photo']['scanning']['tail_for_observed']==828
assert J('windows')['feuilles']['scanning']['tail_for_observed']==598
assert J('robust')[0][1]['tail']==5
assert max(x['tail']for x in J('robust')[0][2:])==27
assert min(x['tail']for x in J('robust')[0][2:])==2
for (T,V),z,y,date in zip(variants(),J('tags'),J('within'),J('dates'),strict=True):
 assert z['full_strict']['max_pairs']==3
 assert z['full_any']['max_pairs']==8 and all(5 not in v for v in z['full_any']['edges'].values())
 assert z['year']['left']['maximum']==7 and z['year']['right']['maximum']==8
 assert len(date['starting'])==11
 assert all(c['all_best']==[['1a','1c','1b','1d','2a','2b','2c','3a','3b']] for c in y)
 assert y[0]['best']==y[0]['observed']+1
assert len(J('tags'))==16
assert len(set(sum(p+m,[])))==35 and len(sum(p,[]))==257 and len(sum(m,[]))==25
assert J('cribs')['fr'][0]['normal']['errors_3_removed'][3]==163
for l,k in [('fr',22),('en',20)]:
 assert max(z['homophonic'][0]for d in J('cribs')[l] for z in d.values())==k
for l in ['fr','en','de']:
 z=J('keyed-'+l)
 assert z['arrangements']==14304 and z['alphabets']==58 and z['results']['control']['right']==185
 assert J('grids')['tests'][l]['control']['correct']==185
rows=list(csv.DictReader(open('field_scores.tsv'),delimiter='\t'))
assert len(rows)==276 and sum(r['trial'].startswith('control')for r in rows)==24
print('OK. 282 signes, 16 variantes, 362880 associations, 552 fenêtres, 3 langues.')
