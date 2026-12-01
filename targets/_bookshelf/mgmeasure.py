"""Measure the scanned books on the Mogiła low case: a depth and colour profile along each shelf row.

    python -I targets/_bookshelf/mgmeasure.py out.json [--port 8981] [--shot front.png]

The shelf is switched off (books/index.json served empty) so nothing is carved. For each row, rays are cast from in
front of the case straight in (along -OUTWARD) at several heights, every 4 mm of shelf; each hit records its depth
(OUTWARD.p) and the colour of the scan texture at the hit. The book boundaries are then read off this profile
(mgbounds.py) and written into mogila/scene.js.
"""
import argparse, json
from playwright.sync_api import sync_playwright

JS = r"""async (rows)=>{
  const T=__b.THREE, scene=__b.scene;
  const ALONG=new T.Vector3(.593,0,.805).normalize(), OUT=new T.Vector3(-ALONG.z,0,ALONG.x);
  const meshes=[]; scene.traverse(o=>{ if(o.isMesh && o.visible) meshes.push(o); });
  // texture sampling: draw each map once into a canvas
  const canv=new Map();
  function sample(mat,uv){
    const map=mat?.map; if(!map||!map.image) return null;
    let c=canv.get(map);
    if(!c){ const im=map.image; const w=im.width,h=im.height; if(!w) return null;
      const cv=new OffscreenCanvas(w,h), g=cv.getContext('2d'); g.drawImage(im,0,0); c={g,w,h,d:g.getImageData(0,0,w,h).data}; canv.set(map,c); }
    let u=uv.x, v=uv.y; if(map.flipY) v=1-v; else v=v;
    u=((u%1)+1)%1; v=((v%1)+1)%1;
    const x=Math.min(c.w-1,Math.floor(u*c.w)), y=Math.min(c.h-1,Math.floor(v*c.h)), i=(y*c.w+x)*4;
    return [c.d[i],c.d[i+1],c.d[i+2]];
  }
  const ray=new T.Raycaster(), out=[];
  for(const row of rows){
    const prof=[];
    for(let a=row.from;a<=row.to;a+=.004){
      const col=[];
      for(const y of row.ys){
        const o=ALONG.clone().multiplyScalar(a).addScaledVector(OUT,row.spines+2).setY(y);
        ray.set(o,OUT.clone().negate()); ray.far=4;
        const h=ray.intersectObjects(meshes,false)[0];
        if(!h){ col.push(null); continue; }
        const rgb=h.uv?sample(Array.isArray(h.object.material)?h.object.material[h.face.materialIndex]:h.object.material,h.uv):null;
        col.push([+(h.point.dot(OUT)).toFixed(4), rgb]);
      }
      prof.push([+a.toFixed(3),col]);
    }
    out.push({row:row.name, prof});
  }
  return out;
}"""

ROWS = [  # heights between the board and the top of the books, measured in mogila/scene.js
    {'name': 'upper', 'from': -2.6, 'to': 5.2, 'spines': -14.80, 'ys': [2.55, 2.8, 3.05, 3.3]},
    {'name': 'lower', 'from': -2.6, 'to': 5.2, 'spines': -14.555, 'ys': [1.15, 1.4, 1.65, 1.9]},
]

ap = argparse.ArgumentParser()
ap.add_argument('out'); ap.add_argument('--port', type=int, default=8981); ap.add_argument('--shot')
ap.add_argument('--hd', action='store_true', help='measure the sharp scan (KTX2 textures cannot be sampled)')
a = ap.parse_args()
with sync_playwright() as p:
    br = p.chromium.launch(channel='msedge', args=['--use-gl=angle', '--use-angle=swiftshader',
                                                     '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = br.new_page(viewport={'width': 1300, 'height': 850})
    pg.route('**/books/index.json', lambda r: r.fulfill(status=200, content_type='application/json', body='[]'))
    q = 'index.html?embed&room=mogila&dbg' + ('' if a.hd else '&quality=low')
    pg.goto(f'http://127.0.0.1:{a.port}/ljs51-book/{q}', wait_until='load', timeout=180000)
    for _ in range(240):
        try:
            if pg.evaluate("!!(window.__b && document.getElementById('room-load-status')?.hidden)"): break
        except Exception: pass
        pg.wait_for_timeout(1000)
    pg.wait_for_timeout(8000)
    res = pg.evaluate(JS, ROWS)
    json.dump(res, open(a.out, 'w'))
    print('rows', [(r['row'], len(r['prof'])) for r in res])
    if a.shot:
        # straight in front of the case, looking at it
        pg.evaluate("""()=>{const T=__b.THREE,A=new T.Vector3(.593,0,.805).normalize(),O=new T.Vector3(-A.z,0,A.x);
          const c=A.clone().multiplyScalar(1.28).addScaledVector(O,-14.7).setY(2.1);
          __b.camera.position.copy(c.clone().addScaledVector(O,7.5)); __b.controls.target.copy(c); __b.camera.fov=50;
          __b.camera.updateProjectionMatrix(); __b.controls.update(); __b.markDirty();}""")
        pg.wait_for_timeout(3000); pg.screenshot(path=a.shot)
    br.close()
