# usage: bpg.py <MS name in mm.jsonl> <width> label[@x,y,w,h] ...   ; 'list' prints labels
import sys,json,subprocess,os,re,time
sys.stdout.reconfigure(encoding='utf-8')
import atexit
open('pause','w').close(); atexit.register(lambda: os.path.exists('pause') and os.remove('pause'))
time.sleep(1)
t0=time.time()
while os.path.exists('busy') and time.time()-t0<55: time.sleep(.5)
time.sleep(2)
n,W=sys.argv[1:3]; r=next(json.loads(l) for l in open('mm.jsonl',encoding='utf-8') if json.loads(l)['n']==n)
def get(u,f):
    if os.path.exists(f) and os.path.getsize(f)>3000: return
    x=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True); time.sleep(1.5)
    if x.stdout!='200': print(x.stdout,u)
cv=[]
for u in r['u']:
    get(f'https://iiif.bodleian.ox.ac.uk/iiif/manifest/{u}.json',f'man/{u}.json'); m=json.load(open(f'man/{u}.json',encoding='utf-8'))
    c=m['sequences'][0]['canvases']; print(u,m['label'][:80],len(c)); cv+=c
for a in sys.argv[3:]:
    if a=='list': print([c['label'] for c in cv]); continue
    lab,_,reg=a.partition('@'); hit=[c for c in cv if re.search(r'(^|\W)'+re.escape(lab)+r'(\W|$)',c['label'])]
    for c in hit[:2]:
        b=c['images'][0]['resource']; b=b.get('service',{}).get('@id') or b['@id']; f=f"pg/{n}_{lab}_{reg.replace(',','_')}_{W}.jpg"
        get(f"{b}/{reg or 'full'}/{W},/0/default.jpg",f); print(f,c['label'],c['width'],c['height'])
