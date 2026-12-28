import solve,collections,math,random,sys
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
mode=sys.argv[1]
wc,N=solve.wc,solve.N
R={}
if mode=='rasm':
    for i,g in enumerate(['بتثني','جحخ','دذ','رز','سش','صض','طظ','عغ','فق','ك','ل','م','ه','و','ا']):
        for c in g:R[c]=chr(97+i)
    A=''.join(chr(97+i) for i in range(15))
else:
    R={c:c for c in 'ابجدهوزحطيكلمنسعفصقرشتثخذضظغ'};A=''.join(R)
idx={}
for x,c in wc.items():
    if c<3:continue
    k=''.join(R[q] for q in x);v=c/N
    if k not in idx or idx[k][1]<v:idx[k]=(x,v) 
tot=collections.Counter()
for x,c in wc.items():tot[''.join(R[q] for q in x)]+=c
lp={k:math.log(tot[k]/N) for k in idx}
def sc(s,tb=False):
    n=len(s);B=[0]+[-1e9]*n;P=[0]*(n+1)
    for i in range(1,n+1):
        B[i]=B[i-1]-13;P[i]=i-1
        for j in range(max(0,i-8),i):
            l=lp.get(s[j:i])
            if l is not None and B[j]+l>B[i]:B[i]=B[j]+l;P[i]=j
    if not tb:return B[n]
    o=[];i=n
    while i:
        w=s[P[i]:i];o.append(idx[w][0] if w in idx else '?');i=P[i]
    return B[n],' '.join(o[::-1])
def climb(ct,rs):
    S=sorted(set(ct));best=(-1e9,None)
    for _ in range(rs):
        k=dict(zip(S,random.sample(A,len(S))));f=lambda k:sc(''.join(k[c] for c in ct));cur=f(k);imp=True
        while imp:
            imp=False
            for s in random.sample(S,len(S)):
                for a in A:
                    if a==k[s]:continue
                    k2=dict(k);o=[t for t in S if k[t]==a]
                    if o:k2[o[0]]=k[s]
                    k2[s]=a;v=f(k2)
                    if v>cur+1e-9:k,cur,imp=k2,v,True
        if cur>best[0]:best=(cur,k)
    return best
L1='2125323612414b511';L2='42291621424221s'
T={'rtl':L1+L2,'ltr':L1[::-1]+L2[::-1]}
for nm,s in T.items():
    b=climb(s,12);print(mode,nm,round(b[0],1),sc(''.join(b[1][c] for c in s),True)[1],flush=True)
    r=sorted((round(climb(''.join(random.sample(s,len(s))),4)[0],1) for _ in range(12)),reverse=True);print(' ctrl(4 restarts)',r,flush=True)
