import sys, os, glob
sys.path.insert(0,'.')
from lang import lm
from collections import Counter, defaultdict

STREAM = "49576802987862070497631764978795493076497659407659407621870162548754928187675131495754876951N82N387540978828712981764028307516"
PAIRS = [STREAM[i:i+2] for i in range(0, len(STREAM)-1, 2)]

# build normalized corpus (no spaces), keep ñ folded as lm does
texts=[]
for f in sorted(glob.glob('corpus/g*.txt')):
    raw=open(f,encoding='utf-8',errors='ignore').read()
    texts.append(lm.norm(raw,'modern',spaces=False))
corpus=''.join(texts)
print("corpus chars:",len(corpus))

def consistent(plain, syms):
    m={}
    for ch,s in zip(plain,syms):
        if s in m:
            if m[s]!=ch: return False
        else: m[s]=ch
    return True

def search(win_start, win_len, min_distinct=5):
    syms=PAIRS[win_start:win_start+win_len]
    if len(set(syms))<min_distinct: return []
    hits=[]
    # index corpus by first two letters pattern? brute force over 6M is ok in chunks with early exit
    # Use the most frequent symbol in window: its letter must repeat at its positions
    pos=defaultdict(list)
    for i,s in enumerate(syms): pos[s].append(i)
    # choose symbol with most occurrences to anchor
    anchor=max(pos.values(), key=len)
    a0=anchor[0]
    for start in range(0, len(corpus)-win_len):
        base=start-a0
        if base<0: continue
        ch=corpus[start]
        ok=True
        for p in anchor:
            if corpus[base+p]!=ch: ok=False; break
        if not ok: continue
        cand=corpus[base:base+win_len]
        if consistent(cand,syms):
            hits.append((base,cand))
    return hits

for (a,b) in [(18,10),(0,20),(14,20),(20,7),(40,15),(0,15),(30,20),(43,20)]:
    hits=search(a,b-a if b>a else b)
    print(f"window {a}-{b}: {len(hits)} hits")
    for h in hits[:15]: print("   ",h)
