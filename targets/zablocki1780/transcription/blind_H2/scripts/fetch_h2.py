#!/usr/bin/env python3
"""H2 copy of h1/scripts/fetch_h1.py: CLOSED set reduced (H2 opened) and disk pause lowered from 2 GB to 0.3 GB (disk had ~1.2 GB free). Polite AGAD photo fetcher: plain GET, one request per second, refuses closed scans, pauses (exits) under 0.3 GB free.
Run: python3 -I fetch.py <size: max|mid> <unit> <outdir> <scan> [<scan> ...]
Writes <outdir>/s###.jpg and appends 'sha256  path  url  bytes  utc' to <outdir>/SHA256_FETCH.tsv."""
import sys, os, time, hashlib, shutil, urllib.request, datetime
LISTS = {'14': 'list_14.txt', '21': 'list_21.txt', '372': 'list_372.txt', '373': 'list_373.txt'}
RAW = '/home/claude/zablocki1780/raw/'
# H2 opened 4 Dec 2026 after key v8 freeze (hash posted on #1023 ~2026-12-04T01:05Z per caller). H2 scans removed from the closed set; other closed ranges kept.
CLOSED = {'14': set(range(25, 36)) | set(range(58, 69)) | set(range(80, 93)) | set(range(134, 146)) | set(range(182, 195)),
          '21': set(), '372': set(), '373': set()}
size, unit, out = sys.argv[1:4]
scans = [int(x) for x in sys.argv[4:]]
h = dict(l.split() for l in open(RAW + LISTS[unit]))
os.makedirs(out, exist_ok=True)
log = open(os.path.join(out, 'SHA256_FETCH.tsv'), 'a')
for s in scans:
    if s in CLOSED[unit]:
        print('REFUSED closed scan', unit, s); continue
    f = os.path.join(out, 's%03d.jpg' % s)
    if os.path.exists(f) and os.path.getsize(f) > 0:
        continue
    if shutil.disk_usage('/home/claude').free < 0.3 * 1024 ** 3:
        sys.exit('PAUSE: under 0.3 GB free')
    url = 'https://photos.szukajwarchiwach.gov.pl/%s_%s' % (h[str(s)], size)
    try:
        data = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (research fetch)'}), timeout=60).read()
    except Exception as e:
        print('FAIL', unit, s, e); time.sleep(1); continue
    open(f, 'wb').write(data)
    d = hashlib.sha256(data).hexdigest()
    log.write('%s\t%s\t%s\t%d\t%s\n' % (d, f, url, len(data), datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')))
    log.flush()
    time.sleep(1)
print('done', unit, size, len(scans))
