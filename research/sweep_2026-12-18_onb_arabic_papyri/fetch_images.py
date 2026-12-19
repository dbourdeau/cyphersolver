"""Fetch screening images (up to 4 canvases, 900 px wide) for ONB Arabic papyrus records with an ONB-DTL object.
usage: python fetch_images.py <ap.jsonl[,more.jsonl]> <img_dir> <pool.json> [shard k/n]
Writes pool.json (one row per record: id, shelfmark, date, kind, dtl, files) as it goes. Resumable. One request a second."""
import json, os, re, subprocess, sys, time
src, out, poolp = sys.argv[1], sys.argv[2], sys.argv[3]
k_, n_ = (int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '0/1').split('/'))
os.makedirs(out, exist_ok=True)
def txt(r, tags):
    return ' '.join(v for t in tags for f in r.get(t, []) for v in f.values())
def shelf(r):
    for f in r.get('AVA', []):
        if 'd' in f: return f['d']
    m = re.search(r'\((P\.Vindob\.[^)]*)\)', txt(r, ('245',)))
    return m.group(1) if m else ''
import requests
S_ = requests.Session(); S_.headers['User-Agent'] = 'Mozilla/5.0 (research screening; low rate)'
last = [0.0]
def get(url, dest=None):
    for i in range(6):
        d = 0.7 - (time.time() - last[0])
        if d > 0: time.sleep(d)
        last[0] = time.time()
        try:
            r = S_.get(url, timeout=60)
        except Exception:
            time.sleep(0.5); continue
        if r.status_code == 200:
            if dest:
                open(dest, 'wb').write(r.content); return b'ok'
            return r.content
        if r.status_code in (404, 403, 410): return None
        time.sleep(3 * (i + 1))
    return None
pool = json.load(open(poolp, encoding='utf8')) if os.path.exists(poolp) else {}
recs = []
seen = set()
lines = [l for f_ in src.split(',') if os.path.exists(f_) for l in open(f_, encoding='utf8')]
for l in lines:
    r = json.loads(l)
    if r['id'] in seen: continue
    seen.add(r['id'])
    s = shelf(r)
    ara = any(f.get('a') == 'ara' for f in r.get('041', [])) or 'A. P.' in s or 'A. Ch.' in s
    dtl = [f['u'].rsplit('/', 1)[1] for f in r.get('856', []) if 'data.onb.ac.at/dtl/' in f.get('u', '')]
    if ara and dtl and ('A. ' in s or 'P.Vindob' in txt(r, ('245',))):
        recs.append((r, s, dtl[0]))
# letters, exercises, unclear and magical items first; then the rest
pri = re.compile(r'Brief|Schreibübung|unklar|Übung|Federprob|Amulett|magisch|Zeichen|unbekannt|unidentif', re.I)
recs.sort(key=lambda x: 0 if pri.search(txt(x[0], ('245', '520', '650'))) else 1)
recs = [x for i, x in enumerate(recs) if i % n_ == k_]
print(len(recs), 'records with images;', len(pool), 'done', flush=True)
n = 0
for r, s, dtl in recs:
    if r['id'] in pool: continue
    m = get('https://api.onb.ac.at/iiif/presentation/v3/manifest/DTL_' + dtl)
    files = []
    if m:
        try:
            man = json.loads(m)
            for k, c in enumerate(man.get('items', [])[:2]):
                b = c['items'][0]['items'][0]['body']
                sv = b.get('service', [{}]); sv = sv[0] if isinstance(sv, list) else sv
                sid = sv.get('id') or sv.get('@id')
                if not sid: continue
                f = os.path.join(out, '%s_%d.jpg' % (r['id'], k + 1))
                if os.path.exists(f) or get(sid + '/full/900,/0/default.jpg', f): files.append(os.path.basename(f))
        except Exception as e:
            print('err', r['id'], e, flush=True)
    pool[r['id']] = {'shelf': s, 'date': ' '.join(f.get('c', '') for f in r.get('264', [])),
                     'title': txt(r, ('245',))[:120], 'desc': txt(r, ('520',))[:400], 'dtl': dtl, 'files': files}
    n += 1
    if n % 10 == 0:
        json.dump(pool, open(poolp, 'w', encoding='utf8'), ensure_ascii=False); print(len(pool), flush=True)
json.dump(pool, open(poolp, 'w', encoding='utf8'), ensure_ascii=False)
print('done', len(pool), flush=True)
