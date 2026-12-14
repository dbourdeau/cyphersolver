"""Sweep coverage: one row per archive volume, for docs/coverage.html (trial: BnF and Riksarkivet, plus any volume in sweep_coverage.json).

    python tools/build_coverage.py                check ../sweep_coverage.json and the colours; prints the counts
    python tools/build_coverage.py --next 20      the 20 best volumes to search next, with the reasons
    python tools/build_coverage.py --add my.json  check one or more sweep records and append them to sweep_coverage.json
    python tools/build_coverage.py --benchmark    volumes whose cipher images are known (the answer sheet)
    python tools/build_coverage.py --score f.json score a method: {volume id: [views it flagged]} against the answer sheet

Takes rows from ../sweep_coverage.json (one record per sweep), catalogue.json, research/leads.json, targets/*/profile.json
and the Riksarkivet sweep tables. docs/_coverage_page.py calls build(). The colours are Brice Dudout's (2 Dec 2026):
  green   cipher found       label: unread, read (or found, for a record not yet in the catalogue)
  orange  possible cipher    label: reported (a description says so) or flagged (a sweep did)
  red     every page swept, nothing found by that method
  grey    not fully swept    label: part, none
A catalogue search that found nothing never counts as a sweep. Withheld volumes never enter the list.
"""
import collections, json, os, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import coverage_facts as CF
ROOT = pathlib.Path(__file__).resolve().parent.parent
R = ROOT / 'research'
WITHHELD = {'bnf:fr:3029', 'bnf:fr:3092'}                       # Lasry's request: never published
HIDDEN = {'tsnsj479', 'fr3029', 'fr3029f134', 'fr3092', 'vindob11016', 'indus', 'lineara', 'linear_a', 'qaysarani1350', 'voynich'}
SKIP = {'duplicate', 'not_cipher', 'key_lookup'}
IMAGE = ('image', 'images', 'viewed', 'scan')
BAD = re.compile(r'SHELFMARK (?:DOUBTFUL|WRONG)|wrong volume|does not match', re.I)
MISS = []


def js(p):
    if p == 'sweep_coverage.json' and os.environ.get('SWEEP_COVERAGE'): p = os.environ['SWEEP_COVERAGE']      # a test file
    return json.loads((ROOT / p).read_text(encoding='utf-8'))


# ---- shelfmarks -------------------------------------------------------------
FONDS = [('naf', 'Nouvelles acquisitions françaises', r'(?:NAF|n\. ?a\. ?fr\.|nouvelles acquisitions fran[cç]aises)'),
         ('cc', 'Cinq cents de Colbert', r'(?:cinq cents (?:de )?colbert|500 (?:de )?colbert|colbert 500)'),
         ('melcolb', 'Mélanges de Colbert', r'm[eé]langes (?:de )?colbert'),
         ('clair', 'Clairambault', r'(?:clairambault|clair\.)'), ('dupuy', 'Dupuy', r'dupuy'), ('baluze', 'Baluze', r'baluze'),
         ('moreau', 'Moreau', r'moreau'), ('lorraine', 'Lorraine', r'lorraine'), ('brienne', 'Brienne', r'brienne'),
         ('ita', 'Italien', r'(?:italien|ital\.)'), ('esp', 'Espagnol', r'(?:espagnol|esp\.)'), ('lat', 'Latin', r'(?:latin|lat\.)'),
         ('ar', 'Arabe', r'arabe'), ('fr', 'Français', r'(?:fran[cç]ais|fr\.)')]
NAME = {k: n for k, n, _ in FONDS}
BNF = re.compile(r'(?<![\w.])(?:' + '|'.join(f'(?P<{k}>{p})' for k, _, p in FONDS)
                 + r')\s*(?:ms\.?\s*)?(?P<num>\d{1,5})(?!\d)(?:\s*-\s*(?P<to>\d{4,5}))?', re.I)
ELSEWHERE = re.compile(r'sibling|copy|copies|\bkeys?\b|printed|\balso\b|same letter|duplicate|\bcf\.|\bsee ', re.I)


