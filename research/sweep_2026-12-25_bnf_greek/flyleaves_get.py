import re,json,subprocess,time,os,sys
from concurrent.futures import ThreadPoolExecutor
exec(open('../am/scan.py').read().replace("nt/","../am/nt/"))
K=re.compile(r'Magica|magic|iatrosoph|Medica \(|medicament|remedi|Astrologica|astrolog|Chymica|alchim|exorcism|incantat|Hermes|Kyranis|Salomon|Oneirocrit|onirocrit|sortes|Geomant|divinat|Tonitru|Brontolog|Selenodrom|Hippiatr|antidotari|therapeutic|amulett|charme|prière magique',re.I)
sel=[k for k in G if G[k]['g'] and K.search(G[k]['t'])]
def curl(u,o=None):
    for t in range(3):
        a=['curl','-s','-m','50','-A','Mozilla/5.0','-w','%{http_code}']+(['-o',o] if o else ['-o','-'])+[u]
        r=subprocess.run(a,capture_output=True).stdout
        if r[-3:]==b'200': return r[:-3]
        time.sleep(4*(t+1))
    return None
def one(k):
    a=G[k]['g'][-1]; r=curl(f'https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/{a}/manifest.json')
    if not r: return k,a,0,'nomanifest'
    try: n=len(json.loads(r)['items'])
    except Exception: return k,a,0,'bad'
    V=[v for v in list(range(2,7))+list(range(n-6,n)) if 1<v<=n]; V=sorted(set(V)); ok=0
    for v in V:
        o=f'im/{a}_{v}.jpg'
        if os.path.exists(o) and os.path.getsize(o)>3000: ok+=1; continue
        if curl(f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{a}/f{v}/full/900,/0/default.jpg',o) is not None: ok+=1
    return k,a,n,ok
with ThreadPoolExecutor(4) as ex, open('log.tsv','w',encoding='utf8') as f:
    for r in ex.map(one,sel): f.write('\t'.join(map(str,r))+'\n'); f.flush()
print('done',len(sel))
