"""Give each record a target (folder that holds the message or its key) and catalogue ids; writes assigned.json."""
import json, re, os, collections, pathlib
from common import ROOT, HERE, records
cat = {str(e['id']): e for e in json.loads((ROOT / 'catalogue.json').read_text(encoding='utf8'))['entries']}
out = []
for x in records():
    cs = ' '.join(v for k, v in x['fields'].items() if k.startswith('Cyphersolver') or k in ('Why',))
    sec = re.match(r'(?:targets/)?([a-z][a-z0-9_]+)', x['section'] or '')
    t = sec.group(1) if sec and (ROOT / 'targets' / sec.group(1) / 'profile.json').exists() else None
    if not t:
        m = re.search(r'targets/([a-z][a-z0-9_]+)/', cs)
        if m and (ROOT / 'targets' / m.group(1)).is_dir():
            t = m.group(1)
    if t == 'kodst1920' and x['part'] == 1:
        t = None                     # not documents of the target, only its key (George's own check)
    ids = re.findall(r'catalogue (?:entry |no\. )?(\d{3,5})|/solve/(\d{3,5})\.html', x['title'] + ' ' + cs + ' ' + x['section'], re.I)
    ids = sorted({a or b for a, b in ids if (a or b) in cat})
    out.append({**x, 'target': t, 'cat': ids})
n = collections.Counter(c for x in out for c in x['cat'])
for x in out:
    x['cat_kind'] = {c: ('group' if n[c] > 1 or re.search(r'radiograms|telegrams|letters|messages', cat[c]['title'], re.I) else 'single') for c in x['cat']}
(HERE / 'assigned.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf8', newline='\n')
if __name__ == '__main__':
    print(collections.Counter(x['target'] for x in out).most_common())
    g = collections.Counter((c, k) for x in out for c, k in x['cat_kind'].items())
    for (c, k), v in sorted(g.items()):
        if k == 'group': print('group', c, v, cat[c]['title'][:90], '| outcome:', cat[c].get('outcome'))
    print('single entries:', sum(1 for (c, k) in g if k == 'single'))
    print('no target, no catalogue:', sum(1 for x in out if not x['target'] and not x['cat']))
