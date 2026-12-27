# corvey.py manifest name : all pages of a Corvey item (server/iiif manifest), 1500 px, one request per 2 s
import json,sys,os,subprocess,time
d=json.load(open(sys.argv[1],encoding='utf-8')); n=sys.argv[2]; cv=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']; os.makedirs('img3/'+n,exist_ok=True); print(n,len(cv))
for j,c in enumerate(cv):
    r=c['images'][0]['resource'] if 'images' in c else c['items'][0]['items'][0]['body']; s=r['service']; s=s[0] if isinstance(s,list) else s
    u=(s.get('@id') or s.get('id')).rstrip('/')+'/full/'+(sys.argv[3] if len(sys.argv)>3 else '1500,')+'/0/default.jpg'; f=f'img3/{n}/{j:04d}.jpg'
    if os.path.exists(f): continue
    q=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    if q in('403','429'): print('BLOCKED',u); os.remove(f); sys.exit()
    if q!='200': print('fail',q,u); os.path.exists(f) and os.remove(f)
    time.sleep(2)
