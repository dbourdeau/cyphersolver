"""BLB Karlsruhe pages: python blbimg.py <outdir> <width> 20763:32v ...  (20763 = record number from blb_oai.py; no page = list labels)."""
import sys, os, json, subprocess, time
out, width = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
def get(url, p):
    c = subprocess.run(['curl', '-s', '-L', '--http1.1', '-m', '60', '-A', 'Mozilla/5.0', '-o', p, '-w', '%{http_code}', url], capture_output=True, text=True).stdout
    time.sleep(2.3)
    if c in ('403', '429'): sys.exit('STOP ' + c + ' ' + url)
    return c
for a in sys.argv[3:]:
    i, _, page = a.partition(':'); mf = f'{out}/{i}.json'
    if not os.path.exists(mf): print(i, get(f'https://digital.blb-karlsruhe.de/i3f/v20/{i}/manifest', mf))
    d = json.load(open(mf, encoding='utf8')); cv = d['sequences'][0]['canvases']
    if not page: print(d.get('label'), len(cv), [x['label'] for x in cv]); continue
    hit = [x for x in cv if x['label'] in (page, f'[{page}]')]
    if not hit: print(i, page, 'no such label'); continue
    p = f'{out}/{i}_{page}.jpg'
    if not os.path.exists(p): print(i, page, get(f"{hit[0]['images'][0]['resource']['service']['@id']}/full/{width},/0/default.jpg", p), hit[0]['width'], hit[0]['height'])
