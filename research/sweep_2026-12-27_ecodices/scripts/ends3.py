# ends2.py with the list order kept across collections (early3.json, true pre-1100 dates only): pastedowns, flyleaves other than modern V/N ones, first 5 and last 5 numbered pages; serves pgq.txt (crop requests) between images
# usage: ends2.py list.json col1,col2 width ; tops up books already begun by ends.py
import json,sys,subprocess,os,re,time
R=json.load(open(sys.argv[1],encoding='utf-8')); cols=sys.argv[2].split(','); W=sys.argv[3]
SKIP=re.compile(r'cover|spine|edge|view|ruler|card|scale|colou?r|digital|^tail$|^head$|profil|^[VN]\d+[rv]?$',re.I)
def get(u,f,mn):
    if os.path.exists(f) and os.path.getsize(f)>mn: return True
    for a in range(2):
        r=subprocess.run(['curl','-s','-L','-m','50','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True); time.sleep(2)
        if r.stdout in('403','429'): sys.exit('BLOCKED '+r.stdout+' '+u)
        if os.path.exists(f) and os.path.getsize(f)>mn: return True
        time.sleep(4)
    print('fail',r.stdout,u,flush=True); return False
def man(ms):
    mf=f'man/{ms}.json'
    if not get(f'https://www.e-codices.unifr.ch/metadata/iiif/{ms}/manifest.json',mf,500): return None
    try: return json.load(open(mf,encoding='utf-8'))['sequences'][0]['canvases']
    except Exception as e: print('bad',ms,e); return None
def queue():
    if not os.path.exists('pgq.txt'): return
    q=open('pgq.txt').read().splitlines(); os.remove('pgq.txt')
    for l in q:
        p=l.split('|')
        if len(p)<3: continue
        ms,w,lab=p[:3]; reg='full'
        if ms=='desc':
            f='desc/'+lab.replace('/','_')+'.html'; print('DESC',lab,get(f'https://www.e-codices.unifr.ch/en/description/{lab}',f,1000),flush=True); continue
        if '@' in lab: lab,reg=lab.split('@')
        cv=man(ms) or []; x=[x for x in cv if str(x['label'])==lab]
        if not x: print('no',l,flush=True); continue
        f=f"pg/{ms}_{re.sub('[^0-9A-Za-z]','_',lab)}{'' if reg=='full' else '_'+reg.replace(',','_')}.jpg"
        get(re.sub(r'/full/[^/]+/0/',f'/{reg}/{w},/0/',x[0]['images'][0]['resource']['@id']),f,1000); print('PG',f,x[0]['width'],x[0]['height'],flush=True)
if __name__=='__main__':
    for c in ['']:
        for k,y,dt,t in sorted(R,key=lambda r:r[1]):
            ms=k.replace('/','-'); queue()
            if os.path.exists('done2.txt') and ms in open('done2.txt').read().split(): continue
            cv=man(ms)
            if not cv: continue
            idx=[i for i,x in enumerate(cv) if not SKIP.search(str(x['label']))]
            pick=idx if len(idx)<=11 else idx[:5]+idx[-5:]
            os.makedirs(f'img/{ms}',exist_ok=True)
            # ends.py numbers images among non-cover leaves; ends2 uses the label to avoid a second copy
            have={f[5:-4] for f in os.listdir(f'img/{ms}')}
            for i in pick:
                l=re.sub('[^0-9A-Za-z]','_',str(cv[i]['label']))
                if l in have: continue
                u=re.sub(r'/full/[^/]+/0/',f'/full/{W},/0/',cv[i]['images'][0]['resource']['@id'])
                get(u,f'img/{ms}/{i:04d}_{l}.jpg',2000); queue()
            open('done2.txt','a').write(ms+'\n')
            open('done2_full.txt','a').write(f'{ms}\t{y}\t{dt}\t{t}\n'.encode('ascii','replace').decode()); print(ms,len(cv),flush=True)
    while True: queue(); time.sleep(5)
