import re,sys,difflib
def rd(p):
    d={}
    for l in open(p):
        m=re.match(r'(L\d\d)\s+(.*)',l)
        if m:
            s=re.sub(r'\((.)\|[^)]*\)',r'\1',m[2]); s=re.sub(r'\[(.)\??\]',r'\1',s)
            d[m[1]]=re.sub(r'[^a-z0-9+?]','',s.lower().replace('r','v'))
    return d
a,b=rd(sys.argv[1]),rd(sys.argv[2]); t=k=0
for l in a:
    A,B=a[l],b[l]; n=sum(x.size for x in difflib.SequenceMatcher(None,A,B,False).get_matching_blocks()); t+=max(len(A),len(B));k+=n
    if A!=B: print(l,A,B)
print('accord (v=r, premier choix)',k,'/',t,int(k/t*1000)/1000)
