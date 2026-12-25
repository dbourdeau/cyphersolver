#!/usr/bin/env python3
"""Rule read off scan 0019. 24 letters, three numbers each, 28-99.
An indicator n (1-24, alone, followed by a point) says that 28-30 is the n-th letter; it holds until the next one."""
import re,sys
A='abcdefghiklmnopqrstuwxyz'
def dec(x,n): return A[(n-1+(x-28)//3)%24]
def run(path,ind0=None,shift=None):
    n=ind0;out=[]
    for line in open(path,encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        s=''
        for t in line.split():
            m=re.fullmatch(r'(\d+)\.',t)
            if m: n=int(m[1]);s+=f' <{n}> ';continue
            u=t.endswith('?');v=t.rstrip('?')
            if v=='/': s+=' '
            elif v.isdigit():
                x=int(v)
                if 28<=x<=99 and n: s+=dec(x,n)+('?' if u else '')
                else: s+=f' [{v}] '
            else: s+=' '+t+' '
        out.append(re.sub(' +',' ',s).strip())
    return out
if __name__=='__main__': print('\n'.join(run(sys.argv[1])))
