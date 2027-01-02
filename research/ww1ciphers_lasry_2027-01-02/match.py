"""Match each request to a target folder, a document of its profile and the catalogue entries it names -> matched.json."""
import collections
from common import *
R = req(); D, C = cat(); docs = {}; M = {}
def ids(t):
    if t not in docs:
        f = ROOT / 'targets' / t / 'profile.json'; p = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}
        docs[t] = [d['id'] for d in p.get('documents', [])]
    return docs[t]
FIX = {'swet1921-latin': 'swet1921_latin', 'nuevomundo1908': 'nuevomundo1908'}
for x in R:
    t = x['target']; f = x['file']; s = ' '.join((t, f, x['now'], x['should']))
    m = re.match(r'targets/([\w./-]+?)(?:/(?:profile\.json|NOTES\.md|README\.md|t[a-z]+/|[\w-]+\.\w+)|[ ;,(]|$)', f)
    fo = None
    for c in (m and m[1], FIX.get(t, t), (re.match(r'(\w+)', t) or [''])[0]):
        if c and (ROOT / 'targets' / c).is_dir(): fo = c; break
    cs = [int(i) for i in re.findall(r'(?:entry|entries|docs/solve/|solve/|catalogue(?: no\.)?|catalogue\.json) ?(\d{2,5})', s)]
    if f.startswith('targets/') is False or 'catalogue.json' in f: cs += [int(i) for i in re.findall(r'entry \w*?(\d{3,5})', s)]
    cs = list(dict.fromkeys(i for i in cs if i not in (int(x['m']),) or f'/{i}.html' in s))
    dm = re.search(r'\(?documents? ([^);:"]+?)(?:\)| "|;|:|,|$)', f + ' ') or re.search(r'on document ([^;]+)', x['should']) or re.match(r'document ([^:]+?)(?: has|:)', x['now'])
    doc = None
    if fo and dm:
        w = dm[1].strip(); doc = w if w in ids(fo) else next((d for d in ids(fo) if d.lower() == w.lower()), None)
        doc = doc or '?' + w
    M[x['no']] = dict(kind=x['kind'], m=int(x['m']), folder=fo, doc=doc, cat=[i for i in cs if i in C], gone=[i for i in cs if i not in C])
out('matched.json', M)
n = collections.Counter((v['kind'], 'folder' if v['folder'] else '-', 'doc' if v['doc'] and v['doc'][0] != '?' else '?doc' if v['doc'] else '-', 'cat' if v['cat'] else 'gone' if v['gone'] else '-') for v in M.values())
for k, v in sorted(n.items()): print(v, *k)
print('nowhere:', [(k, next(x for x in R if x['no'] == k)['target']) for k, v in M.items() if not v['folder'] and not v['cat']])
print('odd docs:', [(k, v['folder'], v['doc']) for k, v in M.items() if v['doc'] and v['doc'][0] == '?'][:40])
