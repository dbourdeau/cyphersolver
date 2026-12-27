"""mcc0365.py: decode tx/012-0365-0369.txt (McClellan, Harpers Ferry/Sandy Hook to Stanton, 26 Feb 1862).
No indicator. Underlined words are blinds (removed). 'day break' fills one cell. Words in {braces} are extra words left out,
XX marks a lost word. The remaining 216 cells form 6 columns of 36 lines, sent U1 D4 U2 D5 U3 D6 (McClellan's form 'f1')."""
import re,sys
f=sys.argv[1] if len(sys.argv)>1 else 'tx/012-0365-0369.txt'
txt=' '.join(l for l in open(f).read().splitlines() if not l.startswith('#'))
toks=[w for w in txt.split() if not (w.startswith('{') and w.endswith('}'))]
blinds={'bird','fish','flesh','foul','cat','nancy','fanny','henry','jack','james','john','harry','jim'}
w=[x for x in toks if x.lower().strip('_') not in blinds]
cells=[];i=0
while i<len(w):
    if w[i].lower()=='day' and i+1<len(w) and w[i+1].lower()=='break': cells.append('day_break'); i+=2
    else: cells.append(w[i]); i+=1
R=36; assert len(cells)==6*R,len(cells)
route=[(1,'U'),(4,'D'),(2,'U'),(5,'D'),(3,'U'),(6,'D')]
g=[[None]*6 for _ in range(R)]
for k,(c,d) in enumerate(route):
    seg=cells[k*R:(k+1)*R]
    for r,x in zip(range(R) if d=='D' else range(R-1,-1,-1),seg): g[r][c-1]=x
print(' '.join(x for row in g for x in row))
