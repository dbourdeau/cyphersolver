"""Keep straight output separate from the supplied count and phase hypotheses."""
from pathlib import Path
import re
from lee import KEY,apply
from audit import COMPLETE
from phase import MARCH,APRIL,MAURY

BASE=Path(__file__).parent


def cases():
    for section in (BASE/'selected.txt').read_text().split('# ')[1:]:
        lines=section.splitlines()
        name=lines[0].split()[0]
        groups=[g for line in lines if line[:2].isdigit() for g in line.split()[1:]]
        words=[w for line in lines if line.startswith('= ') for w in line.split()[1:]]
        yield name,groups,words


def check(name,groups,words):
    key=COMPLETE if name=='T01' else KEY
    raw=''.join(groups).replace('?','')
    direct=raw.replace('*','')
    selected=re.sub(r'\*[A-Z]','',raw)
    print(name,key,'written',len(direct),'selected',len(selected))
    print('All marks, uninterrupted from zero',apply(direct,key))
    print('Selected, uninterrupted from zero',apply(selected,key))
    if name=='T06':
        assert selected==MARCH.replace(' ','')
    if name=='T07':
        assert selected==APRIL.replace(' ','').replace('HBLM','HBIM')
    if name=='T09':
        assert selected==MAURY.replace(' ','').replace('VEAS','VFAS').replace('VEW','VFW').replace('JLG','JIG').replace('JMNH','JMMH')
    start=0
    literal=''
    print('Group, offset, ink, key applied, output')
    for j,g in enumerate(groups,1):
        c=re.sub(r'\*[A-Z]','',g.replace('?',''))
        if name=='T07' and j==2:
            start+=3
        def index(i):
            if name=='T01' and 140<=i<150:
                return i-2
            if name=='T06' and i in (68,77,78):
                return i+1
            if name=='T07' and i in (23,24):
                return i+1
            return i
        k=''.join(key[index(i)%15] for i in range(start,start+len(c)))
        pt=apply(c,k)
        print(j,start,g,k,pt)
        literal+=pt
        start+=len(c)
    if name=='T06':
        literal=literal[:77]+'_'+literal[77:]
    goal=''.join(w.strip('[?]') for w in words)
    assert len(literal)==len(goal)
    diffs=[(i,a,b) for i,(a,b) in enumerate(zip(literal,goal)) if a!=b]
    print('Target index, read, goal',diffs)
    print('Matching selected letters',len(goal)-len(diffs),'of',len(selected))
    i=0
    for w in words:
        term=w.strip('[?]')
        result=literal[i:i+len(term)]
        if w!=term or result!=term:
            print(i,w,result)
        assert w.startswith('[?') or result==term
        i+=len(term)
    print('Words',len(words),'unmarked',sum(not w.startswith('[?') for w in words))


if __name__=='__main__':
    for row in cases():
        check(*row)
