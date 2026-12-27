#!/usr/bin/env python3
"""Tests of PROTOCOL.md. Usage: python3 test_new_pages.py test|extend   (needs numpy)"""
import sys,os,re
from multiprocessing import Pool
W=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,W+'../full')
import test_full as F
hae=F.hae; V5=F.V5
NEW={}
for l in open(W+'groups_new.txt'):
    t=l.split(); NEW.setdefault(t[0][:5],[]).extend((f'{t[0]}.{i}',F.code(g)) for i,g in enumerate(t[1:],1))
def pieces():
    R={}
    for d,pp,i,j in (('N8',('0435L','0435R'),1810-20,None),('N40',('0240L',),1698-20,None),('N54',('0092R',),0,407+20)):
        _,C,B=F.P[d]; R[d]=([x for p in pp for x in NEW[p]],*F.cut(C,B,i,len(C) if j is None else j))
    return R
def full():
    R=dict(F.P)
    for d,pre,post in (('N8',(),('0435L','0435R')),('N40',(),('0240L',)),('N54',('0092R',),())):
        G,C,B=F.P[d]; R[d]=([x for p in pre for x in NEW[p]]+G+[x for p in post for x in NEW[p]],C,B)
    return R
def added():
    T={}
    for l in open(W+'../full/values_1804_full.tsv',encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if l[0]!='#' and c[0]!='code' and c[2]=='sure' and c[1] and V5.get(c[0],('',''))[1]!='sure': T[c[0]]=(c[1],'sure')
    return T
key=lambda x:(int(re.match(r'\d+',x)[0]),x)
if __name__=='__main__':
    with Pool(8) as pool:
        if sys.argv[1]=='test':
            Q=pieces(); S={g for g,x in V5.items() if x[1]=='sure' and x[0]}
            for d,x in Q.items():
                o,q=F.run(pool,{d:x},V5,S); print(d,'new groups',len(x[0]),'clear letters',len(x[1]),end=' | '); F.rep('sure values of v5 in place',o,q)
            for nm,cd in (('added values',added()),('57 candidates',F.cand1())):
                T=dict(F.BASE); T.update(cd); o,q=F.run(pool,Q,T,set(cd))
                print(nm,len(cd),'met',len({x[1] for x in o})); F.rep('  all',o,q)
                L=[x for x in o if len(T[x[1]][0])>=3]; print('   values of three letters or more:',sum(x[3]=='match' for x in L),'of',len(L))
                for g in sorted({x[1] for x in o},key=key):
                    z=[x for x in o if x[1]==g]; m=sum(x[3]=='match' for x in z)
                    print('',nm,g,cd[g][0],f'{m}/{len(z)}',' '.join(x[0]+'='+(x[2] or '-')+'('+x[3]+')' for x in z),sep='\t')
                sys.stdout.flush()
        if sys.argv[1]=='extend':
            P=full(); X,log,_=hae.extend({d:([g for _,g in x[0]],x[1],x[2]) for d,x in P.items()},V5)
            ch=sorted((g for g in X if X[g]!=V5.get(g)),key=key)
            with open(W+'values_1804_complete.tsv','x') as f:
                print('# v5 extended by hae.extend on the four whole dispatches of 1804. Not merged in ../../key.tsv. Only changed rows.','code\tvalue\tstatus\trule\tvalue_in_v5\tstatus_in_v5',sep='\n',file=f)
                for g in ch: print(g,*X[g],log.get(g,''),*V5.get(g,('','absent')),sep='\t',file=f)
            print('rows changed',len(ch),'| new sure',sum(X[g][1]=='sure' for g in ch),'| probable',sum(X[g][1]=='probable' for g in ch))
            for d,(G,C,B) in P.items():
                A,_=hae.align([g for _,g in G],C,B,V5); m=[e for g,i,j,e in A if V5.get(g,('',''))[1]=='sure' and V5[g][0]]
                print(d,'groups',len(G),'clear letters',len(C),'aligned from',A[0][1],'to',A[-1][2],'| sure in v5',len(m),'in place',m.count('match'),'| sure in the extended table',sum(X.get(g,('',''))[1]=='sure' for _,g in G))
            with open(W+'alignment.tsv','x') as f:
                print('place\tcode\tclear_slice\tstate\tvalue_v5\tstatus_v5\tvalue_extended\tstatus_extended',file=f)
                for d,(G,C,B) in P.items():
                    A,_=hae.align([g for _,g in G],C,B,X)
                    for (k,g),(_,i,j,e) in zip(G,A): print(d+':'+k,g,C[i:j],e,*V5.get(g,('','-')),*X.get(g,('','-')),sep='\t',file=f)
            with open(W+'decoded_new.txt','x') as f:
                print('# Literal output of table v5, nothing supplied. plain = sure, {probable}, [group without value], - = null',file=f)
                for p in ('0092R','0240L','0435L','0435R'):
                    r={}
                    for k,g in NEW[p]:
                        v,s=V5.get(g,('','')); r.setdefault(k.rsplit('.',1)[0],[]).append('-' if s=='null' else v if s=='sure' and v else '{'+v+'}' if v else '['+g+']')
                    for k,v in r.items(): print(k,' '.join(v),file=f)
