# region.py shelf page x0 y0 x1 y1 (fractions) out [width] : one IIIF region at full resolution
import sys,json,urllib.request,time
D,s,p,x0,y0,x1,y1,out=sys.argv[1:9]; m=json.load(open(f'{D}/rbme/img/{s.replace("&","et")}/m.json',encoding='utf-8'))
u=m['sequences'][0]['canvases'][int(p)-1]['images'][0]['resource']['service']['@id']
r=','.join('%.2f'%(100*float(a)) for a in (x0,y0,float(x1)-float(x0),float(y1)-float(y0)))
w=sys.argv[9] if len(sys.argv)>9 else 'full'
b=urllib.request.urlopen(urllib.request.Request(f'{u}/pct:{r}/{w}/0/default.jpg',headers={'User-Agent':'manuscript-research-script/1.0'}),timeout=90).read()
open(out,'wb').write(b); print(out,len(b))
