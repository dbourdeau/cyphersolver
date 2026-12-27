"""Download IIIF manifests of digitised BnF volumes to man_<name>.json. Args: name:ark ..."""
import json,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor as TP
A=dict(x.split(':') for x in sys.argv[1:])
def go(k):
    for _ in range(3):
        try:
            r=json.loads(subprocess.run(['curl','-s','-m','20','-A','Mozilla/5.0',f'https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/{A[k]}/manifest.json'],capture_output=True).stdout)
            if r.get('items'): json.dump(r,open(f'man_{k}.json','w')); it=r['items']; l=[list(c['label'].values())[0][0] for c in it]; return k,len(it),it[0].get('width'),l[:1]+l[len(l)//2:len(l)//2+2]
        except Exception as e: pass
        time.sleep(3)
    return k,'FAIL'
with TP(3) as ex:
    for r in ex.map(go,A): print(*r)
