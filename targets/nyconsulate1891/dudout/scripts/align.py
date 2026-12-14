import sys,re
def digits(path):
    s=''.join(l for l in open(path) if not l.startswith('#'))
    return re.sub(r'[^0-9]','',s)
def lines(path):
    return [l.rstrip('\n') for l in open(path) if l.strip() and not l.startswith('#')]
def bigrams(L):
    out=[]
    for i in range(0,len(L),2):
        a,b=L[i],L[i+1]
        assert len(a)==len(b),(i,a,b,len(a),len(b))
        out+= [a[j]+b[j] for j in range(len(a))]
    return out
def nums(d):
    return [d[i:i+3] for i in range(0,len(d)-2,3)]
if __name__=='__main__':
    d=digits(sys.argv[1]); L=lines(sys.argv[2])
    print('digits',len(d),'nums',len(d)/3,'chars',sum(map(len,L)))
    try:
        B=bigrams(L)
    except AssertionError as e:
        print('len mismatch',e); B=None
    N=nums(d)
    if B:
        for k,(b,n) in enumerate(zip(B,N)):
            cat=1 if k%2==0 else 2
            v=n[:2]+'.'+n[2] if cat==1 else n[0]+'.'+n[1:]
            print(k,repr(b),cat,v)
