from sift import *
B=load();small=[]
for k,d in sorted(B.items()):
    v=list(d.values());c=clusters(v)
    print(k,'|',v[0]['work'],'|',v[0]['carrier'],'| places',len(v),'mss',len({x['ms'] for x in v}),'| clusters',[len(g) for g in c][:12])
    for g in c[1:] if len(c[0])>1 else c:
        if len(g)<=3:small+=g
json.dump(small,open('unusual.json','w',encoding='utf8'),ensure_ascii=False)
print('unusual',len(small),'score>=78:',sum(x['score']>=78 for x in small))
