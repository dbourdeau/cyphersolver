# all pages of one Monte Cassino book, small, for its margins. args: book number, folder, optional size in percent
import urllib.request,urllib.error,time,os,sys,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lane import lane
k,D=sys.argv[1:3]; SZ=sys.argv[3] if len(sys.argv)>3 else '16'
os.makedirs(D,exist_ok=True); ids=json.load(open('cas/%s/ids.json'%k))
for i,x in enumerate(ids):
    f='%s/%04d.jpg'%(D,i)
    if os.path.exists(f) or any(w in x for w in ('piatto','dorso','taglio','color')): continue
    time.sleep(.8)
    try:
        with lane('cas'): b=urllib.request.urlopen(urllib.request.Request('https://omnes.dbseret.com/montecassino/iiif/2/%s/full/pct:%s/0/default.jpg'%(x,SZ),headers={'User-Agent':'manuscript-research-script/1.0'}),timeout=60).read()
        open(f,'wb').write(b)
    except urllib.error.HTTPError as e:
        print(e.code,x,flush=True)
        if e.code in (403,429): sys.exit()
    except Exception as e: print(e,x,flush=True)
print('DONE')
