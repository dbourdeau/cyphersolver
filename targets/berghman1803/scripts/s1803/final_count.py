"""final_count.py SOURCE : count Berranger's letter three ways.
(1) frozen single run (SYSTEM_AMEN as frozen 25 Dec): key from A through the whole letter.
(2) key by itself with the slip rule (rule and penalty given on the command line): the path is chosen on the lexicon alone, without the Translaat.
    A word counts if its decode is a lexicon word; a 1-letter word counts only if no slip falls on it or on the next word.
(3) agreement with the clear texts once the slips found by aligning the Translaat (words/S1803_slips/align1.tsv) are marked - reported separately, not a read count.
usage: final_count.py SOURCE RULE LAM OUT.tsv"""
import sys,re
sys.path.insert(0,'scripts/s1803'); from ruletest import load,dec,LEX,AMEN
from ruletest_global import best
L=load(sys.argv[1]); rule=sys.argv[2]; lam=float(sys.argv[3])
seq=[a for line in L for a in line]
# (1) single run, alternatives chosen to maximise words (same beam idea, phase forced)
p1=best(L,AMEN,'R0',0)
p2=best(L,AMEN,rule,lam)
def cnt(p):
    n=0;rows=[]
    for i,x in enumerate(p):
        li,a,q,o,g,r=x
        nxt_r=p[i+1][5] if i+1<len(p) else 0
        single=(len(o)==1 and o in LEX and not r and not nxt_r)
        ok=g or single; n+=ok; rows.append((i+1,li,a,q,o,ok,r))
    return n,rows
n1,r1=cnt(p1); n2,r2=cnt(p2)
print('words',len(seq),'| frozen single run',n1,'| key + slip rule',rule,lam,n2,'| slips at',[x[0] for x in r2 if x[6]])
with open(sys.argv[4],'w') as f:
    f.write('n\tline\tcipher\tphase\tdecode\tread\tslip_before\tsingle_run_decode\tsingle_run_read\n')
    for a,b in zip(r2,r1): f.write('\t'.join(map(str,[a[0],a[1],a[2],a[3],a[4],int(a[5]),a[6],b[4],int(b[5])]))+'\n')
