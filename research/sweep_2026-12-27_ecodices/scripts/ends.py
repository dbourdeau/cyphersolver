# end leaves of e-codices books -> img/<ms>/NN_label.jpg ; usage: ends.py list.json col1,col2 width
import json,sys,subprocess,os,re,time
R=json.load(open(sys.argv[1],encoding='utf-8')); cols=sys.argv[2].split(','); W=sys.argv[3]
def get(u,f,mn):
    if os.path.exists(f) and os.path.getsize(f)>mn: return True
    for a in range(2):
        r=subprocess.run(['curl','-s','-L','-m','50','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True); time.sleep(1.6)
        if r.stdout in('403','429'): sys.exit('BLOCKED '+r.stdout+' '+u)
        if os.path.exists(f) and os.path.getsize(f)>mn: return True
        time.sleep(4)
    print('fail',r.stdout,u,flush=True); return False
for c in cols:
    for k,y,dt,t in sorted([r for r in R if r[0].startswith(c+'/')],key=lambda r:r[1]):
        ms=k.replace('/','-'); mf=f'man/{ms}.json'
        if not get(f'https://www.e-codices.unifr.ch/metadata/iiif/{ms}/manifest.json',mf,500): continue
        try: cv=json.load(open(mf,encoding='utf-8'))['sequences'][0]['canvases']
        except Exception as e: print('bad',ms,e); continue
        cv=[x for x in cv if not re.search(r'cover|spine|edge|view|ruler|card|scale|colou?r|digital',str(x['label']),re.I)]
        pick=list(range(len(cv))) if len(cv)<=11 else list(range(5))+list(range(len(cv)-6,len(cv)))
        os.makedirs(f'img/{ms}',exist_ok=True)
        for i in pick:
            x=cv[i]; u=x['images'][0]['resource']['@id']; u=re.sub(r'/full/[^/]+/0/',f'/full/{W},/0/',u)
            get(u,f"img/{ms}/{i:04d}_{re.sub('[^0-9A-Za-z]','_',str(x['label']))}.jpg",2000)
        open('done.txt','a').write(f'{ms}\t{y}\t{dt}\t{t}\n'.encode('ascii','replace').decode()); print(ms,len(cv),flush=True)
