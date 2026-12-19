"""Enumerate every unit of 'Skrivelser till konungen' (SE/RA/1133) through the NAD API, then read each unit's JSON-LD record
and list ALL IIIF manifests it names (a unit can carry two image series; the 13 Nov sweep took only the first, which is dead
for 1133.07/26-35). Counts the images of each live series from its manifest.
python resolve.py <scratch dir>  -> units.json in this folder"""
import json, os, re, sys, time, requests
HERE = os.path.dirname(os.path.abspath(__file__)); SP = sys.argv[1]
H = {'User-Agent': 'curl/8.0'}; HI = {'User-Agent': 'Mozilla/5.0', 'Referer': 'https://sok.riksarkivet.se/'}
def get(u, h=H, **kw):
    for a in range(3):
        try:
            r = requests.get(u, headers=h, timeout=90, **kw)
            if r.status_code in (403, 429): raise SystemExit(f'{r.status_code} on {u}: stop')
            return r
        except requests.RequestException: time.sleep(5)
    return None
ep = SP + '/enum1133.json'
if os.path.exists(ep): items = json.load(open(ep, encoding='utf-8'))
else:
    items = []; off = 0
    while True:
        d = get('https://data.riksarkivet.se/api/records', params={'text': '*', 'max': 100, 'offset': off, 'facet': 'PartOfArchive:Skrivelser till konungen'}).json()
        items += d['items']; off += 100; time.sleep(2)
        if off >= d['totalHits']: break
    json.dump(items, open(ep, 'w', encoding='utf-8'), ensure_ascii=False)
up = HERE + '/units.json'; U = json.load(open(up, encoding='utf-8')) if os.path.exists(up) else {}
want = lambda ref: re.search(r'1133\.0[1-5]/', ref) or re.search(r'1133\.07/~/(2[6-9]|3\d)$', ref)
for it in sorted(items, key=lambda x: x['metadata'].get('referenceCode', '')):
    m = it['metadata']; ref = m.get('referenceCode', '')
    if not want(ref) or ref in U: continue
    t = get(f"https://data.riksarkivet.se/archive/{it['id']}.jsonld").text; time.sleep(2)
    mans = list(dict.fromkeys(re.findall(r'arkis!([0-9A-Z]+)/manifest', t))); ser = {}
    for man in mans:
        r = get(f'https://lbiiif.riksarkivet.se/arkis!{man}/manifest', HI); time.sleep(2)
        ser[man] = len(re.findall(r'"type":\s*"Canvas"', r.text)) if r is not None and r.status_code == 200 else 0
    U[ref] = dict(id=it['id'], type=it.get('type'), date=m.get('date'), note=m.get('note'), digitised=m.get('onlyDigitisedMaterials'), series=ser)
    print(ref, m.get('date'), ser, (m.get('note') or '')[:70].replace('\n', ' '), flush=True)
    json.dump(U, open(up, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
