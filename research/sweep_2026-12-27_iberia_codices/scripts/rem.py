import sys,glob
d={l.strip() for l in open('done.txt')}
R={}
for t in glob.glob('cat/tt_early*.tsv'):
    for l in open(t,encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        if len(f)>5 and f[1].startswith('PT/TT/'): R[f[0]]=f
r=[f for f in R.values() if f[1].replace('PT/TT/','').replace('/','_') not in d]
print(len(R),len(r))
for f in sorted(r,key=lambda f:str(f[2])): print(f[1],f[2],f[4],f[5][:50],sep=' | ')