def bnf_keys(text):
    text = text or ''
    if not re.search(r'\bBnF\b|Biblioth[eè]que nationale de France', text): return []
    out = []
    for i, part in enumerate(text.split(';')):
        if i and ELSEWHERE.search(part): continue
        if i == 0 and 'BnF' not in part and 'nationale de France' not in part: continue
        part = re.sub(r'\([^()]*\)', ' ', part)
        for m in BNF.finditer(part):
            f = next(k for k in NAME if m.group(k))
            a = int(m['num']); b = int(m['to']) if m['to'] else a
            if a <= b <= a + 30: out += [f'bnf:{f}:{n}' for n in range(a, b + 1)]
            more = re.match(r'(?:,\s*\d{4,5}(?!\d)(?: bis)?)+', part[m.end():])          # "NAF 3145, 3146, 3146 bis"
            if more: out += [f'bnf:{f}:{n}' for n in re.findall(r'\d{4,5}', more[0])]
    return list(dict.fromkeys(out))


UNITS, BYMAN = {}, {}


def norm(ref):
    """Skrivelser till konungen is cited both as 1133.07/~/3 and as 1133.07/3."""
    return re.sub(r'^(SE/RA/1133/1133\.\d+)/~/', r'\1/', ref)


def add_unit(u, ref=None):
    ref = ref or u.get('ref')
    if not ref: return
    ref = norm(ref)
    o = UNITS.setdefault(ref, {})
    for k in ('series', 'date', 'caption', 'title', 'note', 'n', 'man', 'id', 'path'):
        if u.get(k) and not o.get(k): o[k] = u[k]
    if o.get('man'): BYMAN[o['man']] = ref


INV = {}            # fonds -> [volumes, with images online]
OFFLINE = set()


def load_inventory():
    p = R / 'coverage_inventory' / 'riksarkivet.json'
    if not p.is_file(): return
    for v in json.loads(p.read_text(encoding='utf-8'))['volumes']:
        t = INV.setdefault(v['fonds'], [0, 0]); t[0] += 1; t[1] += v['dig']
        if v['dig']: add_unit(dict(v, series=v['fonds']))
        else: OFFLINE.add(norm(v['ref']))


def load_units():
    files = [f for pat in ('sweep_*/enum*.json', 'sweep_*riksarkivet*/units.json', 'sweep_*nordic_paging/units.json',
                           'sweep_*denmark_sweden_more/units.json', 'sweep_*/rik_units.json') for f in R.glob(pat)]
    for p in sorted(files):
        d = json.loads(p.read_text(encoding='utf-8'))
        if p.parent.name.endswith('denmark_sweden_more'): continue          # keyed by series id, no reference codes
        for ref, u in (d.items() if isinstance(d, dict) else ((None, u) for u in d)):
            if isinstance(u, dict): add_unit(u, ref)


def riks_keys(text):
    t = re.sub(r'(1133\.\d+)/~/', r'\1/', text or '')
    if ('Riksarkiv' not in t and 'SE/RA' not in t) or re.search(r'Oslo|RA-EA', t): return []
    out, rest = [], t
    for r in sorted((r for r in UNITS if r in t), key=len, reverse=True):
        at = 0
        while (i := rest.find(r, at)) >= 0:
            j = i + len(r); at = j
            if re.match(r'[\w/-]|[.,]\d', rest[j:j + 2]): continue
            out.append(r); rest = rest[:i] + '#' * len(r) + rest[j:]
            base = re.match(r'(.*?)/I/\d+/\d+$', r)                          # "…/I/6/9, I/6/10 and I/7/16"
            for s in re.findall(r'\bI/\d+/\d+', rest[j:].split('(')[0]) if base else ():
                if f'{base[1]}/{s}' in UNITS: out.append(f'{base[1]}/{s}')
    if not out:
        out = [x.rstrip('.,;:') for x in re.findall(r'SE/(?:RA|KrA|HLA)/(?:[^,;(\s]|,\d| \([a-z]\)| (?!image|fol|ff?\.|and )[A-Z0-9][^\s,;(]*)+', t)]
    if not out and (m := re.search(r'Oxenstiern\w+[^;]*?\bE (\d{3,4})\b', t)):
        out = [f'Oxenstiernska samlingen E {m[1]}']
    return ['riks:' + x for x in dict.fromkeys(out)]


def keys_of(t):
    return [k for k in bnf_keys(t) + riks_keys(t) if k not in WITHHELD]


