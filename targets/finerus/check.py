"""Check the three original inputs, 51 spans, 33 counted words and saved control scores."""
from pathlib import Path
import re, csv, sys, importlib.util
base=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('page_replay', base/'replay.py')
rp=importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)
def read(n):
    return (base/n).read_text(encoding='utf8')
def words(n):
    return read(n).split()
rows=list(csv.DictReader(read('word-table.tsv').splitlines(),delimiter='\t'))
assert rp.literal()==read('literal.txt')
assert len(rows)==len(words('reading.txt'))==len(words('cipher.txt'))==51
for ref in ['first','A','B']:
    original=re.findall('[a-zåäö]+',read('evidence/'+ref+'.txt').lower())
    assert original==[r[ref] for r in rows]
for i,r in enumerate(rows):
    v=r['output']
    assert int(r['number'])==i+1
    assert r['collation']==words('cipher.txt')[i] and v==words('literal.txt')[i]
    assert r['reading']==words('reading.txt')[i]
    assert int(r['exact'])==int('[' not in r['reading'])
    if int(r['exact']):
        assert '?' not in v and r['reading']==v
        assert r['collation'] in [r[k] for k in ('first','A','B')]
scores=[float(l.split()[1]) for l in read('evidence/trials.tsv').splitlines()]
assert len(scores)==100 and scores[0]==float(words('evidence/first-output.txt')[0])
assert scores[0]>max(scores[1:])
n=sum(int(r['exact']) for r in rows)
assert n==33
support=[sum(r['collation']==r[k] for k in ('first','A','B')) for r in rows if int(r['exact'])]
assert [support.count(k) for k in (3,2,1)]==[12,10,11]
print('Exact words',n,'of',len(rows),'with',len(rows)-n,'holes')
print('First score',scores[0],'best of 99 shuffled refits',max(scores[1:]))
