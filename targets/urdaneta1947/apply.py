import csv,bisect,sys
from pathlib import Path
B=str(Path(__file__).resolve().parent.parent/'dealba1948')+'/'
d={}
def add(g,w,s):
    d.setdefault(g,[]).append((w,s))
for f in ('worksheets.tsv','key.tsv'):
    rd=csv.reader(open(B+f),delimiter='\t'); next(rd)
    for r in rd:
        if len(r)>=3: add(r[0],r[1],f+':'+r[2])
rd=csv.reader(open('pairs_49.tsv'),delimiter='\t'); next(rd)
for r in rd: add(r[0],r[1],'p'+r[2])
ks=sorted(k for k in d if '+' not in k)
for t in "FOKUZ RALIS BECOX FABOR LAMOT GAMEL TABEN".split():
    print('==',t,'direct:',d.get(t))
    i=bisect.bisect_left(ks,t)
    lo=[k for k in ks[:i] if k!=t][-2:]; hi=[k for k in ks[i:] if k!=t][:2]
    print('   avant :',[(k,d[k][0][0]) for k in lo]); print('   apres :',[(k,d[k][0][0]) for k in hi])
