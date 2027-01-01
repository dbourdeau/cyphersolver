"""Descriptive only, after the measurements: number -> letter over the five sheets, each aligned with its clear. usage: valeurs.py tableC.tsv dir_sheets dir_clears out.tsv
Start from table C, align, vote, repeat until stable. A place votes only if its two neighbours agree. Value = more than half of the votes; nothing is filled by rule.
Doubtful places ("?") count only for a number that has no certain place. Two facts seen on the sheets are entered by hand:
75 = ch (pencil "ch" under 4754:13, both copyists) and the pencil g under 3729:24 (gefe, where the record prints jefe)."""
import collections,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
F=('3729','2284','4754','4670','4914')
def main(tc,ds,dn,out):
    t=table(tc); t['75']='ch'; S={f:(sheet(f'{ds}/{f}.txt'),notice(f'{dn}/{f}.txt')) for f in F}
    raw={f:[g for l in open(f'{ds}/{f}.txt',encoding='utf8') if l[0]!='#' for g in re.sub(r'\[[^\]]*\]',' ',l).split()] for f in F}
    for _ in range(20):
        V=collections.defaultdict(list); odd=[]
        for f,(s,n) in S.items():
            al=align(s,n,t); g=0
            ok=lambda i:not 0<=i<len(al) or al[i][1]==(t.get(al[i][0][1]) if al[i][0][0]=='g' else al[i][0][1])
            for i,(k,x,_) in enumerate(al):
                if k[0]!='g': continue
                g+=1
                if (f,g)==('3729',24): x='g'
                if x and ok(i-1) and ok(i+1): V[k[1]].append((x,f,g,'?' if raw[f][g-1].endswith('?') else ''))
                else: odd.append((f,g,k[1],x))
        u={}
        for c,v in V.items():
            w=[y for y in v if not y[3]] or v; x,m=collections.Counter(y[0] for y in w).most_common(1)[0]
            if 2*m>len(w): u[c]=x
        if u==t: break
        t=u
    with open(out,'w',encoding='utf8') as h:
        h.write('cipher\tplain\tagree\tplaces\tother\n')
        for c in sorted(V):
            v=V[c]; a=[y for y in v if y[0]==t.get(c)]; b=[y for y in v if y[0]!=t.get(c)]
            p=lambda q:' '.join(f'{f}:{g}{d}' for _,f,g,d in q)
            h.write(f"{c}\t{t.get(c,'-')}\t{len(a)}\t{p(a) or '-'}\t{' '.join(f'{x}={f}:{g}{d}' for x,f,g,d in b) or '-'}\n")
    print('values',len(t),'; no vote (neighbour disagrees or no letter):',odd)
main(*sys.argv[1:5])
