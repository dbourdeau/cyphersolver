# BNC Rome: full-size page from the public viewer's own zoom tiles (zoom.php -> DZI). args: item page out [x0 y0 x1 y1 fractions]
import urllib.request,sys,re,time,io,math,site
sys.path.append(site.getusersitepackages())
from PIL import Image
H={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}
def g(u):
    b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read(); time.sleep(2.1); return b
it,p,out=sys.argv[1:4]; box=[float(v) for v in sys.argv[4:8]] or [0,0,1,1]
x=g('http://digitale.bnc.roma.sbn.it/tecadigitale/zoom.php?p=manoscrittoantico/%s/%s/%s'%(it,it,p)).decode().strip()
d=g(x).decode(); print(d[:300])
ts=int(re.search(r'TileSize="(\d+)"',d)[1]); ov=int(re.search(r'Overlap="(\d+)"',d)[1]); W=int(re.search(r'Width="(\d+)"',d)[1]); HH=int(re.search(r'Height="(\d+)"',d)[1]); fm=re.search(r'Format="(\w+)"',d)[1]
L=math.ceil(math.log2(max(W,HH))); base=x[:-4]+'_files/%d/'%L
X0,Y0,X1,Y1=int(box[0]*W),int(box[1]*HH),int(box[2]*W),int(box[3]*HH); im=Image.new('RGB',(W,HH)); n=0
for c in range(X0//ts,(X1-1)//ts+1):
    for r in range(Y0//ts,(Y1-1)//ts+1):
        t=Image.open(io.BytesIO(g(base+'%d_%d.%s'%(c,r,fm)))); n+=1
        im.paste(t,(c*ts-(ov if c else 0),r*ts-(ov if r else 0)))
im.crop((X0,Y0,X1,Y1)).save(out,quality=93); print(W,HH,'tiles',n)
