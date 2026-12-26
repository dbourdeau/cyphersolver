import sys,json,re,urllib.request,glob
# usage: zoom.py codex label region(pct:x,y,w,h|full) width out
c,l,r,w,o=sys.argv[1:6]
m=json.load(open(glob.glob(f'man/*{c}*')[0],encoding='utf-8'))
for v in m['sequences'][0]['canvases']:
    if str(v['label']).strip()==l:
        s=v['images'][0]['resource']['service']['@id'].rstrip('/')
        u=f'{s}/{r}/{w},/0/default.jpg'
        q=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
        open(o,'wb').write(urllib.request.urlopen(q,timeout=45).read());print(o,u);break
else: print('no label',[v['label'] for v in m['sequences'][0]['canvases']][:8])
