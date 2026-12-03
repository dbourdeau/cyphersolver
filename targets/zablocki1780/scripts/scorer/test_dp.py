import sys, random, itertools; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scorer_A import Stream, align, backtrack
rng=random.Random(1)
def brute(text, vals):
    best=(0,0)
    def rec(i,pos,ch,h):
        nonlocal best
        if i==len(vals):
            best=max(best,(ch,h)); return
        rec(i+1,pos,ch,h)
        v=vals[i]
        if v:
            s=text.find(v,pos)
            while s!=-1:
                rec(i+1,s+len(v),ch+len(v),h+1); s=text.find(v,s+1)
    rec(0,0,0,0); return best
for trial in range(300):
    text=''.join(rng.choice('ab') for _ in range(rng.randint(3,12)))
    vals=[''.join(rng.choice('ab') for _ in range(rng.randint(0,3))) for _ in range(rng.randint(1,6))]
    st=Stream(text); c,h,gs=align(st,vals,keep=True)
    assert (c,h)==brute(text,vals),(text,vals,(c,h),brute(text,vals))
    sp=backtrack(st,vals,gs)
    # check chain valid
    last=0; cc=0; hh=0
    for v,s in zip(vals,sp):
        if s: assert s[0]>=last and text[s[0]:s[1]]==v; last=s[1]; cc+=len(v); hh+=1
    assert (cc,hh)==(c,h)
print('brute-force check of A4 DP and backtrack: 300 random cases OK')