# ---- evidence ----------------------------------------------------------------
EV = collections.defaultdict(list)


def item(key, state, seen, label, href, src, cp=()):
    EV[key].append(dict(kind='item', state=state, seen=seen, label=label, href=href, src=src, cp=list(cp)))


def pages_of(keys, *texts):
    """Cipher image numbers an entry names, kept only when it sits in one volume."""
    return CF.item_pages(' '.join(t or '' for t in texts), views_only=keys[0].startswith('bnf')) if len(keys) == 1 else []


def items():
    for e in js('catalogue.json')['entries']:
        ks = keys_of(e['shelfmark'])
        for k in ks:
            item(k, 'open', e.get('seen') in IMAGE, e['title'], f'solve/{e["id"]}.html', f'cat. {e["id"]}', pages_of(ks, e['shelfmark'], e.get('folio_note')))
    for e in js('research/leads.json')['leads']:
        v = (e.get('vetting') or {}).get('verdict')
        if v in SKIP or v == 'open' or BAD.search(e.get('vetting_note') or ''): continue
        ks = keys_of(e['shelfmark'])
        for k in ks:
            item(k, {'read': 'read', 'partly_read': 'part'}.get(v, 'open'), e.get('seen') in IMAGE, e['title'], '', f'lead {e["id"]}', pages_of(ks, e['shelfmark'], e.get('folio_note')) if e.get('seen') in IMAGE else ())
    for p in sorted((ROOT / 'targets').glob('*/profile.json')):
        d = json.loads(p.read_text(encoding='utf-8')); t = p.parent.name
        if t in HIDDEN or d.get('outcome', {}).get('texts_withheld'): continue
        for doc in d.get('documents', []):
            st = {'read': 'read', 'read in part': 'part', 'not read': 'open'}.get(doc.get('read'))
            if not st: continue
            ks = keys_of(doc.get('shelfmark'))
            for k in ks: item(k, st, True, d.get('title', t), '', f'target {t}', pages_of(ks, doc.get('shelfmark')))


