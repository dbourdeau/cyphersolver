"""Key completion on all segments. Same alignment as rebuild.py, but each segment is aligned with counts taken from the OTHER segments
(so a chance pairing cannot confirm itself). usage: PYTHONPATH=frozen python3 complete.py segments_final.tsv key_numbers.tsv
key.tsv then has the hand-set values named in NOTES.md."""
import sys,math
from collections import Counter,defaultdict
sys.argv=[sys.argv[0],sys.argv[1],'x',sys.argv[2]]
import rebuild as R
S=R.S; N,al=R.em(S); f=Counter(''.join(s[3] for s in S)); z=sum(f.values())
for _ in range(40):
    old=al; al=[]
    for q,s in enumerate(S):
        M=defaultdict(Counter)
        for r2,r in enumerate(old):
            if r2!=q:
                for x,l,_ in r: M[x][l]+=1
        def P(x,l):
            n=M[x];T=sum(n.values());pr=.15 if l=='' else .85/26   # uniform: a frequency prior turned rare letters (v, k, u) into nulls
            return (n[l]+pr)/(T+1)
        al.append(R.align(s[2],s[3],P))
    if al==old: break
C=defaultdict(Counter)
for r in al:
    for x,l,_ in r: C[x][l]+=1
o=open(sys.argv[3],'w'); o.write('code\tkind\tvalue\tgrade\tattested\n'); g=Counter()
for x in sorted(C,key=int):
    n=C[x];T=sum(n.values());l,c=n.most_common(1)[0]
    G='single' if T==1 else 'sure' if c>=2 and c/T>=.8 else 'open'
    g[(G,'null' if l=='' else 'letter')]+=1
    o.write(f"{x}\t{'null' if l=='' else 'letter'}\t{l}\t{G}\t{' '.join((a or 'null')+':'+str(b) for a,b in n.most_common())}\n")
print(dict(g))
for s,r in zip(S,al): print(s[0],s[3],' '.join(f'{x}={l or "-"}' for x,l,_ in r))
