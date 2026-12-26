#!/usr/bin/env python3
"""Tests of PROTOCOL.md. Usage: python3 test_full.py pairing|candidates|extend   (needs numpy)"""
import sys,os,re,random
from multiprocessing import Pool
W=os.path.dirname(os.path.abspath(__file__))+'/'
SRC=W+'../../validation/src/pairs-2312/'
sys.path.insert(0,SRC)
import hae
MAP={'v':'','+':'-','o':'"','#':'+',':':'°'}
V5=hae.load(SRC+'TABLE-v5.tsv')
def code(g): return g[:-1]+MAP[g[-1]]
def clear(lines):
    C='';B=set()
    for w in re.split(r"[\s.,;:!?—-]+",re.sub(r'-\n','','\n'.join(lines)+'\n')):
        n=hae.norm(w)
        if n: B.add(len(C)); C+=n
    B.add(len(C)); return C,B
CL={};
for l in open(W+'clear.txt',encoding='utf-8'):
    k,t=l.rstrip('\n').split(' ',1); CL.setdefault(k[:5],[]).append(t.replace('[?]',''))
GR={}
for l in open(W+'groups.txt'):
    t=l.split(); GR.setdefault(t[0][:5],[]).extend((f'{t[0]}.{i}',code(g)) for i,g in enumerate(t[1:],1))
assert GR['0432L'][-1][1]==GR['0434R'][0][1]; GR['0432L'].pop()          # catchword
DISP={'N8':(('0431R','0432L','0434R'),('0432R','0433L','0433R','0434L')),
      'N32':(('0292R',),('0293R',)),
      'N40':(('0236R','0237L','0239R'),('0237R','0238L','0238R')),
      'N54':(('0093L','0093R','0094L','0096R'),('0094R','0095L','0095R'))}
P={d:([x for p in c for x in GR[p]],*clear([l for p in k for l in CL[p]])) for d,(c,k) in DISP.items()}
END='0432L.L13.2'
def train():
    """the stretch of N° 8 the candidates come from, with the clear page as copied on 26 December"""
    G=[x for x in GR['0432L']]; n=[k for k,_ in G].index(END)+1
    raw=open(W+'../clear_0432_a.txt').read().split('1804\n',2)[2]
    return ([g for _,g in G[:n]],*clear(raw.split('\n')))
def cut(C,B,i,j): return C[i:j],{b-i for b in B if i<=b<=j}|{0,j-i}
def held():
    """held-out pieces: N° 8 without the training stretch, the others whole"""
    G,C,B=P['N8']; ks=[k for k,_ in G]; a,b=ks.index('0432L.L01.1'),ks.index(END)+1
    A,_=hae.align([g for _,g in G[a:b]],C,B,V5); i,j=A[0][1],A[-1][2]
    R={'N8a':(G[:a],*cut(C,B,0,i)),'N8b':(G[b:],*cut(C,B,j,len(C)))}
    R.update({d:P[d] for d in ('N32','N40','N54')}); return R,(i,j)
