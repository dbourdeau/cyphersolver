"""halfcol.py TXFILE rows route [section]: grid of `rows` lines x 6 columns, sent column by column along `route`
(e.g. U6,D1,U5,D2,U4,D3) with a blind word after every `rows/2` words (each half-column). Prints the clear text."""
import sys
f=sys.argv[1]; R=int(sys.argv[2]); route=sys.argv[3].split(','); si=int(sys.argv[4]) if len(sys.argv)>4 else 0
t=[l for l in open(f) if l.startswith('*')][si].split()[1:]
h=R//2; segs=[]; blinds=[]; i=0
while i<len(t): segs.append(t[i:i+h]); blinds.append(t[i+h] if i+h<len(t) else None); i+=h+1
k=len(route); grid=[[None]*k for _ in range(R)]
for j,step in enumerate(route):
    d=step[0]; c=int(step[1:])-1
    words=segs[2*j]+segs[2*j+1]
    rows=range(R) if d=='D' else range(R-1,-1,-1)
    for r,w in zip(rows,words): grid[r][c]=w
print('blinds',blinds); print(' '.join(w for r in grid for w in r))
