"""Post-hoc check against the printed 1876 codebook (NARA T1171 roll 1, catalog 417267710; NARA's OCR text of the page images).
A group PPPEE is entry EE on printed page PPP. For each code group of the settled texts, report whether the content words of its
meaning (period gloss, or the aligned clear-copy phrase for Woodford/Hanna) occur in the OCR text of page PPP, and the same for a
control page (PPP+7). Usage (from this folder): python3 -I codebook_pagecheck.py t1171_ocr.json settled_tokens.tsv settled_tokens_batch2.tsv aligned_clearcopy.tsv
(the OCR file is downloaded on first run and is not committed) """
import json, re, sys, collections, os, urllib.request
if not os.path.exists(sys.argv[1]):   # NARA's OCR of the 587 page images, fetched once (about 1.7 MB)
    req = urllib.request.Request('https://catalog.archives.gov/proxy/extractedText/417267710?limit=1000&page=1',
                                 headers={'User-Agent': 'redcode1898-check (single request)'})
    open(sys.argv[1], 'wb').write(urllib.request.urlopen(req, timeout=120).read())
ext = json.load(open(sys.argv[1]))['digitalObjects']
pages = {}
for i, o in enumerate(ext):
    t = o.get('extractedText') or ''
    head = re.findall(r'\b(\d{3})\b', '\n'.join(t.splitlines()[:12]))
    if head:
        p = collections.Counter(head).most_common(1)[0][0]
        pages.setdefault(int(p), '')
        pages[int(p)] += '\n' + t.lower()
STOP = set('a an the of to in on at for by and is it its i my we be was were has have had will with as that this from or not no'.split())
def words(s): return [w for w in re.findall(r'[a-z]+', s.lower()) if w not in STOP and len(w) > 2]
def hit(page, ws):
    t = pages.get(page, '')
    return bool(t) and any(re.search(r'\b' + re.escape(w[:6]), t) for w in ws)
res = []
for fn in sys.argv[2:]:
    for l in open(fn).read().splitlines()[1:]:
        r = l.split('\t') + [''] * 7
        if not r[4].isdigit() or not r[5]: continue
        n = int(r[4]); ws = words(r[5])
        if not ws: continue
        res.append((r[0], r[4], r[5], hit(n // 100, ws), hit(n // 100 + 7, ws), n // 100 in pages))
ok = sum(1 for x in res if x[3]); ctl = sum(1 for x in res if x[4]); have = sum(1 for x in res if x[5])
print('pages found in OCR: %d; groups checked %d (page present for %d): meaning on its page %d, on control page %d' % (len(pages), len(res), have, ok, ctl))
by = collections.defaultdict(lambda: [0, 0, 0])
for x in res:
    by[x[0]][0] += 1; by[x[0]][1] += x[3]; by[x[0]][2] += x[4]
for k, v in sorted(by.items()): print('  %-22s groups %2d  on page %2d  control %2d' % (k, *v))
for x in res:
    if x[5] and not x[3]: print('  miss:', x[0], x[1], x[2])
