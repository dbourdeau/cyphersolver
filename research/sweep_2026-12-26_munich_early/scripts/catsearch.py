"""Full-text search (IIIF Search API) in the BSB's printed catalogues. Args: volume bsb numbers, comma-separated, then terms. Cached in cs/. Prints counts and hits with scan page."""
import sys,json,re,urllib.parse
from mdz import get,API
sys.stdout.reconfigure(encoding='utf-8')
for q in sys.argv[2:]:
    for v in sys.argv[1].split(','):
        b=f'bsb{int(v):08d}'; f=f"cs/{b}_{re.sub(r'[^0-9A-Za-zäöüß]','_',q)}.json"
        if not get(API+f'services/search/v1/{b}?q='+urllib.parse.quote(q),f): 
            print(f'## {q} [{v}]: no answer'); continue
        d=json.load(open(f,encoding='utf8')); pg={a['@id']:re.search(r'canvas/(\d+)',a['on'])[1] for a in d.get('resources',[])}
        print(f"## {q} [{v}]: {len(d.get('hits',[]))}",flush=True)
        for h in d.get('hits',[]): print('  p.',pg.get(h['annotations'][0]),(h.get('before','')+' <<'+h['match']+'>> '+h.get('after','')).replace('\n',' '),flush=True)
