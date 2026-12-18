from layout import *
from collections import defaultdict
import csv
rows=[]
for filename in sorted(Path('.').glob('??[01].*.tsv')):
    lines=[line.strip().split('\t')for line in filename.read_text().splitlines()]
    assert len(lines)==23
    for model,method,trial,z,text in lines:
        actual=text.replace(' ','')
        t=trial.split()[0];correct=chars=nt=n='';symbols=len(set(actual))
        if t.startswith('control'):
            known=Path(t+'.ans').read_text().replace(' ','')
            assert len(known)==len(actual)
            chars=sum(a.isalpha()for a in known);correct=sum(a==b and a.isalpha()for a,b in zip(known,actual))
            nt=sum(a==b for a,b in zip(known,actual));n=len(actual)
            if '0' in model and method=='unique':print(model,trial,correct,'/',chars,nt,'/',n)
        rows.append((model,method,trial,z,symbols,actual.count('#'),actual.count('_'),correct,chars,nt,n))
assert len(rows)==276
with open('field_scores.tsv','w')as f:
 wri=csv.writer(f,delimiter='\t')
 wri.writerow('model method trial score classes digits separators correct_letters letters correct_all total'.split())
 wri.writerows(rows)
