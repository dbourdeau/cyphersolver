"""special.py SID FILE: the two telegrams that dec.py cannot decode as sent. Run from the target folder, e.g.
    python3 special.py 011-0918 transcription/011-0918.txt
Needs only rule.py. Prints the grid rows (clear text in route order) and the blinds.

011-0918  Cairo, 16 Feb 1862 (Foote's news after Fort Donelson), sent by J. J. S. Wilson. One grid of 33 lines x 6 columns,
          route U6 D1 U5 D2 U4 D3, the columns sent one after another with a blind after every 6th word whatever the column
          ends (his habit; 011-0721 is the same with 12 lines, halfcol.py). 'Duplicate' (a note) and the indicator 'Unknown'
          are not counted. Repairs: XX and XX2 are two lost words, kept as marks; piece 28 ('use in wounded slightly shot in
          the') has one word too many and its second 'in' is dropped.
012-0259  Cairo to Stager, 24 Feb 1862. Burmah (7 x 6), standard route; column 4 was sent starting one row low, so its six
          words 'was that to Come you I' fill rows 2-7. Row 1 of column 4 is not settled ('copper', the 7th word sent, is
          either that word sent last or the 6th blind); it is printed as [?]. The last four words 'there effect office
          landed' fit no cell."""
import sys
from rule import decode,ROUTES

def section_words(f,start):
    """words of the line that starts with `start`, braces and the indicator dropped"""
    line=[l for l in open(f) if l.startswith(start)][0].split()
    return [w for w in line if not (w.startswith('{') and w.endswith('}')) and not w.startswith('*')]

def grid_by_route(words,n,route):
    k=len(route); G=[[None]*k for _ in range(n)]
    for j,(d,c) in enumerate(route):
        seg=words[j*n:(j+1)*n]; rows=range(n-1,-1,-1) if d=='U' else range(n)
        for r,w in zip(rows,seg): G[r][c-1]=w
    return G

def show(G,blinds,extra=None):
    for i,r in enumerate(G): print(f'{i+1:2}',' '.join(r))
    print('blinds:',' '.join(b for b in blinds if b))
    if extra: print('not placed:',' '.join(extra))

def s0918(f):
    t=section_words(f,'{Duplicate}')+section_words(f,'pet go')
    P=[];B=[];i=0
    while i<len(t):
        L=7 if len(P)==27 else 6
        p=t[i:i+L]
        if L==7: p=p[:5]+p[6:]          # drop the second 'in' of 'use in wounded slightly shot in the'
        P.append(p); B.append(t[i+L] if i+L<len(t) else None); i+=L+1
    W=[w for p in P for w in p]
    show(grid_by_route(W,len(W)//6,[('U',6),('D',1),('U',5),('D',2),('U',4),('D',3)]),B,['in (extra word of piece 28)'])

def s0259(f):
    t=section_words(f,'*Burmah')
    g,bl,rest=decode(t,7,ROUTES[6],1,False)
    col=[g[r][3] for r in range(7)]       # as sent: was that to Come you I copper
    for r in range(7): g[r][3]=('[?]' if r==0 else col[r-1])
    show(g,[b[0] for b in bl],[col[6]+' (row 1 or a blind)']+rest)

if __name__=='__main__':
    sid,f=sys.argv[1],sys.argv[2]
    {'011-0918':s0918,'012-0259':s0259}[sid](f)
