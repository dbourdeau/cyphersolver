# structure analysis 1: no key. python3 -I struct1.py rawdir
import re,sys,glob,os
from collections import Counter
def lines(f):
    out=[]
    for l in open(f,encoding='utf-8'):
        if l[0]=='[': continue
        l=re.sub(r'\{[^}]*\}','',l); out.append(re.sub(r'[^0-9]','',l))
    return out
R={os.path.basename(f)[:5]:lines(f) for f in sorted(glob.glob(sys.argv[1]+'/R*.txt'))}
B=['R8100','R8106','R8112','R8121','R8141']; C=['R8093','R8097','R8126']
def stream(rs): return ''.join(''.join(R[r]) for r in rs)
for name,rs in (('B',B),('C',C)):
    s=stream(rs); print('==',name,len(s))
    # greedy parse with terminator t at group start
    for t in '0123456789':
        i=0;odd=0;seg=0;terms=0
        while i<len(s):
            if s[i]==t: terms+=1;i+=1;continue
            if i+1<len(s) and s[i+1]==t: odd+=1;i+=1;continue
            i+=2
        print(' term',t,'terms',terms,'lone-before-term',odd,'ratio %.3f'%(odd/max(1,terms)))
    # pair counts at overlapping positions
    c=Counter(s[i:i+2] for i in range(len(s)-1)); print(' top overlapping pairs',c.most_common(40))
    c3=Counter(s[i:i+4] for i in range(len(s)-3)); print(' top 4-grams',c3.most_common(40))
    c6=Counter(s[i:i+6] for i in range(len(s)-5)); print(' top 6-grams',c6.most_common(30))
    # digit following 9
    print(' after 9:',Counter(s[i+1] for i in range(len(s)-1) if s[i]=='9').most_common())
    print(' before 9:',Counter(s[i-1] for i in range(1,len(s)) if s[i]=='9').most_common())
