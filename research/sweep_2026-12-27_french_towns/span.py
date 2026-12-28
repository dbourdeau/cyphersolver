# span.py idx from to width : whole canvases, for the leaves next to a seed
import json,sys,time,urllib.request,glob
i,a,b,w=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
L=max((json.load(open(p,encoding='utf8'))['sequences'][0]['canvases'] for p in glob.glob(f'dl/man/{i:04d}.*.json') if p.split('.')[-2].isdigit()),key=len)
print(len(L))
for j in range(a,min(b,len(L)-1)+1):
    u=L[j]['images'][0]['resource']['service']['@id']
    r=urllib.request.urlopen(urllib.request.Request(f'{u}/full/{w},/0/default.jpg',headers={'User-Agent':'Mozilla/5.0'}),timeout=90)
    open(f'crops/sp{i}_{j}.jpg','wb').write(r.read()); print(j,L[j]['label']); time.sleep(2.2)