def cand1():
    T={}
    for l in open(W+'../values_1804.tsv',encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if l[0]!='#' and c[0]!='code': T[c[0]]=(hae.norm(c[1]),'sure')
    return T
def cand2():
    X,_,_=hae.extend({'t':train()},V5)
    return {g:(v,'sure') for g,(v,s) in X.items() if v and s in('sure','probable') and V5.get(g)!=(v,s)}
BASE={g:x for g,x in V5.items() if x[1] in('sure','null')}
def inplace(a):
    """a=(pieces,table,codes): [(place,code,slice,state)] for the occurrences of codes"""
    PC,T,N=a; o=[]
    for d,(G,C,B) in PC.items():
        A,_=hae.align([g for _,g in G],C,B,T)
        o+=[(k,g,C[i:j],e) for (k,_),(g,i,j,e) in zip(G,A) if g in N]
    return o
def score(a): o=inplace(a); return sum(x[3]=='match' for x in o),len(o)
def perm(T,codes,n=200,seed=1804):
    rnd=random.Random(seed); ks=sorted(codes); vs=[T[k] for k in ks]
    for _ in range(n): rnd.shuffle(vs); U=dict(T); U.update(zip(ks,vs)); yield U
def run(pool,PC,T,codes,n=200):
    o=inplace((PC,T,codes)); q=sorted(x[0] for x in pool.map(score,[(PC,U,codes) for U in perm(T,codes,n)],chunksize=4))
    return o,q
def rep(name,o,q):
    m=sum(x[3]=='match' for x in o); n=len(o)
    print(f'{name}: {m} of {n} = {m/max(n,1):.3f}; permuted: 99th percentile {q[int(.99*len(q))-1]/max(n,1):.3f}, max {q[-1]/max(n,1):.3f}, mean {sum(q)/len(q)/max(n,1):.3f}',flush=True)
if __name__=='__main__':
    what=sys.argv[1]
    with Pool(8) as pool:
        if what=='pairing':
            for d,(G,C,B) in P.items():
                S={g for g,x in V5.items() if x[1]=='sure' and x[0]}
                o,q=run(pool,{d:(G,C,B)},V5,S); print(d,'groups',len(G),'clear letters',len(C),end=' | '); rep('sure values of v5 in place',o,q)
                A,_=hae.align([g for _,g in G],C,B,V5); print('   cipher starts at clear letter',A[0][1],'ends at',A[-1][2])
        if what=='candidates':
            H,ij=held(); print('stretch of N8 left out: clear letters',ij,'; held-out groups',{d:len(x[0]) for d,x in H.items()})
            for nm,cd in (('C1',cand1()),('C2',cand2())):
                T=dict(BASE); T.update(cd); o,q=run(pool,H,T,set(cd)); print(nm,'candidates',len(cd),'met',len({x[1] for x in o})); rep('  all',o,q)
                L=[x for x in o if len(T[x[1]][0])>=3]; print('   values of three letters or more:',sum(x[3]=='match' for x in L),'of',len(L))
                for g in sorted(cd,key=lambda x:(int(re.match(r'\d+',x)[0]),x)):
                    z=[x for x in o if x[1]==g]; m=sum(x[3]=='match' for x in z)
                    f='not met' if not z else 'in place everywhere' if m==len(z) else 'in place at some' if m else 'not in place'
                    print('',nm,g,cd[g][0],f'{m}/{len(z)}',f,' '.join(x[0]+'='+(x[2] or '-')+'('+x[3]+')' for x in z),sep='\t')
        if what=='extend':
            for d in P:
                X,_,_=hae.extend({e:([g for _,g in x[0]],x[1],x[2]) for e,x in P.items() if e!=d},V5)
                new={g for g,x in X.items() if x[1]=='sure' and x[0] and V5.get(g,('',''))[1]!='sure'}
                T={g:x for g,x in X.items() if x[1] in('sure','null')}
                o,q=run(pool,{d:P[d]},T,new); print('left out',d,'| new sure values',len(new),'| met',len({x[1] for x in o}),end=' | '); rep('in place',o,q)
            X,log,_=hae.extend({e:([g for _,g in x[0]],x[1],x[2]) for e,x in P.items()},V5)
            with open(W+'values_1804_full.tsv','x') as f:
                print('# v5 extended by hae.extend on the four dispatches of 1804. Not merged in ../../key.tsv. Only changed rows.','code\tvalue\tstatus\trule\tvalue_in_v5\tstatus_in_v5',sep='\n',file=f)
                for g in sorted(X,key=lambda x:(int(re.match(r'\d+',x)[0]),x)):
                    if X[g]!=V5.get(g): print(g,*X[g],log.get(g,''),*V5.get(g,('','absent')),sep='\t',file=f)
            ch=[g for g in X if X[g]!=V5.get(g)]
            print('rows changed',len(ch),'| new sure',sum(X[g][1]=='sure' for g in ch),'| probable',sum(X[g][1]=='probable' for g in ch))
            for T,n in ((V5,'v5'),(X,'extended')):
                for d,(G,C,B) in P.items(): print(n,d,'groups with a sure value',sum(T.get(g,('',''))[1]=='sure' for _,g in G),'null',sum(T.get(g,('',''))[1]=='null' for _,g in G),'of',len(G))
            with open(W+'alignment.tsv','x') as f:
                print('place\tcode\tclear_slice\tstate\tvalue_v5\tstatus_v5\tvalue_extended\tstatus_extended',file=f)
                for d,(G,C,B) in P.items():
                    A,_=hae.align([g for _,g in G],C,B,X)
                    for (k,g),(_,i,j,e) in zip(G,A): print(d+':'+k,g,C[i:j],e,*V5.get(g,('','-')),*X.get(g,('','-')),sep='\t',file=f)
            with open(W+'decoded.txt','x') as f:
                print('# Literal output of table v5, nothing supplied. plain = sure, {probable}, [group without value], - = null',file=f)
                for p in ('0431R','0432L','0434R','0292R','0236R','0237L','0239R','0093L','0093R','0094L','0096R'):
                    r={}
                    for k,g in GR[p]:
                        v,s=V5.get(g,('','')); r.setdefault(k.rsplit('.',1)[0],[]).append('-' if s=='null' else v if s=='sure' and v else '{'+v+'}' if v else '['+g+']')
                    for k,v in r.items(): print(k,' '.join(v),file=f)
