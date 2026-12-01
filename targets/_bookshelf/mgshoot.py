"""Straight-on pictures of the Mogiła low case, one per shelf row, with the shelf switched off (nothing carved).

    python -I targets/_bookshelf/mgshoot.py OUTDIR [--port 8981]

Writes OUTDIR/<row>.png and OUTDIR/<row>.json: for each picture, the screen x of every centimetre of shelf (the
'along' coordinate of mogila/scene.js, at the plane of the spines) and the screen y of the board and the top of
the books. mgbounds.py reads book boundaries off these pictures.
"""
import argparse, json, os
from playwright.sync_api import sync_playwright

ROWS = {'upper': {'board': 2.28, 'top': 3.66, 'spines': -14.80}, 'lower': {'board': .895, 'top': 2.10, 'spines': -14.555},
        'third': {'board': -.53, 'top': .62, 'spines': -14.55}}
ap = argparse.ArgumentParser()
ap.add_argument('out'); ap.add_argument('--port', type=int, default=8981)
ap.add_argument('--from_', type=float, default=-1.5); ap.add_argument('--to', type=float, default=4.5)
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
W, H = 2600, 900
with sync_playwright() as p:
    br = p.chromium.launch(channel='msedge', args=['--use-gl=angle', '--use-angle=swiftshader',
                                                     '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = br.new_page(viewport={'width': W, 'height': H})
    pg.route('**/books/index.json', lambda r: r.fulfill(status=200, content_type='application/json', body='[]'))
    pg.goto(f'http://127.0.0.1:{a.port}/ljs51-book/index.html?embed&room=mogila&dbg&quality=high', wait_until='load', timeout=180000)
    for _ in range(300):
        try:
            if pg.evaluate("!!(window.__b && document.getElementById('room-load-status')?.hidden)"): break
        except Exception: pass
        pg.wait_for_timeout(1000)
    pg.wait_for_timeout(25000)          # the sharp scan loads after the first one
    pg.add_style_tag(content='#bar,header,.help,#setting,#labels,nav{display:none!important}')
    for name, r in ROWS.items():
        mid = (r['board'] + r['top']) / 2
        info = pg.evaluate("""([mid, spines, from, to, board, top])=>{
          const T=__b.THREE, A=new T.Vector3(.593,0,.805).normalize(), O=new T.Vector3(-A.z,0,A.x), cam=__b.camera;
          const c=A.clone().multiplyScalar((from+to)/2).addScaledVector(O,spines).setY(mid);
          cam.clearViewOffset(); cam.fov=13; cam.aspect=innerWidth/innerHeight; cam.updateProjectionMatrix();
          cam.position.copy(c.clone().addScaledVector(O,24)); __b.controls.target.copy(c); __b.controls.update();
          cam.updateMatrixWorld(true); __b.markDirty();
          const px=v=>{const p=v.clone().project(cam); return [(p.x+1)/2*innerWidth,(1-p.y)/2*innerHeight];};
          const xs=[]; for(let a=from;a<=to+1e-6;a+=.01) xs.push([+a.toFixed(2), px(A.clone().multiplyScalar(a).addScaledVector(O,spines).setY(mid))[0]]);
          const at=a=>A.clone().multiplyScalar(a).addScaledVector(O,spines);
          return {xs, yBoard:px(at((from+to)/2).setY(board))[1], yTop:px(at((from+to)/2).setY(top))[1]};
        }""", [mid, r['spines'], a.from_, a.to, r['board'], r['top']])
        pg.wait_for_timeout(4000)
        pg.screenshot(path=os.path.join(a.out, f'{name}.png'))
        json.dump(info, open(os.path.join(a.out, f'{name}.json'), 'w'))
        print(name, 'board y', round(info['yBoard']), 'top y', round(info['yTop']), 'x', round(info['xs'][0][1]), round(info['xs'][-1][1]))
    br.close()
