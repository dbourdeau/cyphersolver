"""Film the real 3D book in The Library (docs/library, the Sultan Hasan complex, evening) for the shots listed in film.js.

    python plates.py [iwan riffle half back]      needs build/cues.json (python render.py cues)

The viewer runs on a virtual clock, one step per film frame; frames go to build/plate/<shot>/NNNN.jpg. The room is a
place of prayer and burial: no titles or logos are drawn over it in the film, only over shots where the book fills the frame.
"""
import asyncio, json, sys, time
from pathlib import Path
from playwright.async_api import async_playwright
sys.argv, ARGV = [sys.argv[0], 'none'], sys.argv[1:]
HERE = Path(__file__).resolve().parent; B = HERE / 'build'; FPS = 30
from render import browser, serve  # noqa: E402  (render.py runs nothing for the word 'none')
CLOCK = """(() => { let vt = 0, frozen = false, cbs = []; const rn = performance.now.bind(performance), rr = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = cb => { if (!frozen) return rr(cb); cbs.push(cb); return cbs.length; }; performance.now = () => frozen ? vt : rn();
  window.__freeze = () => { vt = rn(); frozen = true; }; window.__step = ms => { vt += ms; const c = cbs; cbs = []; c.forEach(f => { try { f(vt); } catch (e) { console.error(e); } }); }; })()"""
HIDE = 'body *:not(canvas){visibility:hidden!important} canvas{visibility:visible!important}'
# shot: opening at the start (leaves turned; f. N verso is on the right page at N + 3), camera keys (position, target, lens)
CAM = {
    'iwan': (66, [((3.4, 7.2, 23), (0, 4.6, -2), 60), ((2.6, 4.6, 13), (0, 2.4, -1), 54), ((1.2, 2.5, 4.6), (0, .3, 0), 44), ((.35, 1.95, 1.75), (.05, 0, .05), 34), ((.12, 1.75, 1.25), (.05, 0, .05), 33)]),
    'riffle': (66, [((-.35, 1.55, 1.55), (0, 0, .04), 33), ((.35, 1.6, 1.4), (0, 0, .05), 33)]),
    'half': (6, [((0, 1.75, 1.2), (0, 0, .05), 33), ((0, 1.65, 1.1), (0, 0, .05), 33)]),
    'back': (3, [((.2, 1.3, 1.35), (0, 0, .05), 33), ((.7, 1.9, 3.2), (0, .3, 0), 42), ((1.6, 3.4, 9), (0, 1.8, -1), 54), ((2.6, 5.8, 17), (0, 4.2, -2), 62)]),
}
def turns(name, a, b, hf):
    if name == 'riffle': return [.5 + 1.25 * i for i in range(int((b - a - 1.5) / 1.25))]
    if name == 'half': return [hf - a + .2 + i * 2.5 / 45 for i in range(45)]
    return []
def cam(keys, u):
    u = u * u * (3 - 2 * u); n = len(keys) - 1; i = min(int(u * n), n - 1); f = u * n - i; P = [keys[max(i - 1, 0)], keys[i], keys[i + 1], keys[min(i + 2, n)]]; flat = [[*k[0], *k[1], k[2]] for k in P]
    v = [.5 * (2 * q + (r - p) * f + (2 * p - 5 * q + 4 * r - s) * f * f + (3 * q - p - 3 * r + s) * f ** 3) for p, q, r, s in zip(*flat)]; return v[:3], v[3:6], v[6]
async def shot(pw, port, name, sh):
    a, b = sh[:2]; op, keys = CAM[name]; d = B / 'plate' / name; d.mkdir(parents=True, exist_ok=True); br = await browser(pw); p = await br.new_page(viewport=dict(width=1920, height=1080)); t0 = time.time()
    p.on('pageerror', lambda e: print(name, 'ERR', str(e)[:200])); await p.add_init_script(CLOCK); await p.goto(f'http://127.0.0.1:{port}/docs/library/index.html?room=sultanhasan&open={op}&view=table&hour=20', timeout=120000)
    await p.wait_for_function('window.__b && window.bookViewer', timeout=240000); await p.wait_for_timeout(9000); await p.add_style_tag(content=HIDE)
    tt = turns(name, a, b, sh[2] if len(sh) > 2 else 0); n = round((b - a) * FPS) + 1
    for c in range(op, op + len(tt) + 2): await p.evaluate(f'bookViewer.jump({c})'); await p.wait_for_timeout(120)      # let the page pictures load
    await p.evaluate(f'bookViewer.jump({op})'); await p.wait_for_timeout(1200); await p.evaluate('__freeze()'); done = 0
    for i in range(-4, n):
        while done < len(tt) and i / FPS >= tt[done]: await p.evaluate('bookViewer.forward()'); done += 1
        await p.evaluate('([p,t,f])=>{const b=__b;b.controls.enableDamping=false;b.controls.minDistance=0;b.controls.maxDistance=1e4;b.camera.position.set(...p);b.controls.target.set(...t);b.camera.fov=f;b.camera.updateProjectionMatrix();b.controls.update();b.markDirty();b.redraw();__step(1000/30)}', cam(keys, max(0, i) / (n - 1)))
        if i >= 0: await p.screenshot(path=str(d / f'{i:04d}.jpg'), type='jpeg', quality=90)
    await br.close(); print(name, n, 'frames', round(time.time() - t0), 's', flush=True)
async def main():
    S = json.load(open(B / 'cues.json'))['shots']; port = serve()
    async with async_playwright() as pw: await asyncio.gather(*[shot(pw, port, k, S[k]) for k in (ARGV or CAM)])
if __name__ == '__main__': asyncio.run(main())
