"""Test exact consistency with a fixed reading of each symbol (homophones
permitted). The inputs are equality classes, not proposed decryptions."""
from layout import *
from collections import defaultdict
def longest_common(t,plain,injective=False):
    # all diagonal alignments using a sliding window of consistent assignments
    best=0; ij=None
    for shift in range(1-len(plain),len(t)):
        first=max(0,shift);last=min(len(t),len(plain)+shift)
        if last-first<=best:continue
        pos=first;u={};v={}
        for i in range(first,last):
            a=t[i];b=plain[i-shift]
            if a in u and u[a][0]!=b:pos=max(pos,u[a][1]+1)
            if injective and b in v and v[b][0]!=a:pos=max(pos,v[b][1]+1)
            u[a]=(b,i);v[b]=(a,i)
            if i-pos+1>best:best=i-pos+1;ij=(pos+1,pos-shift+1)
    return best,ij
def errors(t,plain):
    occ=defaultdict(Counter)
    assert len(t)==len(plain)
    for x,y in zip(t,plain):occ[x][y]+=1
    return sum(sum(c.values())-max(c.values())for c in occ.values())
def run(T,plain):
    v={}
    for name,q in [('normal',T),('reverse',[t[::-1]for t in T]),('mirror',T[::-1]),('backwards',[t[::-1]for t in T[::-1]])]:
        a=sum(q,[])
        x=longest_common(a,plain);y=longest_common(a,plain,True)
        v[name]=dict(homophonic=x,strict=y)
        if len(plain)==230:
            v[name]['errors_3_removed']=[errors(sum([r[k:len(r)-(3-k)]for r in q],[]),plain)for k in range(4)]
            v[name]['best_errors_full_230']=min(errors(a[i:i+230],plain)for i in range(len(a)-229))
    return v
if __name__=='__main__':
    a,b=json.loads(Path('crib_patterns.json').read_text())
    assert len(a)==230 and len(b)==344
    assert longest_common([1,2,1,3],[4,2,4,8])[0]==4
    assert longest_common([1,2,1,3],[4,2,9,8])[0]==3
    assert longest_common([1,2,3,4],[4,2,4,8],True)[0]==3
    results={}
    for key,v in [('fr',a),('en',b)]:
        results[key]=[run(T,v) for T,M in list(variants())if M is m]
        print(key,results[key][0])
        print('maxima',max(t['homophonic'][0]for z in results[key]for t in z.values()),max(t['strict'][0]for z in results[key]for t in z.values()))
    Path('cribs.json').write_text(json.dumps(results,indent=1))
