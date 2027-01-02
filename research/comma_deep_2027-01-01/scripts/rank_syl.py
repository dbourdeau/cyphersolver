"""Ranks sylscan.py output. usage: rank_syl.py syl.tsv
Counts lines and pages by number of turned words, against the control, then lists lines with 3+ and pages where turned words stand out. Weight of a word: (length-4) * log10(df turned / (df written+1))."""
import sys,collections,math
L={'rev':collections.defaultdict(list),'ctl':collections.defaultdict(list)};P={'rev':collections.defaultdict(list),'ctl':collections.defaultdict(list)}
for s in open(sys.argv[1],encoding='utf8'):
    r=s.rstrip('\n').split('\t')
    if len(r)<15:continue
    k,n,ln,d0,d1,sh,y,man,p,l,_,_,w,t,tx=r;w_=(int(ln)-4)*math.log10(int(d1)/(int(d0)+1))
    L[k][man,p,l].append((w_,w,t,sh,y,tx));P[k][man,p].append((w_,w,t,sh,y))
for nm,Q in(('lines',L),('pages',P)):
    for k in Q:
        c=collections.Counter(min(len({a[1] for a in v}),8) for v in Q[k].values());print(nm,k,sorted(c.items()))
def top(Q,mn,n,line):
    R=sorted(((sum(a[0] for a in {b[1]:b for b in v}.values()),key,v) for key,v in Q.items() if len({b[1] for b in v})>=mn),key=lambda r:-r[0])
    for s,key,v in R[:n]:print(round(s,1),v[0][3][-60:],v[0][4],key[1:],' '.join(f'{a[1]}>{a[2]}' for a in v[:10]),('| '+v[0][5][:140]) if line else '',sep=' ; ')
for k in('rev','ctl'):
    print('== lines with 2+',k);top(L[k],2,45 if k=='rev' else 8,1)
for k in('rev','ctl'):
    print('== pages with 4+',k);top(P[k],4,30 if k=='rev' else 6,0)
# passages: different turned words within 3 and within 6 lines that follow each other
for w in(3,6):
    for k in('rev','ctl'):
        W=[];pg=collections.defaultdict(list)
        for (man,p,l),v in L[k].items():pg[man,p].append((int(l),v))
        for key,A in pg.items():
            A.sort();b=(0,)
            for i,(a,_) in enumerate(A):
                V={x[1]:x for l,v in A[i:i+w] if l<a+w for x in v}
                if len(V)>b[0]:b=(len(V),sum(x[0] for x in V.values()),a,V)
            W.append((b[0],b[1],key,b[2],b[3]))
        c=collections.Counter(x[0] for x in W);print(f'== passages of {w} lines',k,sorted(c.items()));W.sort(key=lambda x:(-x[0],-x[1]))
        for n,z,key,a,V in W[:14 if k=='rev' else 5]:
            x=next(iter(V.values()));print(n,round(z,1),x[3][-55:],x[4],key[1],'line',a,' '.join(f'{q[1]}>{q[2]}' for q in V.values()),sep=' ; ')
