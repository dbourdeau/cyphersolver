import json,re
c=json.load(open('corpus.json',encoding='utf-8'))
A=dict(zip(range(11,73,2),'ي ه ا ب پ ت ث ج چ ح خ د ذ ر ز ژ س ش ص ض ط ظ ع غ ف ق ك ل م ن و'.split()))
A.update({77:'.',88:'ء',99:'لا'})
def best_run(d):
    # try both pair phases; find longest run where pairs are valid letters
    best=(0,0,0)
    for ph in (0,1):
        p=[int(d[i:i+2]) for i in range(ph,len(d)-1,2)]
        s=0
        for i,x in enumerate(p+[0]):
            if x in A: continue
            # allow 1 bad pair inside
            if i-s>best[0]: best=(i-s,ph+2*s,ph+2*i)
            s=i+1
    return best
res=[]
for k,v in c.items():
    d=''.join(v['groups'])
    L,a,b=best_run(d)
    res.append((L,k,v['date'],v['status'][:5],a,b,len(d)))
for r in sorted(res,reverse=True)[:25]: print(r)
