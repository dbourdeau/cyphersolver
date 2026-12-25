import re,os
R={('T1.07',2):'89',('T1.07',7):'84',('T4.07',5):'47'}  # index among tokens (0-based); all other settled places = copy A
o=[]
for l in open('transcriptions/groupes-A.txt'):
    p=l.split()
    if not p: continue
    i,t=p[0],[x.rstrip('?') for x in p[1:]]
    for (k,n),v in R.items():
        if k==i: assert t[n] in('59','54','41'),(i,t[n]); t[n]=v
    o.append(' '.join([i]+t))
for f,c in(('transcriptions/groupes.txt','\n'.join(o)+'\n'),('transcriptions/clairs.txt',open('transcriptions/clairs-B.txt').read().replace('por lo','por lo[?]'))):
    assert not os.path.exists(f); open(f,'w').write(c)
