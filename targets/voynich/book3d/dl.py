import json, os, sys, time, urllib.request
cs = json.load(open('canvases.json'))
for i, label, iid, w, h in cs:
    p = f'master/{i:03d}_{iid}.jpg'
    if os.path.exists(p) and os.path.getsize(p) > 50000: continue
    url = f'https://collections.library.yale.edu/iiif/2/{iid}/full/full/0/default.jpg'
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120) as r:
                data = r.read()
            open(p, 'wb').write(data); break
        except Exception as e:
            print('retry', i, e, flush=True); time.sleep(3 * (attempt + 1))
    time.sleep(0.6)
    print(i, label, os.path.getsize(p) if os.path.exists(p) else 'FAIL', flush=True)
