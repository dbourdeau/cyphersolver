import json,os,time,urllib.request,io
S="C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/ginori2"
u=json.load(open('units.json',encoding='utf8'))
defer={'828225','826367','827454','827727','827859','828116','826932','827473','831109','828101','827870','826827','832102','826394'}
main=[x for x in u if x['idr'][-6:] not in defer]
late=[x for x in u if x['idr'][-6:] in defer]
order=main+late
json.dump([x['idr'] for x in order],open('order.json','w'))
B="https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=%s&azione=showImg"
tot=0
import sys
for x in order[int(sys.argv[1]):int(sys.argv[2])]:
    d=os.path.join(S,x['idr']);os.makedirs(d,exist_ok=True)
    for i,s,n in x['images']:
        p=os.path.join(d,"%03d.jpg"%s)
        if os.path.exists(p): continue
        for t in range(3):
            try:
                time.sleep(2.0)
                b=urllib.request.urlopen(urllib.request.Request(B%i,headers={"User-Agent":"Mozilla/5.0"}),timeout=90).read()
                open(p,"wb").write(b);break
            except Exception as e: time.sleep(5)
        tot+=1
    open(os.path.join(d,'DONE'),'w').write('1')
    print(x['idr'],x['n'],tot,flush=True)
