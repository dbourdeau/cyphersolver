"""Beam search. python beam.py lm.pkl run width [newcost]"""
import sys,math,heapq
from lm import LM
from table import T,RUNS
def main():
    L=LM(sys.argv[1]); run=sys.argv[2]; W=int(sys.argv[3]); NC=float(sys.argv[4]) if len(sys.argv)>4 else 4.0
    toks,left,right=RUNS[run]
    let=list('abcdefghilmnopqrstuxz'); syl=[c+v for c in 'bcdfghlmnpqrstu' for v in 'aeiou']+['que','qui','cha','che','cho','ghe','eu','ou','oi','ai','au','on','an','en','in','ei','eau','es','est','et','il','is','it','us','our','eur','ment','con','par','pour','per','pro','tre','pre','plus','tion','nous','vous'.replace('v','u'),'des','les','mes','ses','un','une','ie','ia','io','tout','fait','mal','bien','roi']
    syl=[s for s in dict.fromkeys(syl) if s not in('qa','qe','qi','qo','uu')]
    if len(sys.argv)>6:
        syl=[c+v for c in 'bcdfghlmnprstu' for v in 'aeiou' if c+v!='uu']+['que','qui']
        import table
        for a in sys.argv[6].split(','):
            if '=' in a: n,v=a.split('='); T[n]={**T.get(n,{}),**{v:.3}}
    inv=[(x,math.log(60)) for x in let]+[(x,math.log(170)) for x in syl]
    beam=[(0.0,left[-5:],'',())]
    for t in toks:
        known=T.get(t,{}); new={}
        for sc,h,txt,asg in beam:
            d=dict(asg); opts={}
            for v,c in known.items(): opts[v]=c
            a=d.get(t,())
            for v in a: opts[v]=min(opts.get(v,9),.7)
            base=(NC if known else 0)+(NC if a else 0)      # unknown number: first value free, further ones cost
            if len(a)<2:
                for v,c in inv:
                    if v not in opts: opts[v]=c+base
            for v,c in opts.items():
                q,h2=L.add(h,v); s2=sc+q-c
                na=asg
                if v not in known and v not in a: d2=dict(d); d2[t]=a+(v,); na=tuple(sorted(d2.items()))
                k=(h2,na); 
                if k not in new or new[k][0]<s2: new[k]=(s2,h2,txt+v+'-',na)
        beam=heapq.nlargest(W,new.values())
    fin=[]
    for sc,h,txt,asg in beam:
        q,_=L.add(h,right); fin.append((sc+q,txt,asg))
    seen=0
    for s,t,a in sorted(fin,reverse=True)[:int(sys.argv[5]) if len(sys.argv)>5 else 12]: print(round(s,1),t.replace('-',' '),'|',' '.join(k+'='+'/'.join(v) for k,v in a))
main()
