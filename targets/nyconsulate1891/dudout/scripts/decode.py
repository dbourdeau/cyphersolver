import sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from align import digits,nums
from check import table
def decode(c,pairs,offset=0):
    d,dn=table(pairs)
    D=digits(c)[offset:]; N=nums(D)
    out=[]
    for k,n in enumerate(N):
        cat=1 if k%2==0 else 2
        b=dn.get((n,cat))
        out.append('/'.join(sorted(b)) if b else '??')
    return out
if __name__=='__main__':
    c=sys.argv[1]; a=sys.argv[2:]; pairs=list(zip(a[0::2],a[1::2]))
    out=decode(c,pairs)
    known=sum(1 for x in out if x!='??'); print(known,'/',len(out))
    # rebuild 24-col double lines
    for i in range(0,len(out),24):
        seg=out[i:i+24]
        top=''.join(x[0] if x!='??' else '_' for x in seg); bot=''.join(x[1] if x!='??' else '_' for x in seg)
        print(top);print(bot)
