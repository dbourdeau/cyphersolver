"""Compares two sign transcriptions of f. 134r (labels) by edit distance, line by line.
usage: python compare.py [fileA fileB]   default: rest/transcription/134r.txt blind_transcription.txt"""
import os,re,sys
H=os.path.dirname(os.path.abspath(__file__))
def load(p):
    # the first transcription counts the cross and 'Monseigneur' as L01-L02, so its cipher line n is L(n+2)
    d={};o=2 if 'transcription/134r' in p.replace(os.sep,'/') else 0
    for l in open(p,encoding='utf-8'):
        m=re.match(r'\s*L(\d+):\s?(.*)',l)
        if m:
            t=[x if x.startswith('*') else x.rstrip('?') or '?' for x in re.sub(r'<[^>]*>',' ',m.group(2)).split()]
            t=[re.sub(r'^(n\d+)\.$',r'\1',x) for x in t]
            if t and int(m.group(1))>o: d[int(m.group(1))-o]=t
    return d
def align(a,b):
    n,m=len(a),len(b)
    D=[[i+j if 0 in(i,j) else 0 for j in range(m+1)] for i in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1):
            D[i][j]=min(D[i-1][j-1]+(a[i-1]!=b[j-1]),D[i-1][j]+1,D[i][j-1]+1)
    i,j,o=n,m,[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+(a[i-1]!=b[j-1]): o.append((i,a[i-1],j,b[j-1]));i-=1;j-=1
        elif i and D[i][j]==D[i-1][j]+1: o.append((i,a[i-1],j,'-'));i-=1
        else: o.append((i,'-',j,b[j-1]));j-=1
    return D[n][m],o[::-1]
if __name__=='__main__':
    a,b=sys.argv[1:3] if len(sys.argv)>2 else (H+'/../rest/transcription/134r.txt',H+'/blind_transcription.txt')
    A,B=load(a),load(b);na=nb=e=0
    for k in sorted(set(A)|set(B)):
        x,y=A.get(k,[]),B.get(k,[]);d,o=align(x,y);na+=len(x);nb+=len(y);e+=d
        for i,p,j,q in o:
            if p!=q: print(f'L{k:02d} pos {i}/{j}: {p} | {q}   after {" ".join(y[max(0,j-5):max(0,j-1)])}')
    print(f'signs {na} and {nb}; differences {e}; agreement {1-e/max(na,nb):.4f}')
