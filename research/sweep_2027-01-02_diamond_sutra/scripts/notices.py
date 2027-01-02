import subprocess,re,html,time,json,sys
d,w,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T0=time.time()
ids={}
for x in 'ab':
    for v in json.load(open(f'{d}/{x}/bam.json',encoding='utf8')).values():
        for a,t in v['links']:
            i=a.split('/')[0]
            if re.match(r'cc(118|119|1052)',i): ids.setdefault(i,t)
todo=sorted(ids)[w::n]; print('total',len(ids),'mine',len(todo)); res={}
for i in todo:
    if time.time()-T0>60: print('LEFT',i); continue
    r=subprocess.run(['curl','-sL','-m','20','-A','Mozilla/5.0','https://archivesetmanuscrits.bnf.fr/ark:/12148/'+i],capture_output=True).stdout.decode('utf8','replace')
    t=re.sub(r'(?s)<(script|style).*?</\1>','',r)
    t=html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',t)))
    res[i]={'text':t,'gallica':sorted(set(re.findall(r'btv1b\w+',r)))}
    time.sleep(1.2)
json.dump(res,open(f'{d}/notices_{w}.json','w',encoding='utf8'),ensure_ascii=False)
print('got',len(res))
