"""Strict nulls for one khipu. usage: khipu_strict_null.py <khipu.db> <spanish text> <UR number>
B: shuffle each position among same-length cords inside blocks of about 12 neighbouring cords (keeps sections).
M: random swaps that keep every cord's total and every position's set of values (keeps cord size and position drift).
Prints MI and DUP against both, where the duplicate cords sit, and the power of DUP/M and MI/M on Spanish."""
import sys,io,contextlib
argv=sys.argv; inv=argv[3]; src=open(__file__.replace('khipu_strict_null','khipu_sequence_test'),encoding='utf8').read().split("K=['UR050'")[0]
sys.argv=[argv[0],argv[1],argv[2],'300']; exec(src)
def B(S,w=12):
    out=[None]*len(S); off=int(R.integers(w))
    g=defaultdict(list)
    for i,s in enumerate(S): g[((i+off)//w,len(s))].append(i)
    for ix in g.values():
        cols=np.column_stack([R.permutation([S[i][j] for i in ix]) for j in range(len(S[ix[0]]))])
        for r,i in zip(cols,ix): out[i]=list(r)
    return out
def M(S,steps=None):
    S=[list(map(int,s)) for s in S]; g=defaultdict(list)
    for i,s in enumerate(S):
        if len(s)>1: g[len(s)].append(i)
    G=[(L,v) for L,v in g.items() if len(v)>1]; w=np.array([L*len(v) for L,v in G],float); w/=w.sum(); n=steps or 60*len(S)
    gi=R.choice(len(G),n,p=w); u=R.random((n,4))
    for k in range(n):
        L,v=G[gi[k]]; a=v[int(u[k,0]*len(v))]; b=v[int(u[k,1]*len(v))]; i=int(u[k,2]*L); j=int(u[k,3]*L)
        if a==b or i==j: continue
        A_,B_=S[a],S[b]
        if A_[i]+A_[j]==B_[i]+B_[j]: A_[i],B_[i]=B_[i],A_[i]; A_[j],B_[j]=B_[j],A_[j]
    return S
S=load(inv); m,d=mi(S),dup(S)
for nm,f in (('B',B),('M',M)):
    z=[(mi(x),dup(x)) for x in (f(S) for _ in range(300))]
    print(f"{inv} {nm}: MI {m:.3f} null {np.mean([x[0] for x in z]):.3f} p={p(m,[x[0] for x in z],'hi'):.3f} | DUP {d} null {np.mean([x[1] for x in z]):.1f} p={p(d,[x[1] for x in z],'hi'):.3f}")
pos=defaultdict(list)
for i,s in enumerate(S,1):
    if len(s)>=3: pos[tuple(map(int,s))].append(i)
pairs=[(b-a) for v in pos.values() for x,a in enumerate(v) for b in v[x+1:]]
al=[i for v in pos.values() for i in v]; nl=[]
for _ in range(300):
    q=dict(zip(al,R.permutation(al))); nl.append(sum(abs(q[b]-q[a])<=2 for v in pos.values() for x,a in enumerate(v) for b in v[x+1:]))
ob=sum(x<=2 for x in pairs); print(f"{inv} duplicate pairs within 2 cords: {ob} of {len(pairs)}, chance {np.mean(nl):.1f}, p={p(ob,nl,'hi'):.3f}")
print(inv,'longest repeats',sorted(((len(t),t,v) for t,v in pos.items() if len(v)>1),key=lambda x:(-x[0],-len(x[2])))[:5])
h=Counter()
for _ in range(20):
    a=enc_letters(S,int(R.integers(len(letters)-5000))); b=enc_words(S,int(R.integers(len(words)-500)))
    h['LET MI/M']+=p(mi(a),[mi(M(a,20*len(S))) for _ in range(60)],'hi')<.05; h['WORD DUP/M']+=p(dup(b),[dup(M(b,20*len(S))) for _ in range(60)],'hi')<.05
print(inv,'power',{k:round(v/20,2) for k,v in h.items()})
