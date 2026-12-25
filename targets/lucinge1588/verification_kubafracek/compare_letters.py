"""Compares two sign transcriptions of one page by edit distance, line by line, with the same alignment as compare.py.
Lines are matched by their order among the lines that hold cipher signs, so a different count of clear-text lines
(cross, 'Monseigneur', the clear opening) does not shift the comparison. Margin lines (M:) are left out.
usage: python compare_letters.py fileA fileB"""
import re,sys
from compare import align
def load(p):
    d=[]
    for l in open(p,encoding='utf-8'):
        m=re.match(r'\s*L(\d+):\s?(.*)',l)
        if m:
            t=[x if x.startswith('*') else x.rstrip('?') or '?' for x in re.sub(r'<[^>]*>',' ',m.group(2)).split()]
            t=[re.sub(r'^(n\d+)\.$',r'\1',x) for x in t]
            if t: d.append(t)
    return dict(enumerate(d,1))
if __name__=='__main__':
    A,B=load(sys.argv[1]),load(sys.argv[2]);na=nb=e=0
    for k in sorted(set(A)|set(B)):
        x,y=A.get(k,[]),B.get(k,[]);d,o=align(x,y);na+=len(x);nb+=len(y);e+=d
        for i,p,j,q in o:
            if p!=q: print(f'c{k:02d} pos {i}/{j}: {p} | {q}   after {" ".join(y[max(0,j-5):max(0,j-1)])}')
    print(f'signs {na} and {nb}; differences {e}; agreement {1-e/max(na,nb):.4f}')
