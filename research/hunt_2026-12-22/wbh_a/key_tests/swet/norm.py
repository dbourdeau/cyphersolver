import re,sys
sys.path.insert(0,'sw')
from seg import load
NOTCTR={('67208',50)}
def norm():
    """returns name-> (list of groups with ????? padding, known_head, gaps[list of (start,end)] ranges with one missing)"""
    out={}
    for k,v in load().items():
        if k.endswith('@'): continue
        segs=[];cur=[];lab=[]
        for g in v:
            if re.fullmatch(r'00\d\d\d',g) and int(g)>0 and int(g)%25==0 and (k,int(g)) not in NOTCTR:
                segs.append(cur);lab.append(int(g));cur=[]
            else: cur.append(g if g!='=====' else '?????')
        tail=cur;res=[];gap=[];prev=0;ok=True
        for s,l in zip(segs,lab):
            need=l-prev; d=need-len(s)
            if prev==0 and d>0: res+=['?????']*d+s; gap.append(('head',d))
            else:
                if d: gap.append((prev,l,d))
                a=len(res); res+=s
            prev=l
        res+=tail
        out[k]=(res,gap,bool(lab))
    return out
if __name__=='__main__':
    R='C:/Users/dbour/cypher-hunt500b/targets/swet1921'
    DIG={x:str(i) for i,r in enumerate(open(R+'/decimal.txt').read().splitlines()) for x in r.split()}
    L=lambda s:DIG.get(s[:2],'?')+DIG.get(s[2:4],'?')+s[4]
    for k,(g,gap,_) in norm().items():
        b=g[1:]; e=''.join(x[2] for x in b[:10]); l=''.join(b[-3:-1]); n=5*len(b)-20
        print(f'{k:7} opener {g[0]} early {L(e[:5])} {L(e[5:])}  late {L(l[:5])} {L(l[5:])} | digits {n}  zeros-end {b[-1]}',gap)
