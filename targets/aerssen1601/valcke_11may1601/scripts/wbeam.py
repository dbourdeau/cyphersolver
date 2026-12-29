"""Word search. python wbeam.py wlm.pkl RUN width newcost [n=v:cost,...]"""
import sys,math,heapq,json
from wlm import W
import table
MEMO={}
def step(L,a,y,v):
    k=(a,y,v); st=MEMO.get(k)
    if st is None:
        st=[(0.,a,y,'')]
        for ch in v:
            n2=[]
            for s,pa,py,tx in st:
                z=py+ch
                if z in L.pre: n2.append((s,pa,z,tx))
                if py and ch in L.pre:
                    for q,w in L.close(pa,py): n2.append((s+q,w,ch,tx+w+' '))
            st=n2
            if not st: break
        if len(MEMO)>250000: MEMO.clear()
        MEMO[k]=st
    return st
def search(L,toks,left,right,width,NC,T,inv,maxv=2):
    beam={(left,'',()):(0.,'')}
    for t in toks:
        known=T.get(t,{}); new={}; ex={}
        for (a,y,asg),(sc,txt) in beam.items():
            d=dict(asg); h=d.get(t,()); key=h
            if key not in ex:
                o=dict(known); [o.__setitem__(v,min(o.get(v,9),.7)) for v in h]; b=(NC if known else 0)+(NC if h else 0)
                if len(h)<maxv:
                    for v,c in inv: o.setdefault(v,c+b)
                ex[key]=list(o.items())
            for v,c in ex[key]:
                st=step(L,a,y,v)
                if not st: continue
                na=asg if (v in known or v in h) else tuple(sorted({**d,t:h+(v,)}.items()))
                for q,pa,py,tx in st:
                    s=sc-c+q; tx=txt+tx; k=(pa,py,na)
                    if k not in new or new[k][0]<s: new[k]=(s,tx)
        beam=dict(heapq.nlargest(width,new.items(),key=lambda kv:kv[1][0]+L.pre.get(kv[0][1],0)))
    fin={}
    for (a,y,asg),(s,tx) in beam.items():
        for q,w in (L.close(a,y) if y else [(0,a)]):
            z=s+q+L.p(w,right); k=tx+w
            if k not in fin or fin[k][0]<z: fin[k]=(z,asg)
    return sorted(((z,k,asg) for k,(z,asg) in fin.items()),reverse=True)
def inventory():
    let=[(x,math.log(45)) for x in 'abcdefghilmnopqrstuxz']; syl=[(c+v,math.log(110)) for c in 'bcdfghlmnprstu' for v in 'aeiou' if c+v!='uu']+[('que',4.),('qui',4.)]
    return let+syl
R={'P1a':('13 18 23 6 28 10 35 41 28 24 37 p 37 29 ff 22 h 1 27'.split(),'roi','pour'),
'P1b':('27 13 44 16 29 21 26 39 51 36 16 60 1'.split(),'de','pourueu'),
'P2':('24 68 26 25 4 16 46 24 30 27'.split(),'charge','il'),
'S':('26 35 1 p 52 35 29 51 1 17'.split(),'.','.'),
'P1':('13 18 23 6 28 10 35 41 28 24 37 p 37 29 ff 22 h 1 27 26 35 1 p 52 35 29 51 1 17 27 13 44 16 29 21 26 39 51 36 16 60 1'.split(),'roi','pourueu')}
if __name__=='__main__':
    L=W(sys.argv[1]); T={k:dict(v) for k,v in table.T.items()}
    if len(sys.argv)>5:
        for a in sys.argv[5].split(','):
            n,v=a.split('='); v,c=v.split(':'); T.setdefault(n,{})[v]=float(c)
    r=search(L,*R[sys.argv[2]],int(sys.argv[3]),float(sys.argv[4]),T,inventory())
    for z,k,asg in r[:25]: print(round(z,1),k,'|',' '.join(n+'='+'/'.join(v) for n,v in asg))
