"""Screenshots of reading-room pages on a phone (iPhone-sized viewport, touch, mobile user agent).

    python -I targets/_bookshelf/mobileshot.py OUTDIR [--port 8981] [--pages "index.html?x" ...] [--land]
"""
import argparse, os
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument('out'); ap.add_argument('--port', type=int, default=8981)
ap.add_argument('--pages', nargs='*', default=['index.html', 'index.html?view=book', 'rooms.html?room=mogila',
                                                 'index.html?embed&room=mogila', 'index.html?book=segur&view=book'])
ap.add_argument('--land', action='store_true', help='landscape')
ap.add_argument('--wait', type=float, default=14)
ap.add_argument('--js', default=None, help='JS to run before the shot')
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
w, h = (812, 375) if a.land else (390, 844)
with sync_playwright() as p:
    br = p.chromium.launch(channel='msedge', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True,
                         user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
    for i, q in enumerate(a.pages):
        pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.goto(f'http://127.0.0.1:{a.port}/ljs51-book/{q}', wait_until='load', timeout=180000)
        pg.wait_for_timeout(int(a.wait * 1000))
        if a.js: pg.evaluate(a.js); pg.wait_for_timeout(2500)
        sw = pg.evaluate('[document.documentElement.scrollWidth, innerWidth]')
        name = os.path.join(a.out, f'm{i}{"_land" if a.land else ""}.png')
        pg.screenshot(path=name)
        print(name, q, 'scrollWidth/innerWidth', sw, 'errors', errs[:2])
        pg.close()
    br.close()