def ids_in(cell):
    """Image-series ids in a table cell, with ranges such as R0003620-R0003625 and R0003608-10."""
    out = []
    for a, b in re.findall(r'\b([A-Z]?\d{7,8})(?:-([A-Z]?\d{2,8}))?', cell):
        out.append(a)
        if not b: continue
        pre = re.match(r'[A-Z]?', a)[0]; lo = a[len(pre):]; hi = b.lstrip('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        hi = int(lo[:len(lo) - len(hi)] + hi)
        if 0 < hi - int(lo) < 20: out += [pre + str(n).zfill(len(lo)) for n in range(int(lo) + 1, hi + 1)]
    return out


def check(key, **kw):
    EV[key].append(dict(kind='check', by='Project AI', method=kw.pop('method', 'AI page check'), **kw))


def tables():
    """The per-volume tables: | Volume | Series id | Images | Seen | Verdict |"""
    for folder, date, full in (('sweep_2026-11_riksarkivet_turcica', '2026-11-05', False),
                               ('sweep_2026-11_riksarkivet_west', '2026-11-06', False),
                               ('sweep_2026-11_riksarkivet_consuls', '2026-11-06', True)):
        src = f'research/{folder}/findings.md'
        for line in (ROOT / src).read_text(encoding='utf-8').splitlines():
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            if not line.startswith('|') or len(c) < 5 or c[0] == 'Volume' or set(c[0]) <= set('-'): continue
            for man in ids_in(c[1]):
                ref = BYMAN.get(man)
                if not ref:
                    MISS.append((folder, man, c[0][:40])); continue
                ver = c[4]
                cipher = bool(re.search(r'\*\*(?:cipher|code|new cipher|Every cipher)', ver))
                glossed = (not re.search(r'unglossed|\bbare\b|new cipher', ver)
                           and bool(re.search(r'glossed|decipherment|interlinear|deciphered copy', ver)))
                n = UNITS[ref].get('n'); k = 24 if 'turcica' in folder else 15
                whole = full or bool(n and n <= k) or bool(re.search(r'\(all\)|all images', c[3]))
                one = len(ids_in(c[1])) == 1
                check('riks:' + ref, date=date, extent='all' if whole else 'part', result='cipher' if cipher else 'none',
                      state='read' if glossed else 'unread', source=src, seen=n if whole else k, cp=CF.verdict_pages(ver, n) if cipher and one else [],
                      pages=(f'all {n} images' if whole else f'{k} of {n} images, spread evenly') if n else 'a sample of the images',
                      limit='Viewed small. Short codes inside a clear sentence could be missed.' if whole else '')


def samples():
    """Later sampling passes: tables keyed by image series, and passes whose notes name the volumes only by number."""
    for folder in ('sweep_2026-11-11_riksarkivet_papers', 'sweep_2026-11-11_riksarkivet_paging'):
        src = f'research/{folder}/README.md'
        for line in (ROOT / src).read_text(encoding='utf-8').splitlines():
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            if not line.startswith('|') or len(c) != 4 or re.match(r'\d+ \(', c[0]): continue     # the 1133.08 table is in reports()
            for man in ids_in(c[1]):
                ref = BYMAN.get(man)
                if not ref:
                    MISS.append((folder, man, c[0][:40])); continue
                cip = '**cipher' in c[3]; k = re.match(r'\d+', c[2]); k = int(k[0]) if k else None; n = UNITS[ref].get('n')
                check('riks:' + ref, date='2026-11-11', extent='part', result='cipher' if cip else 'none', state='read' if 'glossed' in c[3] else 'unread',
                      pages=f'{k} of {n} images' if k and n else 'a small sample of images', source=src, seen=k,
                      cp=CF.nums(re.search(r'images ([\d, -]+)', c[3])[1], n) if cip and re.search(r'images ([\d, -]+)', c[3]) else [])
    byend = {}
    for r in UNITS:
        if m := re.search(r'/E (\d{4}(?: B)?)(?: \(\d+\))?$', r): byend.setdefault(m[1], []).append(r)
    for man, n in (('R0003396', 5134), ('R0003397', 5135), ('R0003398', 5136), ('R0003399', 5137), ('R0003400', 5138), ('R0003401', 5139), ('R0003402', 5140), ('R0003403', 5141)):
        if man in BYMAN: byend[str(n)] = [BYMAN[man]]            # Reuterholm: the reference code does not end in the E number
    def named(nums, date, src, pages, **kw):
        for n in nums:
            refs = byend.get(str(n), [])
            if len(refs) != 1:
                MISS.append((src, f'E {n}', str(refs))); continue
            check('riks:' + refs[0], date=date, extent='part', result='none', pages=pages, source=src, method='program, then by eye', **kw)
    src = 'research/sweep_2026-11-14_riksarkivet_more/README.md'
    named([*range(5134, 5142), *range(5712, 5717), 1329, 1330, 1358, 1387, 1494, 1521, '1646 B', 1656, 6616, 6633, 6634, 6636, 6648, 6700, 6706],
          '2026-11-14', src, 'a program scored every second to sixth image; 36 images were looked at', seen=36, prog=0.25)
    named([6618, 6619, 6620, 6621, 6706], '2026-11-15', 'research/sweep_2026-11-15_riksarkivet_ericsberg/README.md', 'a program scored about a third of the images; the top ones were looked at', prog=0.33)


def reports():
    src = 'research/sweep_2026-11-11_riksarkivet_paging/README.md'
    tab = {}
    for line in (ROOT / src).read_text(encoding='utf-8').splitlines():
        if m := re.match(r'\| (\d+) \(', line):
            c = line.split('|'); n = int(c[2].split(',')[1])
            tab[int(m[1])] = CF.nums(re.sub(r'\([^()]*\)', ' ', c[3]), n) + CF.nums(' '.join(re.findall(r'\*\*([\d-]+)\*\*', c[4])), n)
    for v in range(7, 17):
        check(f'riks:SE/RA/1133/1133.08/{v}', date='2026-11-11', extent='all' if v == 7 else 'part', cp=tab.get(v, []), prog=1, method='AI page check' if v == 7 else 'program, then by eye',
              result='cipher' if v <= 13 else 'none', state='unread' if v == 12 else 'read', source=src,
              pages='all images' if v == 7 else 'a program picked one spot on every image; those spots were looked at')
    src = 'research/sweep_2026-11-13_nordic_paging/README.md'
    unread = {'R0000795', 'R0000791', 'R0000783', 'R0000624', 'R0000623'}
    glossed = {'R0000785', 'R0002220', 'R0001369', 'R0001371'}
    known = {'R0000795': '78, 79, 122', 'R0000791': '249-266', 'R0000783': '197-199', 'R0000624': '55-58', 'R0000623': '356-357', 'R0001369': '262',
             'R0001371': '96, 99', 'R0002220': '4-5, 156, 205', 'R0000785': '100, 106'}
    for man in ('R0000621 R0000622 R0000623 R0000624 R0000625 R0000781 R0000782 R0000783 R0000784 R0000785 R0000791 R0000792 '
                'R0000793 R0000794 R0000795 R0000806 R0000807 R0000808 R0000809 R0002220 R0002225 R0001366 R0001367 R0001368 '
                'R0001369 R0001370 R0001371').split():
        ref = BYMAN.get(man)
        if not ref:
            MISS.append(('nordic', man, '')); continue
        check('riks:' + ref, date='2026-11-13', extent='part', result='cipher' if man in unread | glossed else 'none',
              state='unread' if man in unread else 'read', source=src, prog=1, seen=64, cp=CF.nums(known.get(man, '')), method='program, then by eye',
              pages='a program scored every image; the top 64 were looked at')
    for r in register():
        k = key_of(r)
        if k in WITHHELD: continue
        INST[k] = r
        if r['status'] == 'grey' and r['extent'] == 'all': continue
        if r['status'] == 'grey' and not r.get('pages'): continue              # listed as worth sweeping
        res = {'green': 'cipher', 'orange': 'flagged'}.get(r['status'], 'none')
        c = dict(kind='check', by=r['by'], date=r['date'], extent=r['extent'], result=res, method=r['method'])
        for x in ('state', 'pages', 'limit', 'source', 'version', 'views', 'flagged', 'pieces', 'witness', 'catalogue', 'seen'):
            if r.get(x) is not None: c[x] = r[x]
        if r.get('scored'): c['prog'] = 1
        if r['extent'] == 'all' and r.get('views'): c['seen'] = r['views']
        c['fp'] = r.get('flagged_views') or []
        c['cp'] = (r.get('cipher_views') or []) if r.get('catalogue') or r['by'] == 'Project AI' else []
        if r.get('note') and (res == 'none' or r.get('catalogue') or r['by'] == 'Project AI'): c['note'] = r['note']
        EV[k].append(c)


INST = {}


def register():
    return js('sweep_coverage.json')['records']


def key_of(r):
    ks = bnf_keys(r['shelfmark']) + riks_keys(r['shelfmark'])
    if len(ks) == 1: return ks[0]
    slug = re.sub(r'[^a-z0-9]+', '-', r['institution'].lower()).strip('-')
    return f'x-{slug}:{r["shelfmark"]}'


def register_problems():
    bad, seen = [], set()
    for n, r in enumerate(register()):
        w = f'record {n} ({r.get("shelfmark")})'
        miss = [k for k in ('institution', 'shelfmark', 'date', 'by', 'method', 'extent', 'status') if not r.get(k)]
        if miss:
            bad.append(f'{w}: missing {miss}'); continue
        if key_of(r) in WITHHELD or re.search(r'\b(?:3029|3092)\b', r['shelfmark']) and 'nationale de France' in r['institution']: bad.append(f'{w}: withheld volume')
        if r['status'] not in ('green', 'orange', 'red', 'grey') or r['extent'] not in ('all', 'part'): bad.append(f'{w}: bad status or extent')
        if r['status'] == 'red' and r['extent'] != 'all': bad.append(f'{w}: red needs extent all')
        if r['status'] == 'green' and r.get('state') not in (None, 'read', 'unread'): bad.append(f'{w}: bad state')
        if not re.fullmatch(r'\d{4}-\d\d-\d\d', r['date']): bad.append(f'{w}: bad date')
        if r['method'] == 'TAMIS' and not re.fullmatch(r'\d+(\.\d+)*', str(r.get('version', ''))): bad.append(f'{w}: TAMIS needs a version such as 0.1')
        if r['method'] == 'TAMIS' and not r.get('link'): bad.append(f'{w}: TAMIS needs a link')
        if r.get('link') and not re.match(r'https?://', r['link']): bad.append(f'{w}: bad link')
        for x in ('flagged_views', 'cipher_views'):
            if r.get(x) is not None and not (isinstance(r[x], list) and all(type(p) is int and 0 < p <= r.get('views', 10 ** 6) for p in r[x])): bad.append(f'{w}: {x} must be a list of view numbers')
        if r.get('view_url') and not re.match(r'https?://\S*\{n\}', r['view_url']): bad.append(f'{w}: view_url needs {{n}} for the view number')
        for x in ('views', 'flagged', 'pieces', 'catalogue', 'seen'):
            if r.get(x) is not None and (type(r[x]) is not int or r[x] < 0): bad.append(f'{w}: {x} must be a whole number')
        if type(r.get('views')) is int and type(r.get('flagged')) is int and r['flagged'] > r['views']: bad.append(f'{w}: flagged is more than views')
        if r['status'] == 'green' and not r.get('catalogue') and r.get('note') and r['by'] != 'Project AI': bad.append(f'{w}: a find not in the catalogue carries no note')
        if not r.get('source') and not r.get('link'): bad.append(f'{w}: needs a source or a link')
        dup = (key_of(r), r['method'], r.get('version'), r['date'], r['by'])
        if dup in seen: bad.append(f'{w}: same sweep listed twice')
        seen.add(dup)
    return bad


def latest_tamis():
    v = [tuple(map(int, str(r['version']).split('.'))) for r in register() if r.get('method') == 'TAMIS' and r.get('version')]
    return max(v, default=None)


def status(ev):
    """(colour, label). Cipher found beats everything; a sweep that saw none does not cancel a report of one."""
    it = [e for e in ev if e['kind'] == 'item']; ch = [e for e in ev if e['kind'] == 'check']
    seen = [e for e in it if e['seen']]
    sight = [e for e in ch if e['result'] == 'cipher']
    if seen or sight:
        if any(e['state'] != 'read' for e in it): return 'green', 'unread'
        # a sweep's own "unread" is settled only by a later record of the same volume
        if not seen and any(e.get('state') == 'unread' for e in sight): return 'green', 'unread'
        if not seen and any(not e.get('state') for e in sight): return 'green', 'found'
        return 'green', 'read'
    if any(e['result'] == 'flagged' for e in ch): return 'orange', 'flagged'
    if it: return 'orange', 'reported'
    if any(e['extent'] == 'all' for e in ch): return 'red', 'none found'
    return 'grey', 'part' if ch else 'none'


def natural(s):
    return [(0, int(x), '') if x.isdigit() else (1, 0, x) for x in re.split(r'(\d+)', s)]


ARKS = {'15890': 'btv1b105073513', '15894': 'btv1b525216318', '15897': 'btv1b9057357p', '15898': 'btv1b90643252',
        '15902': 'btv1b9063602s', '15903': 'btv1b10501677p', '15904': 'btv1b9064051h', '15905': 'btv1b90638227',
        '15911': 'btv1b52521582d', '15891': 'btv1b525218150', '15900': 'btv1b525217736', '15906': 'btv1b90643237',
        '15566': 'btv1b9063929g', '15567': 'btv1b90639282', '15568': 'btv1b9063927n'}


def build():
    load_units(); load_inventory(); items(); tables(); samples(); reports()
    arks = {}
    for a, v in js('research/gallica_sweep/ark_shelfmarks.json').items():
        if m := re.match(r'Fran[cç]ais (\d+)$', v[0]): arks.setdefault(f'bnf:fr:{m[1]}', a)
    arks.update({f'bnf:fr:{n}': a for n, a in ARKS.items()})
    keys = set(EV) | {'riks:' + r for r in UNITS if r.startswith('SE/')} | set(arks)
    keys |= set(INST)
    top = latest_tamis()
    off = {f'bnf:fr:{n}' for n in (15892, 15893, 15895, 15896, 15899, 15901, 15907, 15908, 15909, 15910)}       # Bellièvre, not on Gallica
    keys |= off
    rows = []
    for k in sorted(keys - WITHHELD, key=natural):
        repo, ref = k.split(':', 1); ev = EV.get(k, [])
        if repo == 'bnf':
            f, n = ref.split(':')
            row = dict(id=k, archive='bnf', series=NAME[f], mark=f'{NAME[f]} {n}')
            if k in arks:
                row['link'] = f'https://gallica.bnf.fr/ark:/12148/{arks[k]}'; row['view'] = row['link'] + '/f{n}.item'; row['online'] = True
        elif repo.startswith('x-'):
            row = dict(id=k, archive=repo, institution=INST[k]['institution'], series=INST[k].get('fonds') or 'Volumes', mark=ref)
        else:
            u = UNITS.get(ref, {}); cap = (u.get('caption') or u.get('title') or '').strip()
            path = (u.get('path') or '').split(' / ')
            extra = path[-1].strip() if len(path) > 1 else ''
            note = re.sub(r'\s+', ' ', u.get('note') or '')[:110]
            title = ' · '.join(dict.fromkeys(x for x in (extra, cap or note) if x))
            series = u.get('series') or path[0].strip() or 'Other collections'
            row = dict(id=k, archive='riksarkivet', mark=ref, series='Oxenstiernska samlingen' if ref.startswith('Oxen') else series)
            if title: row['title'] = title
            if u.get('date'): row['date'] = re.sub(r'\s*-\s*$', '', u['date'])
            if u.get('id'): row['link'] = f'https://sok.riksarkivet.se/arkiv/{u["id"]}'
            if u.get('n'): row['images'] = u['n']
            if u.get('man'): row['view'] = f'https://sok.riksarkivet.se/bildvisning/{u["man"]}_' + '{n:05}'
            if u.get('id') and ref not in OFFLINE: row['online'] = True
            if ref in OFFLINE: row['offline'] = True
            row['_grp'] = u.get('path') or ref.rsplit('/', 1)[0]
        if k in INST:
            if INST[k].get('link'): row.setdefault('link', INST[k]['link'])
            if INST[k].get('views'): row.setdefault('images', INST[k]['views'])
            if INST[k].get('view_url'): row.setdefault('view', INST[k]['view_url'])
            if row.get('link'): row['online'] = True
        if k in off and not row.get('online'): row['offline'] = True
        row['status'], row['label'] = status(ev)
        tv = [tuple(map(int, str(e['version']).split('.'))) for e in ev if e.get('method') == 'TAMIS' and e.get('version') and e['extent'] == 'all']
        if row['status'] == 'red' and tv and max(tv) < top: row['older'] = True        # worth sweeping again with the current version
        its, seen = [], set()
        for e in ev:
            if e['kind'] != 'item' or (e['src'], e['state']) in seen: continue
            seen.add((e['src'], e['state']))
            its.append({x: e[x] for x in ('state', 'seen', 'label', 'href', 'src') if e[x] != ''})
        if its: row['items'] = its
        ch = [{x: e[x] for x in ('by', 'date', 'extent', 'result', 'state', 'pages', 'limit', 'note', 'source', 'method', 'version', 'views', 'flagged', 'pieces', 'witness', 'catalogue')
               if (e.get(x) or e.get(x) == 0 and x in ('flagged', 'pieces')) and not (x == 'state' and e['result'] == 'none')} for e in ev if e['kind'] == 'check']
        if ch: row['checks'] = ch
        CF.facts(row, ev)
        for c, e in zip(ch, [e for e in ev if e['kind'] == 'check']):
            if e.get('prog'): c['prog'] = e['prog']
        rows.append(row)
    # a series or sub-series node is not a volume: nothing known about it, and other rows sit under it
    marks = {r['mark'] for r in rows if r['archive'] == 'riksarkivet'}
    parents = {m.rsplit('/', i)[0] for m in marks for i in range(1, m.count('/') + 1)}
    rows = [r for r in rows if not (r['archive'] == 'riksarkivet' and r['mark'] in parents and not r.get('checks') and not r.get('items') and not r.get('images'))]
    test = CF.rank(rows)
    return {'volumes': rows, 'rank_test': test, 'misses': CF.misses(rows), 'inventory': INV}


def problems(d):
    bad = register_problems()
    bad += [f'duplicate {k}' for k, n in collections.Counter(r['id'] for r in d['volumes']).items() if n > 1]
    for r in d['volumes']:
        ch, it = r.get('checks', []), r.get('items', [])
        if r['archive'] == 'bnf' and re.search(r'\b(?:3029|3092)\b', json.dumps(r)): bad.append(f'withheld volume named in {r["id"]}')
        if r['status'] == 'red' and (it or not any(c['extent'] == 'all' for c in ch) or any(c['result'] != 'none' for c in ch)): bad.append(f'red without a full sweep: {r["id"]}')
        if r['label'] == 'read' and any(i['state'] != 'read' for i in it): bad.append(f'read with unread text: {r["id"]}')
        for c in ch:
            if c.get('source') and not c['source'].startswith('http') and not (ROOT / c['source']).is_file(): bad.append(f'no source: {r["id"]} {c["source"]}')
    return bad


def next_up(d, n=20):
    """The volumes to search next: online, not fully searched, no cipher confirmed yet, best score first."""
    rs = [r for r in d['volumes'] if r.get('score') is not None and r['status'] != 'green']
    return sorted(rs, key=lambda r: (-r['score'], natural(r['id'])))[:n]


def add_records(path):
    """Append the records in a JSON file (one record, a list, or {"records": [...]}) to sweep_coverage.json, if all are valid."""
    new = json.loads(pathlib.Path(path).read_text(encoding='utf-8'))
    new = new.get('records', [new]) if isinstance(new, dict) else new
    p = ROOT / 'sweep_coverage.json'; text = p.read_text(encoding='utf-8'); d = json.loads(text)
    before = set(register_problems())
    d['records'] += new
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    bad = [b for b in register_problems() if b not in before]
    if bad:
        p.write_text(text, encoding='utf-8', newline='\n')
        print('\n'.join(bad)); print('nothing added'); return 1
    print(f'{len(new)} record(s) added to sweep_coverage.json. Now run: python tools/build_coverage.py'); return 0


def benchmark(d):
    """Volumes where the cipher images are known: the answer sheet a search method is scored against."""
    return {r['id']: dict(mark=r['mark'], images=r.get('images'), view=r.get('view'), cipher=r['cp'])
            for r in d['volumes'] if r.get('cp') and r.get('view') and r['status'] == 'green'}


def score_run(d, path, near=1):
    """Score a method: the file maps a volume id (as --benchmark prints it) to the list of views the method flagged."""
    run = json.loads(pathlib.Path(path).read_text(encoding='utf-8')); B = benchmark(d); tot = [0, 0, 0, 0]
    for k, flagged in run.items():
        if k not in B:
            print(k, 'is not a benchmark volume'); continue
        cp = B[k]['cipher']; f = set(flagged)
        hit = [p for p in cp if any(abs(p - x) <= near for x in f)]
        extra = [x for x in f if not any(abs(p - x) <= near for p in cp)]
        print(f'{B[k]["mark"]}: found {len(hit)} of {len(cp)} known cipher images; {len(extra)} other views flagged (new cipher or false alarms: look at them)')
        tot[0] += len(hit); tot[1] += len(cp); tot[2] += len(extra); tot[3] += bool(hit)
    if run: print(f'total: {tot[0]} of {tot[1]} known cipher images found, in {tot[3]} of {len(run)} volumes; {tot[2]} other views flagged')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    a = sys.argv[1:]
    if a[:1] == ['--add']: sys.exit(add_records(a[1]))
    if a[:1] in (['--next'], ['--benchmark'], ['--score']):
        d = build()
        if a[0] == '--next':
            for r in next_up(d, int(a[1]) if len(a) > 1 else 20):
                print(f'{r["score"]:5.2f}  {r["mark"]}  {r.get("title", "")[:60]}  {r.get("date", "")}\n       {"; ".join(r["why"])}\n       {r.get("link", "")}')
        elif a[0] == '--benchmark': print(json.dumps(benchmark(d), ensure_ascii=False, indent=1))
        else: score_run(d, a[1])
        sys.exit()
    bad = register_problems()
    if not bad:
        d = build(); bad = problems(d)
        for a in sorted({r['archive'] for r in d['volumes']}):
            print(a, dict(collections.Counter(f'{r["status"]}/{r["label"]}' for r in d['volumes'] if r['archive'] == a)))
        if MISS: print(len(MISS), 'image series with no reference code:', MISS[:8])
    print('\n'.join(bad) or 'result: valid'); sys.exit(bool(bad))
