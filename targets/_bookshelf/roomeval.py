"""Evaluate a JS expression in a reading-room page once its shelf (or room) is ready; print the JSON result.

    python -I targets/_bookshelf/roomeval.py "<url query>" "<js expression or arrow fn>" [--shot out.png] [--wait 6]
"""
import argparse, json
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument('query'); ap.add_argument('js')
ap.add_argument('--port', type=int, default=8981)
ap.add_argument('--shot'); ap.add_argument('--wait', type=float, default=6)
ap.add_argument('--ready', default="!!(window.__shelf && window.__shelf.books)")
ap.add_argument('--after', default=None, help='JS to run after the main expression, before the shot')
a = ap.parse_args()
with sync_playwright() as p:
    br = p.chromium.launch(channel='msedge', args=['--use-gl=angle', '--use-angle=swiftshader',
                                                     '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = br.new_page(viewport={'width': 1300, 'height': 850})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' else None)
    pg.goto(f'http://127.0.0.1:{a.port}/ljs51-book/{a.query}', wait_until='load', timeout=180000)
    for _ in range(240):
        try:
            if pg.evaluate(a.ready): break
        except Exception:
            pass
        pg.wait_for_timeout(1000)
    pg.wait_for_timeout(int(a.wait * 1000))
    r = pg.evaluate(a.js)
    print(json.dumps(r, ensure_ascii=False)[:20000])
    if a.after:
        pg.evaluate(a.after); pg.wait_for_timeout(2500)
    if a.shot: pg.screenshot(path=a.shot)
    if errs: print('errors:', errs[:5])
    br.close()
