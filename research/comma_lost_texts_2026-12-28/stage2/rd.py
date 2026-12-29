import json,re,sys
from m import norm
ms=json.load(open('full/ms.json',encoding='utf8'));D='C:/Users/dbour/comma-corpus/data/parts_000%d.jsonl';_c={}
def rec(i):
    if i not in _c:
        x=ms[i]
        with open(D%x['file'],'rb') as f:f.seek(x['off']);_c[i]=json.loads(f.readline())
        if len(_c)>4:_c.pop(next(iter(_c)))
    return _c[i]
def raw(i,p0,p1):
    d=rec(i);n=0;o=[];first=None
    for q,l in enumerate(d['text'].split('\n')):
        if n>=p0 and n<p1:
            if first is None:first=q
            o.append(l)
        n+=len(norm(l))
        if n>=p1:break
    return first,o
