"""Compare literal reserve rows with order 18. No insertions from the proposed reading."""
import random, statistics
from pathlib import Path
PRINT='ievveatsalamizakpungernsnaselennymipunktamipoobestoronyshosseisevernyiberegchudskogo'
def lcs(s):
    bits=0
    for ch in s:
        u=bits|masks.get(ch,0)
        bits=u & ~(u-((bits<<1)|1))
    return bits.bit_count()
masks={c:sum(1<<i for i,x in enumerate(PRINT) if x==c) for c in set(PRINT)}
def run(rows,seed=9561):
    rng=random.Random(seed)
    observed=lcs(''.join(rows))
    null=[]
    for _ in range(2000):
        order=rng.sample(range(21),21)
        null.append(lcs(''.join(row[j] for row in rows for j in order)))
    mu=statistics.mean(null)
    sd=statistics.pstdev(null)
    print('LCS',observed,len(PRINT),'mean %.3f sd %.3f max %d z %+.2f ge %d/2000'%(mu,sd,max(null),(observed-mu)/sd,sum(x>=observed for x in null)))
if __name__=='__main__':
    import replay
    plain=replay.decode('original.txt')[0]
    run([plain[i:i+21] for i in range(294,420,21)])
