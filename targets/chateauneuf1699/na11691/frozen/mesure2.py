import sys,re,csv,random,difflib,importlib.util
H='/Users/bdudout/Documents/cypher/dechiffrements-europe/na-1675-1693/'
sp=importlib.util.spec_from_loader('m',None); 
src=open(H+'mesure_v2.py').read(); assert src.rstrip().endswith('main()')
g={}; exec(src.rstrip()[:-len('main()')],g); j=g['j'];norm=g['norm']
def groups(line):
    out=[]
    for seg in line.split('|'):
        t=seg.replace('###',' # ')
        if re.search(r'[A-Za-zÀ-ÿ]',t): out.append(None); continue
        for x in t.split():
            m=re.fullmatch(r'(\d+)\??\.?',x); out.append(m[1] if m else None)
    return out
def rd(fs):
    o={}
    for f in fs:
        for l in open(H+f,encoding='utf-8'):
            m=re.match(r'\s*((?:\d{4}[GD] )?[GDLB]+\d+)\s*:\s*(.*)',l)
            if m: o[m[1]]=groups(m[2])
            elif re.search(r'clair',l): o['c%d%s'%(len(o),f)]=[None]
    return o
def cons(fa,fb):
    A,B=rd(fa),rd(fb); A2=[x for k in A for x in A[k]]; B2=[x for k in B for x in B[k]]
    seq=[];d=0
    for op,i,i2,p,p2 in difflib.SequenceMatcher(None,A2,B2,False).get_opcodes():
        if op=='equal': seq+=A2[i:i2]
        else: seq.append(None); d+=max(sum(x is not None for x in A2[i:i2]),sum(x is not None for x in B2[p:p2]))
    return seq,sum(x is not None for x in A2),sum(x is not None for x in B2),d
def test(seq,base,add,n=9999):
    K={**base,**add}; P=[(p,q) for p,q in zip(seq,seq[1:]) if p in K and q in K and (p in add or q in add)]
    s=lambda k:sum(j(k[p],k[q]) for p,q in P)/len(P)
    S=s(K);rng=random.Random(1693);ks=list(add);vs=[add[k] for k in ks];T=[]
    for _ in range(n): rng.shuffle(vs); T.append(s({**base,**dict(zip(ks,vs))}))
    return 'paires %d S %.3f temoins moy %.3f max %.3f p %.4f'%(len(P),S,sum(T)/n,max(T),(1+sum(t>=S-1e-12 for t in T))/(n+1))
R=[r for r in csv.DictReader(open(H+'cle-2.tsv'),delimiter='\t')]
base={r['code']:norm(r['value']) for r in R if r['statut']=='base'}
sur={r['code']:norm(r['value']) for r in R if r['statut']=='sur'}
pro={r['code']:norm(r['value']) for r in R if r['statut']=='probable'}
mu={r['code'] for r in R if r['statut']=='muet'}
fa,fb=(sys.argv[1].split(','),sys.argv[2].split(','))
seq,na,nb,d=cons(fa,fb); G=[x for x in seq if x]
print('groupes A',na,'B',nb,'consensus',len(G),'desaccords',d)
for n,k in (('base',base),('base+sur',{**base,**sur}),('base+sur+probable',{**base,**sur,**pro})): print('couverture',n,'%.3f'%(sum(x in k for x in G)/len(G)),'; avec muets %.3f'%(sum(x in k or x in mu for x in G)/len(G)))
P=[(p,q) for p,q in zip(seq,seq[1:]) if p in base and q in base]; print('base seule : paires',len(P),'S %.3f'%(sum(j(base[p],base[q]) for p,q in P)/max(1,len(P))))
print('M1 ajouts surs+probables :',test(seq,base,{**sur,**pro})); print('M2 ajouts surs :',test(seq,base,sur))
