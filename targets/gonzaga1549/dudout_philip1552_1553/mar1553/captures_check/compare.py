"""Sign by sign: the blind shape files (names of forms, no values) against ../signs_reader1.txt (WAINUT's names)."""
import re,collections,sys
def rows(f):return [l.rstrip('\n').split(None,1) for l in open(f,encoding='utf8') if re.match(r'[A-Z]\d\d:?\s',l)]
JOIN={('A08','y:_ b'):'y:_&b',('F36','w_ w'):'w_&w'}                       # two signs of the first reader, one blind
SPLIT={'Eb':'E- b','Ed':'E- d','DL c-':'DL&c-','x x':'x&x','-ph':'- ph','cod':'w d'} # division only
def run(old,blind):
    m=collections.defaultdict(lambda:collections.defaultdict(list));inv=collections.defaultdict(set);n=c=s=0
    assert len(old)==len(blind),(len(old),len(blind))
    for (a,x),(b,y) in zip(old,blind):
        for (k,p),q in JOIN.items():
            if a==k:assert p in x;x=x.replace(p,q);print(' joined by the blind reader:',a,p)
        for p,q in SPLIT.items():
            z=re.sub(r'(?<!\S)'+re.escape(p)+r'(?!\S)',q,y)
            if z!=y:print(' divided differently:',a,p,'->',q);y=z
        x,y=x.split(),y.split()
        if len(y)==len(x)+1 and y[-1]=='/.':print(' sentence stroke not in the first reading:',a);y.pop()
        assert len(x)==len(y),(a,len(x),len(y))
        for j,(p,q) in enumerate(zip(x,y),1):
            assert (p=='/')==(q=='/.'),(a,j)
            if p=='/':s+=1;continue
            n+=1;c+=p.endswith('_') or '&w' in p or '_&' in p;m[q][p].append(f'{a}.{j}');inv[p].add(q)
    print(' lines',len(old),'signs aligned',n,'(cancelled',str(c)+')','strokes',s,'| types: first reader',len(inv),'blind',len(m))
    print(' one blind shape for two names of the first reader:')
    for q,v in m.items():
        if len(v)>1:print('  ',q,{p:w if len(w)<5 else len(w) for p,w in v.items()})
    print(' one name of the first reader for two blind shapes:')
    for p,v in inv.items():
        if len(v)>1:print('  ',p,{q:m[q][p] if len(m[q][p])<5 else len(m[q][p]) for q in v})
if __name__=='__main__':
    o=rows('../signs_reader1.txt');i=0
    for f in sys.argv[1:]:
        b=rows(f);print(f);run(o[i:i+len(b)],b);i+=len(b)
    assert i==len(o)
