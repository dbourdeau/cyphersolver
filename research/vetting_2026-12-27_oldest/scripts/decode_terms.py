"""DECODE keyword search under the name set in get.py; robots.txt checked once; stops at the first refusal."""
import html, re, sys, time, urllib.parse
from get import raw, allowed
B = 'https://de-crypt.org/decrypt-web/RecordsList?'
ok, why = allowed(B)
if not ok:
    sys.exit('DECODE not searched: ' + why)
for t in sys.argv[1:]:
    p = raw(B + urllib.parse.urlencode({'cmd': 'search', 'search': t, 'searchtype': ''})).read().decode('utf-8', 'replace')
    rows = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', r))).strip()[:200] for r in re.findall(r'<tr[^>]*data-rowindex.*?</tr>', p, flags=re.S)]
    print(f'DECODE "{t}": {len(rows)} row(s) on page 1', flush=True)
    for r in rows[:4]: print('    ', r)
    time.sleep(2.5)
