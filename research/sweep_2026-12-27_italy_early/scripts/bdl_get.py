# end leaves of books on bdl.servizirl.it, by the public reader's own page list. args: item ids. stops at the first 403/429
import urllib.request,urllib.error,json,sys,os,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lane import lane
H={'User-Agent':'manuscript-research-script/1.0'}
def get(u):
    time.sleep(.8)  # lets a waiting zoom go first
    with lane('bdl',3): return get1(u)
def get1(u):
    for a in range(2):
        try: b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read(); return b
        except urllib.error.HTTPError as e:
            print('HTTP',e.code,u,flush=True)
            if e.code in (403,429): sys.exit()
            return b''
        except Exception as e: print('ERR',str(e)[:80],flush=True); time.sleep(45)
    return b''
for i in sys.argv[1:]:
    try: P=json.loads(get('https://www.bdl.servizirl.it/bdl/public/rest/json/item/%s/bookreader/pages'%i))
    except Exception as e: print(i,'no page list',flush=True); continue
    n=len(P); D='bdl/%s'%i; os.makedirs(D,exist_ok=True); print(i,n,flush=True)
    # full pages only: spines and edges are narrow or marked doublePage; the last two full pages are pastedown and cover
    F=[k for k in range(n) if not P[k]['doublePage'] and P[k]['readerWidth']*1.8>P[k]['readerHeight']]
    for k in sorted(set(F[2:8]+F[-12:-1])):
        f='%s/%04d.jpg'%(D,k+1)
        if os.path.exists(f): continue
        b=get('%siiif/2/%s/full/,950/0/default.jpg'%(P[k]['cantaloupeUrl'],P[k]['idMediaServer']))
        if b[:2]==b'\xff\xd8': open(f,'wb').write(b)
print('DONE')
