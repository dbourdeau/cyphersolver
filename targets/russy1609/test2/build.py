import re,collections
D=collections.defaultdict(collections.Counter)
for l in open('dev.txt'):
    if l[0]=='#' or not l.strip():continue
    for t in l.split('|',1)[1].split():
        k,v=t.rsplit('=',1); D[k][v]+=1
FIX={'sx':'s','ls':'s','f':'0','z':'z'}  # decided before the second test: s inside words; marks at the ends of passages then count as errors
P={}
for l in open('prior.txt'):
    if l[0]!='#':
        for t in l.split():
            k,v=t.rsplit('=',1);P[k]=v
with open('TABLE.tsv','w') as f:
    f.write('sign\tvalue\tn\tother\tsource\n')
    for k,c in sorted(D.items()):
        b=c.most_common()
        f.write(f"{k}\t{FIX.get(k,b[0][0])}\t{b[0][1]}\t{' '.join(f'{a}x{n}' for a,n in b[1:])}\tdev\n")
    for k,v in sorted(P.items()):
        if k not in D: f.write(f'{k}\t{v}\t0\t\tprior\n')
print(len(D),sum(sum(c.values()) for c in D.values()),{k:dict(c) for k,c in D.items() if len(c)>1})
