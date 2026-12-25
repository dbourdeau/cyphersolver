# structure analysis 2: tokenise with terminator 5 (found in struct1), compare group statistics with system A (terminator 2). No key.
import re,sys,glob,os
from collections import Counter
def lines(f):
    out=[]
    for l in open(f,encoding='utf-8'):
        if l[0]=='[': continue
        l=re.sub(r'\{[^}]*\}','',l); out.append(re.sub(r'[^0-9]','',l))
    return out
def parse(s,t):
    """-> list of words; word = list of groups; lone digits before terminator recorded as 'd!'"""
    words=[];w=[];i=0
    while i<len(s):
        if s[i]==t:
            if w: words.append(w); w=[]
            i+=1; continue
        if i+1<len(s) and s[i+1]==t: w.append(s[i]+'!'); i+=1; continue
        if i+1>=len(s): w.append(s[i]+'!'); i+=1; continue
        w.append(s[i:i+2]); i+=2
    if w: words.append(w)
    return words
if __name__=='__main__':
    R={os.path.basename(f)[:5]:''.join(lines(f)) for f in sorted(glob.glob(sys.argv[1]+'/R*.txt'))}
    B=['R8100','R8106','R8112','R8121','R8141']; C=['R8093','R8097','R8126']
    for name,rs in (('B',B),('C',C)):
        W=[w for r in rs for w in parse(R[r],'5')]
        g=Counter(x for w in W for x in w)
        n=sum(g.values()); print('==',name,'words',len(W),'groups',n,'distinct',len(g),'lone',sum(v for k,v in g.items() if '!' in k))
        print(' top',g.most_common(60))
        print(' lone',[(k,v) for k,v in g.most_common() if '!' in k])
        print(' word len dist',sorted(Counter(len(w) for w in W).items()))
        print(' 9x groups',sorted((k,v) for k,v in g.items() if k[0]=='9'))
        wc=Counter(' '.join(w) for w in W); print(' top words',wc.most_common(50))
