"""holder.py number [max_lines] : print Holder's entry (Reichenauer Handschriften I) by roman number, from the machine text"""
import sys,re
sys.stdout.reconfigure(encoding='utf8')
n=int(sys.argv[1]); M=int(sys.argv[2]) if len(sys.argv)>2 else 60
def rom(n):
    r=''
    for v,s in ((100,'C'),(99,'IC'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v: r+=s; n-=v
    return r
R=rom(n); L=open('holder.txt',encoding='utf8').read().split('\n')
import difflib
H=[(k,m.group(1)) for k,l in enumerate(L) for m in [re.match(r'^([A-Za-z\d]{1,12})[\.,]? ?\(?.{0,12}\d+.{0,3} ?f\.',l)] if m and k>200]
H=[(k,h.upper().replace('E','C').replace('Z','X')) for k,h in H]
C=sorted(H,key=lambda t:-difflib.SequenceMatcher(None,t[1],R).ratio())[:3]
print(R,[(k,h) for k,h in C]); k=C[0][0]
print('\n'.join(x for x in L[k:k+M*2] if x.strip()))
