# bl_get.py "<shelfmark>" <folio> [x0 y0 x1 y1 in %] : one page or region, both sides kept under 1950 px (server limit 2000) -> big/
import json,re,os,sys,time,subprocess
ref,f=sys.argv[1:3]; R=[float(x) for x in sys.argv[3:7]] if len(sys.argv)>6 else [0,0,100,100]
r=[x for x in json.load(open('blcod.json',encoding='utf8')) if x['reference']==ref][0]; b='BL_'+re.sub(r'\W+','_',ref); m=f'blman/{b}.json'; os.makedirs('big',exist_ok=True)
if not os.path.exists(m): subprocess.run(['curl','-s','-L','-A','manuscript-research-script/1.0','-o',m,r['man'][0]]); time.sleep(3)
for c in json.load(open(m,encoding='utf8'))['items']:
    l=(c.get('label') or {}).get('en',[''])[0]
    if re.sub(r'\W','',l) in ('f'+f,f):
        s=c['items'][0]['items'][0]['body']['service'][0]; x,y=int(R[0]*s['width']/100),int(R[1]*s['height']/100); w,h=int((R[2]-R[0])*s['width']/100),int((R[3]-R[1])*s['height']/100)
        k=min(1,1950/max(w,h)); W,H=int(w*k),int(h*k); o=f"big/{b}_{f}{'' if len(sys.argv)<7 else '_'+'_'.join(sys.argv[3:7])}.jpg"
        reg='full' if len(sys.argv)<7 else f'{x},{y},{w},{h}'
        c=subprocess.run(['curl','-s','-L','-m','100','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',o,f"{s['@id']}/{reg}/{W},{H}/0/default.jpg"],capture_output=True,text=True).stdout; print(o,W,H,c)
        if c!='200': print('STOP',open(o,'rb').read()[:200]); sys.exit(3)
