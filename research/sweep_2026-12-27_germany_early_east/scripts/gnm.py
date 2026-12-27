# end leaves (or the whole of short items) from dlib.gnm.de: page list from /item/<sig>/json, images /item/<sig>/<n>/jpg/800
import json,os,subprocess,time,sys
sys.stdout.reconfigure(encoding='utf-8')
for h,al in [('Hs42517',1),('Hs34396',1),('Hs7152',1),('Hs27932-1',0),('Hs27932-2',1),('Hs3942',0),('Hs29770',0),('Hs156142',0)]:
    p=[x['page'] for x in json.load(open(f'east_extra/gnm_{h}.json',encoding='utf-8'))['pages']]; d='east_extra/img/N_GNM_'+h; os.makedirs(d,exist_ok=True)
    if not al: p=p[:12]+p[-12:]
    for n in p:
        f=f'{d}/{n:04d}.jpg'
        if os.path.exists(f): continue
        time.sleep(2); r=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',f'https://dlib.gnm.de/item/{h}/{n}/jpg/800'],capture_output=True,text=True)
        if r.stdout in ('403','429'): print('BLOCKED'); sys.exit()
        if r.stdout!='200': print('fail',h,n,r.stdout); os.path.exists(f) and os.remove(f)
    print(h,len(p),flush=True)
