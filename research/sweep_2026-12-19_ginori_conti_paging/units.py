import json,re,time,urllib.request,collections
d=json.load(open('manus_gc.json',encoding='utf8'))
u=collections.OrderedDict()
for k,v in d.items():
    t=v['title']
    if 'Ginori Conti' not in t: continue
    sm=t.split('Ginori Conti,')[-1].strip()
    for i in v.get('idr',[]): u.setdefault(i,{'idr':i,'records':[]})['records'].append(sm)
B="https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=%s&azione=readBook"
for n,(i,x) in enumerate(u.items()):
    time.sleep(1.1)
    try:
        xml=urllib.request.urlopen(urllib.request.Request(B%i,headers={"User-Agent":"Mozilla/5.0"}),timeout=90).read().decode('utf8','replace')
        ims=re.findall(r'<immagine ID="(\S+)\s*" mx-libro:sequenza="(\d+)"[^>]*><mx-libro:nomenclatura>([^<]*)<',xml)
        x['images']=[[a,int(b),c] for a,b,c in ims]; x['n']=len(ims)
    except Exception as e: x['err']=str(e); x['n']=0
    print(n,i,x['n'],x['records'][:2],flush=True)
    json.dump(list(u.values()),open('units.json','w',encoding='utf8'),ensure_ascii=False)
print('total',sum(x['n'] for x in u.values()))
