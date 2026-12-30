"""Measured reading of f. 22r-v under fixed rules (30 Dec 2026). Each line is turned round and covered with pieces of the
chant (chant.txt): a piece is 3 or more signs in a row that match a row of the chant, consonants only (decode.py's
base()), allowing in each piece at most one letter of the chant left out and at most one shape slip from a fixed
list (ሐ for ሠ, ስ for ክ). The same rules are run on the lines as written and on shuffles of the reversed signs.
Usage: python align.py [shuffles]   (default 200)"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decode as d
PB=d.PB; n=len(PB)
SLIP={('ሀ','ሰ'),('ሰ','ሀ'),('ሰ','ከ'),('ከ','ሰ')}   # ሐ/ሠ, ስ/ክ: shape slips (bases)
def eq(a,b): return a==b or (a,b) in SLIP
def piece_ends(b,i):
    """longest piece starting at line pos i: aligned to chant from any start, at most 1 dropped chant letter and 1 slip"""
    best=(0,None)
    for s in range(n):
        if not eq(b[i],PB[s]): continue
        # dfs states (li, ci, drops, slips)
        st=[(i,s,0,1 if b[i]!=PB[s] else 0)]
        while st:
            li,ci,dr,sl=st.pop()
            L=li-i+1
            if L>best[0]: best=(L,s)
            if li+1>=len(b): continue
            for cj,ndr in ((ci+1,dr),(ci+2,dr+1)):
                if cj<n and ndr<=1 and eq(b[li+1],PB[cj]):
                    nsl=sl+(b[li+1]!=PB[cj])
                    if nsl<=1: st.append((li+1,cj,ndr,nsl))
    return best
def cover(s,k):
    b=''.join(map(d.base,s)); dp=[0]*(len(b)+1); ch=[None]*(len(b)+1)
    for i in range(len(b)-1,-1,-1):
        dp[i]=dp[i+1]; ch[i]=None
        L,st=piece_ends(b,i)
        for l in range(k,L+1):
            if l+dp[i+l]>dp[i]: dp[i]=l+dp[i+l]; ch[i]=(l,st)
    out=[];i=0
    while i<len(b):
        if ch[i]: out.append((i,ch[i][0],ch[i][1])); i+=ch[i][0]
        else: i+=1
    return dp[0],out
L=list(d.lines()); rev=[t[::-1] for _,t in L]; fwd=[t for _,t in L]
N=sum(map(len,rev))
for k in (2,3,4):
    tr=sum(cover(s,k)[0] for s in rev); tf=sum(cover(s,k)[0] for s in fwd)
    random.seed(1); sh=[]
    flat=[c for s in rev for c in s]; cut=[len(s) for s in rev]
    for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 200):
        random.shuffle(flat); q=iter(flat); sh.append(sum(cover([next(q) for _ in range(m)],k)[0] for m in cut))
    print(f'k={k}: reversed {tr}/{N}  forward {tf}  shuffled mean {sum(sh)/len(sh):.1f} max {max(sh)}')
    if k==3:
        for (nm,t),s in zip(L,rev):
            c,o=cover(s,3); print(' ',nm,''.join(s),c,'/',len(s),[ ''.join(s[i:i+l])+'@'+str(st) for i,l,st in o])
