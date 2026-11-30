import sys, json, time
from playwright.sync_api import sync_playwright
# usage: shoot.py out.png "url-query" [js to run before shot] [wait_s]
out, q = sys.argv[1], sys.argv[2]
js = sys.argv[3] if len(sys.argv) > 3 else ''
wait = float(sys.argv[4]) if len(sys.argv) > 4 else 25
with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1300, 'height': 850})
    logs = []
    pg.on('console', lambda m: logs.append(m.text) if m.type in ('error', 'warning') or 'VDBG' in m.text else None)
    pg.on('pageerror', lambda e: logs.append('PAGEERROR ' + str(e)))
    pg.goto('http://localhost:8766/ljs51-book/index.html?' + q + '&dbg', wait_until='load', timeout=120000)
    pg.wait_for_timeout(int(wait * 1000))
    if js:
        r = pg.evaluate(js)
        if r is not None: print('JS ->', r)
        pg.wait_for_timeout(int(float(sys.argv[5]) * 1000) if len(sys.argv) > 5 else 4000)
    pg.screenshot(path=out)
    for l in logs[:12]: print(l[:300])
    b.close()
