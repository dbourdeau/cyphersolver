"""e-codices pages: python ecimg.py <outdir> <width> csg-0176:492 csg-0899:21 ...   Label match on the canvas ('21', '4r', 'Back cover').
With no page after the colon it prints the labels. 2.3 s between requests; stops at 403/429."""
import sys, os, json, subprocess, time
out, width = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
def get(url, p):
    c = subprocess.run(['curl', '-s', '-L', '--http1.1', '-m', '60', '-A', 'Mozilla/5.0', '-o', p, '-w', '%{http_code}', url], capture_output=True, text=True).stdout
    time.sleep(2.3)
    if c in ('403', '429'): sys.exit('STOP ' + c + ' ' + url)
    return c
for a in sys.argv[3:]:
    ms, _, page = a.partition(':')
    mf = os.path.join(out, ms + '.json')
    if not os.path.exists(mf):
        c = get(f'https://www.e-codices.unifr.ch/metadata/iiif/{ms}/manifest.json', mf)
        if c != '200': print(ms, c); os.remove(mf); continue
    cv = json.load(open(mf, encoding='utf8'))['sequences'][0]['canvases']
    if not page: print(ms, len(cv), [x['label'] for x in cv][:14], '...', [x['label'] for x in cv][-14:]); continue
    hit = [x for x in cv if x['label'] == page] or [x for x in cv if x['label'].lower() == page.lower()]
    if not hit: print(ms, page, 'no such label'); continue
    im = hit[0]['images'][0]['resource']; sid = im['service']['@id'] if 'service' in im else im['@id'].split('/full/')[0]
    p = os.path.join(out, f"{ms}_{page.replace(' ', '_')}.jpg")
    if not os.path.exists(p): print(ms, page, get(f'{sid}/full/{width},/0/default.jpg', p), hit[0]['width'], hit[0]['height'])
