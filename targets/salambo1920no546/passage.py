"""A descriptive comparison with proposed spellings, separate from the literal count."""
import replay

def match(literal, candidate):
    if candidate=='[…]':
        return 0,0,0
    s = literal.strip('x')
    t = candidate.strip('[]')
    if s=='pinees?':
        s=s[:-1]    # the final cell is a possible separator before V
    if s=='?pilsudskog?':
        s=s[1:]    # a lost X before the name
    assert len(s)==len(t), (s,t)
    n=sum(a==b for a,b in zip(s,t))
    errors=len(s)-n-s.count('?')
    return int(s==t),int(errors==0),int((errors==0 and n/len(s)>=.70) or (errors<=1 and n/len(s)>=.75))

if __name__=='__main__':
    slots = replay.slots()
    for field in ['original','scan']:
        for start,end in [(676,997),(751,987)]:
            words=[r for r in slots if start<=int(r['start0'])<end]
            counts=[match(r[field],r['latin']) for r in words]
            print(field,start,end,len(words),'exact / no visible error / close:',*[sum(x) for x in zip(*counts)])
