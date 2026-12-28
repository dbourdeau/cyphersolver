"""Render the film: python render.py sheet OUT.jpg t1 t2 ... | python render.py frames [workers] | python render.py cues"""
import asyncio, base64, functools, http.server, io, json, subprocess, sys, threading, time
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; B = HERE / 'build'; FPS = 30
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(http.server.ThreadingHTTPServer): request_queue_size = 256
def serve():
    s = S(('127.0.0.1', 0), functools.partial(H, directory=str(ROOT))); threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_address[1]
ARGS = ['--use-angle=d3d11', '--ignore-gpu-blocklist', '--enable-gpu', '--disable-background-timer-throttling', '--disable-renderer-backgrounding']
async def page(br, port):
    p = await br.new_page(viewport=dict(width=960, height=540)); p.on('console', lambda m: print('  js:', m.text[:400]) if m.type in ('error', 'warning') and 'GPU stall' not in m.text else None); p.on('pageerror', lambda e: print('  ERR', str(e)[:600]))
    await p.goto(f'http://127.0.0.1:{port}/tools/ljs51_film2/film.html', timeout=120000); await p.wait_for_function('window.ready', timeout=300000); return p
async def browser(pw):
    for ch in ('chrome', 'msedge'):
        try: return await pw.chromium.launch(channel=ch, headless=True, args=ARGS)
        except Exception as e: print(ch, str(e)[:80])
async def sheet(out, ts):
    from PIL import Image
    async with async_playwright() as pw:
        br = await browser(pw); p = await page(br, serve()); n = len(ts); c = 3; im = Image.new('RGB', (c * 960, -(-n // c) * 540)); t0 = time.time()
        for i, t in enumerate(ts): im.paste(Image.open(io.BytesIO(base64.b64decode(await p.evaluate(f'grab({t})')))).resize((960, 540)), (i % c * 960, i // c * 540))
        print('s/frame', round((time.time() - t0) / n, 2)); im.save(out, quality=88); await br.close()
async def frames(workers, segs=24):
    """Segments build/seg*.mp4, made by several browsers; a finished segment is kept, so a stopped run can be continued; one older than the scenes, voice or plates is made again."""
    tot = json.load(open(B / 'timing.json', encoding='utf8'))['total']; N = int(tot * FPS); port = serve(); step = -(-N // segs); t0 = time.time(); new = max(p.stat().st_mtime for p in [HERE / 'film.js', HERE / 'engine.js', B / 'timing.json', *(B / 'plate').glob('*/0000.jpg')]); todo = [k for k in range(segs) if not (B / f'seg{k:02d}.mp4').exists() or (B / f'seg{k:02d}.mp4').stat().st_mtime < new]
    async def work(pw, w):
        await asyncio.sleep(w * 8); br = await browser(pw); p = await page(br, port)
        while todo:
            k = todo.pop(0); tmp = B / f'tmp{k:02d}.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', str(FPS), '-i', '-', '-c:v', 'h264_nvenc', '-preset', 'p5', '-rc', 'constqp', '-qp', '12', '-pix_fmt', 'yuv420p', str(tmp)], stdin=subprocess.PIPE)
            for i in range(k * step, min(N, (k + 1) * step)): d = base64.b64decode(await p.evaluate(f'grab({i / FPS + 1e-4})')); await asyncio.to_thread(ff.stdin.write, d)
            ff.stdin.close(); assert await asyncio.to_thread(ff.wait) == 0; tmp.replace(B / f'seg{k:02d}.mp4'); print('segment', k, 'at', round(time.time() - t0), 's', flush=True)
        await br.close()
    async with async_playwright() as pw: await asyncio.gather(*[work(pw, w) for w in range(workers)])
    (B / 'parts.txt').write_text('\n'.join(f"file 'seg{k:02d}.mp4'" for k in range(segs))); print('done', N, 'frames', round(time.time() - t0), 's')
async def cues():
    async with async_playwright() as pw:
        br = await browser(pw); p = await page(br, serve()); json.dump(await p.evaluate('({shots:film.shots,cues:film.cues,marks:film.marks,total:film.total})'), open(B / 'cues.json', 'w')); await br.close()
if __name__ == '__main__':
    m = sys.argv[1]
    asyncio.run(sheet(sys.argv[2], [float(x) for x in sys.argv[3:]]) if m == 'sheet' else frames(int((sys.argv[2:] or [3])[0])) if m == 'frames' else cues())
