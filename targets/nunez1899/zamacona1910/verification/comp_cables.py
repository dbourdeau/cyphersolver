import re,sys,difflib
def load(f):
    d={};c=None
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n'); m=re.match(r'\[(\d+)\.(\d+)\]',l)
        if m: c=m.group(1)+'.'+str(int(m.group(2))); d[c]=[]; continue
        m=re.match(r'L\d+[a-z]?: ?(.*)',l)
        if m and c:
            t=re.sub(r'\{x:[^}]*\}|\(alt:[^)]*\)|\([^)]*\)','',m.group(1))
            d[c]+=[w.strip('.,;:"').rstrip('?') for w in t.split() if w.strip('.,;:"?')]
    return d
if __name__=='__main__':
    X,Y=load(sys.argv[1]),load(sys.argv[2]); n=t=0
    for k in sorted(X,key=lambda s:tuple(map(int,s.split('.')))):
        a,b=X[k],Y.get(k,[]); t+=len(a); o=[(' '.join(a[i:j]),' '.join(b[p:q])) for z,i,j,p,q in difflib.SequenceMatcher(None,a,b,False).get_opcodes() if z!='equal']
        n+=sum(max(len(x.split()),len(y.split())) for x,y in o)
        if o: print(k,'; '.join(f'{x or "-"} | {y or "-"}' for x,y in o))
    print('mots',t,'desaccords',n)
