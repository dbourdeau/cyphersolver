import json,sys,subprocess,os,re,time
ms=sys.argv[1]; W=sys.argv[2]; mf=f'man/{ms}.json'
def g(u,f): 
    r=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True); time.sleep(1.6); return r.stdout
if not os.path.exists(mf): print(g(f'https://www.e-codices.unifr.ch/metadata/iiif/{ms}/manifest.json',mf))
c=json.load(open(mf,encoding='utf-8'))['sequences'][0]['canvases']
if len(sys.argv)<4: print([x['label'] for x in c][:14],[x['label'] for x in c][-8:])
for l in sys.argv[3:]:
    reg='full'; 
    if '@' in l: l,reg=l.split('@')
    x=[x for x in c if x['label']==l]
    if not x: print('no',l); continue
    x=x[0]; f=f"pg/{ms}_{re.sub('[^0-9A-Za-z]','_',l)}{'' if reg=='full' else '_'+reg.replace(',','_')}.jpg"; os.makedirs('pg',exist_ok=True)
    print(f,g(re.sub(r'/full/[^/]+/0/',f'/{reg}/{W},/0/',x['images'][0]['resource']['@id']),f),x['width'],x['height'])
