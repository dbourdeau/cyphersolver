# crop.py idx img x0 y0 x1 y1 (percent of full image) width -> crops/
import json,sys,subprocess,time
i,j=int(sys.argv[1]),int(sys.argv[2]); x0,y0,x1,y1=map(float,sys.argv[3:7]); w=sys.argv[7]
m=json.load(open(f'dl/man/{i:04d}.meta.json')); svc=[x for x in m['info'] if x[0]==j]
if svc: svc=svc[0][2]
else:
    import glob
    best=max((json.load(open(p,encoding='utf8'))['sequences'][0]['canvases'] for p in glob.glob(f'dl/man/{i:04d}.*.json') if p.split('.')[-2].isdigit()),key=len); svc=best[j]['images'][0]['resource']['service']['@id']
o=f'crops/{i:04d}_{j:04d}_{int(x0)}_{int(y0)}.jpg'; time.sleep(2)
print(subprocess.run(['curl','-s','-L','-m','60','-A','Mozilla/5.0 (compatible; research script)','-o',o,'-w','%{http_code}',f'{svc}/pct:{x0},{y0},{x1-x0},{y1-y0}/{w},/0/default.jpg'],capture_output=True,text=True).stdout,o,m['id'])
