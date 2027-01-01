"""Second ranking of lines.tsv that does not punish odd neighbours, so that passages of several coded lines are kept (the recall test on page images
showed rank_lines.py losing about half of them).  Letter profile only: log odds, letter by letter, of text whose vowels were moved one on
(a>b e>f i>k o>p u>x) against plain text, with reading errors allowed for; neighbouring flagged lines add to each other.
usage: rank_runs.py out.tsv lines.tsv [lines.tsv ...]"""
import sys,math,collections,unicodedata
PL=dict(a=.085,b=.012,c=.04,d=.033,e=.115,f=.012,g=.012,h=.012,i=.115,k=.0008,l=.033,m=.055,n=.065,o=.055,p=.027,q=.015,r=.065,s=.08,t=.085,u=.085,x=.006,y=.002,z=.001)
NX=dict(zip('aeiou','bfkpx'));E=.3      # share of letters misread in coded lines (measured: about a third)
def coded():
    q={c:0. for c in PL}
    for c,p in PL.items():q[NX.get(c,c)]+=p
    return {c:(1-E)*q[c]+E*PL[c] for c in PL}
Q=coded();LO={c:math.log(Q[c]/PL[c]) for c in PL}
def prof(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('v','u').replace('j','i').replace('w','u').replace('ſ','s')
    L=[c for c in t if c in LO];n=len(L)
    if n<5:return 0.,n,0
    cu=collections.Counter(L);top=max(cu.values())/n;s=0.
    for c,k in cu.items():s+=LO[c]*min(k,max(2,.16*n))      # one letter repeated cannot carry a line
    kinds=sum(1 for c in 'bfkpx' if cu[c]);return (s if top<.3 and kinds>=3 else min(s,0.)),n,kinds
if __name__=='__main__':
    R=collections.defaultdict(dict);N=0
    for f in sys.argv[2:]:
        for l in open(f,encoding='utf8'):
            r=l.rstrip('\n').split('\t');N+=1;s,n,k=prof(r[22])
            if s>0:R[r[3]][int(r[5])]=(s,r)
    O=[]
    for m,D in R.items():
        done=set()
        for i in sorted(D):
            if i in done:continue
            g=[i];done.add(i)
            while True:
                j=next((g[-1]+d for d in(1,2) if g[-1]+d in D),None)
                if j is None:break
                g.append(j);done.add(j)
            b=max(g,key=lambda j:D[j][0]);O.append((round(sum(D[j][0] for j in g)/len(g)**.25,2),round(D[b][0],2),len(g),D[b][1]))
    O.sort(key=lambda t:-t[0])
    with open(sys.argv[1],'w',encoding='utf8') as w:
        for s,b,n,r in O:w.write('\t'.join(map(str,(s,b,n,*r)))+'\n')
    print(N,'rows',len(O),'runs')
