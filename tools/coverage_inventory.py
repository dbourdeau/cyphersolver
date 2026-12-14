"""Fetch an archive's own list of volumes, so coverage is counted against what exists and not against what we touched.

    python tools/coverage_inventory.py --list       the Riksarkivet fonds named Diplomatica, with their sizes
    python tools/coverage_inventory.py              fetch every fonds in FONDS -> research/coverage_inventory/riksarkivet.json

Riksarkivet only so far (NAD API, data.riksarkivet.se; send User-Agent curl/8.0; one request about every 1.2 s).
Each row: ref, id, caption, date, fonds, path, dig (true when the archive has images online).
"""
import json, pathlib, sys, time, urllib.parse, urllib.request
OUT = pathlib.Path(__file__).resolve().parent.parent / 'research' / 'coverage_inventory' / 'riksarkivet.json'
API = 'https://data.riksarkivet.se/api/records'
FONDS = ['Diplomatica Turcica', 'Diplomatica Polonica', 'Diplomatica Muscovitica', 'Diplomatica Gallica', 'Diplomatica Hollandica',
         'Diplomatica Italica', 'Diplomatica Anglica', 'Diplomatica Danica', 'Diplomatica Germanica', 'Diplomatica Americana',
         'Diplomatica Maroccana', 'Diplomatica Hispanica', 'Diplomatica Portugallica', 'Diplomatica Helvetica', 'Diplomatica Brandenburgico-Borussica',
         'Diplomatica Persica', 'Diplomatica Scotica', 'Diplomatica Livonica', 'Skrivelser till konungen']


def get(**params):
    url = API + '?' + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'curl/8.0'}), timeout=90) as r:
                return json.load(r)
        except Exception as e:
            if attempt == 3: raise
            time.sleep(5)


def volumes(fonds, digitised):
    out, off = [], 0
    while True:
        p = dict(text='*', max=100, offset=off, facet=f'PartOfArchive:{fonds};ObjectType:Record')
        if digitised: p['only_digitised_materials'] = 'true'
        d = get(**p)
        out += d.get('items', [])
        off += 100; time.sleep(1.2)
        if off >= d.get('totalHits', 0): return out


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if '--list' in sys.argv:
        d = get(text='Diplomatica', max=1)
        for f in d['facets']:
            if f['name'] == 'PartOfArchive':
                for v in f['values']: print(v['hits'], v['value'])
        sys.exit()
    rows = {}
    for fonds in FONDS:
        allv = volumes(fonds, False)
        dig = {i['id'] for i in volumes(fonds, True)} if allv else set()
        for it in allv:
            m = it.get('metadata', {})
            if not m.get('referenceCode'): continue
            rows[it['id']] = dict(ref=m['referenceCode'], id=it['id'], caption=(it.get('caption') or '').strip(), date=m.get('date') or '', fonds=fonds,
                                  path=' / '.join(h['caption'].replace('\n', ' ').strip() for h in m.get('hierarchy', [])), dig=it['id'] in dig)
        print(fonds, len(allv), 'volumes,', len(dig), 'with images', flush=True)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps({'_about': 'Riksarkivet volumes by fonds, from the NAD API (tools/coverage_inventory.py). dig: images online.',
                               'fetched': time.strftime('%Y-%m-%d'), 'volumes': sorted(rows.values(), key=lambda r: r['ref'])},
                              ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
    print(len(rows), 'volumes ->', OUT)
