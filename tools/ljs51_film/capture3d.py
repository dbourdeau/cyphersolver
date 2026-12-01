"""Capture cinematic shots of the LJS 51 3D viewer frame by frame (virtual clock), for film.py.

    python tools/ljs51_film/capture3d.py [shot ...]

Each shot loads the live viewer (cyphersolver.com/ljs51-book/), freezes its clock, then for every output frame
advances the clock by 1/30 s, applies that frame's camera input (pointer drags and wheel steps that OrbitControls
reads) and takes a screenshot. Frames go to output/ljs51_film/shot_<name>/NNNN.jpg.
"""
import asyncio
import math
import sys
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'output/ljs51_film'
URL = 'https://cyphersolver.com/ljs51-book/'
FPS = 30

CLOCK = """
(() => {
  let vt = performance.now(); const realNow = performance.now.bind(performance);
  let cbs = []; window.__frozen = false;
  const rRAF = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = cb => { if (!window.__frozen) return rRAF(cb); cbs.push(cb); return cbs.length; };
  performance.now = () => window.__frozen ? vt : realNow();
  window.__freeze = () => { vt = realNow(); window.__frozen = true; };
  window.__step = ms => { vt += ms; const c = cbs; cbs = []; c.forEach(f => { try { f(vt); } catch (e) { console.error(e); } }); };
})();
"""
HIDE = 'body *:not(canvas){visibility:hidden!important} canvas{visibility:visible!important}'


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


# A shot: query, seconds, camera keyframes [(pos, target, fov)] spread evenly over the shot (Catmull-Rom,
# eased), and calls [(t, js)].
M0 = ((2.6, 5.6, 16.5), (0, 4.6, -1.8), 67)
SHOTS = {
    # Damascus, the Zahiriya room (the viewer's default room; wide pose (1.3,2.8,6.9) -> (0,.85,0), fov 63)
    'room_in': ('?open=66', 14.0, [((4.5, 4.2, 10.5), (0, 1.6, 0), 66), ((2.6, 2.6, 5.2), (0, 0.6, 0), 56),
                           ((1.3, 1.5, 2.2), (0.1, 0, 0), 44), ((0.62, 0.95, 0.72), (0.33, 0, 0.06), 36)], []),
    'room_out': ('', 12.0, [((0.2, 1.3, 1.0), (0, 0, 0.05), 40), ((-1.6, 2.0, 3.0), (0, 0.5, 0), 50),
                            ((-2.4, 3.2, 7.5), (0, 1.2, 0), 60), ((1.8, 4.4, 11.5), (0, 1.8, 0), 66)], []),
    'macro63': ('?embed&open=66', 14.0, [((0.78, 0.55, 0.6), (0.44, 0, 0.12), 30), ((0.3, 0.42, 0.62), (0.32, 0, 0.14), 29),
                                         ((0.12, 0.36, 0.42), (0.3, 0, 0.12), 27)], []),
    'trees_close': ('?embed&open=66', 10.0, [((0.62, 0.3, 0.3), (0.52, 0, 0.05), 26), ((0.4, 0.26, 0.34), (0.42, 0, 0.1), 24)], []),
    'open_book': ('?embed&open=0', 13.0, [((1.0, 1.1, 1.3), (0.34, 0, 0.02), 32), ((0.6, 1.9, 1.6), (0.1, 0, 0.05), 32),
                                          ((-0.5, 2.0, 1.7), (0, 0, 0.06), 32)],
                  [(1.0 + 2.2 * i, 'bookViewer.forward()') for i in range(5)]),
    'casebook57': ('?embed&open=60', 12.0, [((0.0, 1.9, 1.5), (0, 0, 0.05), 32), ((0.55, 1.0, 0.85), (0.3, 0, 0.05), 32),
                                            ((0.2, 0.8, 0.75), (0.35, 0, 0.1), 30)], []),
    'turn106': ('?embed&open=106', 12.0, [((0, 2.5, 1.75), (0, 0, 0.06), 32), ((0, 2.4, 1.7), (0, 0, 0.06), 32),
                                          ((0.25, 1.4, 1.1), (0.3, 0, 0.05), 32), ((0.42, 0.9, 0.6), (0.35, 0, 0.05), 30)],
                [(0.8 + 1.8 * i, 'bookViewer.forward()') for i in range(3)]),
}


def catmull(ps, u):
    n = len(ps) - 1
    x = u * n
    i = min(int(x), n - 1)
    f = x - i
    p0, p1, p2, p3 = ps[max(i - 1, 0)], ps[i], ps[i + 1], ps[min(i + 2, n)]
    return tuple(0.5 * ((2 * b) + (-a + c) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (-a + 3 * b - 3 * c + d) * f ** 3)
                 for a, b, c, d in zip(p0, p1, p2, p3))


def pose(keys, u):
    u = ease(u)
    pos = catmull([k[0] for k in keys], u)
    tg = catmull([k[1] for k in keys], u)
    fov = catmull([(k[2],) for k in keys], u)[0]
    return pos, tg, fov


async def shot(browser, name, query, dur, keys, calls):
    d = OUT / f'shot_{name}'
    d.mkdir(parents=True, exist_ok=True)
    for f in d.glob('*.jpg'):
        f.unlink()
    pg = await browser.new_page(viewport={'width': 1920, 'height': 1080})
    await pg.add_init_script(CLOCK)
    await pg.goto(URL + query, wait_until='networkidle', timeout=120000)
    await pg.wait_for_function('window.__b && window.bookViewer', timeout=90000)
    await pg.wait_for_timeout(10000)
    await pg.add_style_tag(content=HIDE)
    await pg.evaluate('window.__freeze()')
    n = int(dur * FPS)
    done = set()
    for i in range(n + 1):
        t = i / FPS
        for k, (tc, js) in enumerate(calls):
            if k not in done and t >= tc:
                done.add(k)
                await pg.evaluate(js)
        pos, tg, fov = pose(keys, i / n)
        await pg.evaluate(f"""(()=>{{const b=__b;b.controls.enableDamping=false;b.camera.position.set({pos[0]},{pos[1]},{pos[2]});
            b.controls.target.set({tg[0]},{tg[1]},{tg[2]});b.camera.fov={fov};b.camera.updateProjectionMatrix();
            b.controls.update();b.markDirty();window.__step({1000 / FPS});}})()""")
        await pg.screenshot(path=str(d / f'{i + 1:04d}.jpg'), quality=92)
        if i % 90 == 0:
            print(name, i, '/', n, flush=True)
    await pg.close()


async def main(names):
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='msedge', headless=False,
                                    args=['--window-size=1920,1080', '--ignore-gpu-blocklist'])
        for nm in names:
            q, dur, keys, calls = SHOTS[nm]
            try:
                await shot(b, nm, q, dur, keys, calls)
            except Exception as e:
                print('FAILED', nm, e, flush=True)
        await b.close()


if __name__ == '__main__':
    asyncio.run(main(sys.argv[1:] or list(SHOTS)))
