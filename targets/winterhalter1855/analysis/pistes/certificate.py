"""An independently checkable short contradiction and variants with separated date fields."""
from records import *
def local_windows(r):
    # Independent of the binary-mask search in records.py
    return [dict(start=i+1,end=i+k,signs=r[i:i+k]) for i in range(len(r))for k in range(2,9)
            if i+k<=len(r) and set(r[i:i+k]).isdisjoint(r[:i]+r[i+k:])]
def test(t):
    x,y=map(local_windows,t[:2]);bad={15,43,1}
    assert all(set(w['signs'])&bad for w in x)
    assert bad.issubset(set(t[1])) and not any(set(w['signs'])&bad for w in y)
    assert not list(fits(t[:2],range(2,9),39))
    return dict(first=x,second=y,blocking=sorted(bad))
def compact(r,models):
    used=set()
    for model in models:
        for i in range(len(r)-len(model)+1):
            flags='0'*i+model+'0'*(len(r)-i-len(model))
            yes=bits([v for v,z in zip(r,flags)if z=='1'])
            no=bits([v for v,z in zip(r,flags)if z=='0'])
            if not yes&no and (yes,no) not in used:
                used.add((yes,no))
                yield yes,no
def find(t,models):
    c=sorted([list(compact(r,models))for r in t],key=len)
    def extend(k,d,a):
        if k==len(c):return 1
        return sum(extend(k+1,d|x,a|y) for x,y in c[k] if not (x&a or y&d) and (d|x).bit_count()<=10)
    return dict(candidates=sorted(map(len,c)),solutions=extend(0,0,0))
def digit_dates(t):
    v=set()
    for day,month,year in itertools.product((1,2),(1,2),(2,4)):
        for fields in itertools.permutations((day,month,year)):
            for gap in ('','0'):
                v.add(gap.join('1'*f for f in fields))
    return find(t,sorted(v))
def subsets(t):
    # Incompatibility is monotone as rows are added. Stop after the first empty level.
    out={}
    for k in range(2,len(t)+1):
        possible=[[j+1 for j in c] for c in itertools.combinations(range(len(t)),k)
            if next(fits(rows(t,c),range(2,9),39),None)]
        out[str(k)]=possible
        if not possible:break
    return out
def uncertainty():
    out=Counter()
    for name,t,m in variants():
        if name[1]=='1':continue
        for a,b,c in itertools.product((21,24),(43,53),(43,53)):
            r=[x[:] for x in t];r[5][0]=a;r[6][18:20]=[b,c]
            assert not any(fits(r[:2],range(2,9),39))
            assert [i for i,k in enumerate(anchors(r))if k is not None]==train
            out['versions']+=1
            if digit_dates(rows(r,train))['solutions']:out['date_compatible']+=1
    return out
if __name__=='__main__':
    out={}
    for k,t in [('photo',P),('other',W)]:
        out[k]=dict(proof=test(t),dates=digit_dates(rows(t,train)),by_lines=subsets(t))
        for mode,seq in [('strip4',[r[4:]for r in t]),('remove7',[[x for x in r if x!=7]for r in t]),('remove34',[[x for x in r if x!=34]for r in t]),('strip_pair',[flat(cut(r,'divide')) for r in t])]:
            out[k][mode]=check(seq,range(2,9),39)['train']
        print(k,out[k]['dates'],out[k]['by_lines']['4'],out[k]['by_lines']['5'])
    out['sensitivity']=uncertainty()
    for lang in languages:
        for j in range(10):
            t,_=encipher(lists(lang,j+391),'mixed',783+j)
            assert digit_dates(rows(t,train))['solutions']
    dump('certificate.json',out);print(out['sensitivity'])
