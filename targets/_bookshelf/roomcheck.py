"""Check the reading-room shelves in a headless browser: no lent book may stand inside another object.

    python -I targets/_bookshelf/roomcheck.py [--port 8981] [--rooms damascus,mogila,sultanhasan] [--shots DIR]

Serve docs/ first (python -m http.server 8981 --bind 127.0.0.1 --directory docs). For each room the viewer is loaded,
the shelf is waited for, and every lent book's box is tested against
  - every instanced volume, board and rail of the modelled rooms (separating-axis test on oriented boxes), and
  - every triangle of the photogrammetry scan and the other meshes (a triangle with its centroid inside the box).
Touching is allowed (a 1 cm tolerance in book units of 18 cm, i.e. about 2 mm). Exit status 1 on any overlap.
--shots writes a picture of each room's shelf view.
"""
import argparse, json, os, sys
from playwright.sync_api import sync_playwright

MEASURE = r"""(eps)=>{
  const T=__b.THREE, lent=[...__shelf.books.filter(b=>b.visible), ...(__shelf.cards||[])], mine=new Set([...__shelf.books, ...(__shelf.cards||[])]);
  const table=window.__tableBook||null;
  const m4=new T.Matrix4(), v=new T.Vector3(), c=new T.Vector3();
  function obb(matrix, box){
    const centre=box.getCenter(new T.Vector3()).applyMatrix4(matrix), size=box.getSize(new T.Vector3()).multiplyScalar(.5);
    const e=matrix.elements, ax=[0,1,2].map(i=>new T.Vector3(e[i*4],e[i*4+1],e[i*4+2]));
    const half=ax.map((a,i)=>{const l=a.length(); a.divideScalar(l||1); return size.getComponent(i)*l;});
    return {c:centre, ax, half, r:Math.hypot(...half)};
  }
  function overlap(A,B){
    const d=B.c.clone().sub(A.c); if(d.length()>A.r+B.r) return false;
    const axes=[...A.ax,...B.ax];
    for(const a of A.ax)for(const b of B.ax){const x=a.clone().cross(b); if(x.lengthSq()>1e-8)axes.push(x.normalize());}
    let least=Infinity;
    for(const L of axes){
      const ra=A.ax.reduce((s,a,i)=>s+A.half[i]*Math.abs(a.dot(L)),0), rb=B.ax.reduce((s,a,i)=>s+B.half[i]*Math.abs(a.dot(L)),0);
      const pen=ra+rb-Math.abs(d.dot(L)); if(pen<eps) return false; least=Math.min(least,pen);
    }
    return least;
  }
  function insideOBB(A,p,shrink){
    const d=p.clone().sub(A.c);
    return A.ax.every((a,i)=>Math.abs(d.dot(a))<A.half[i]-shrink);
  }
  const boxes=lent.map(b=>{b.updateMatrixWorld(true); b.geometry.computeBoundingBox();
    return {id:b.userData.entry?.id||b.name, o:obb(b.matrixWorld,b.geometry.boundingBox), hits:[]};});
  const skip=o=>{for(let p=o;p;p=p.parent){ if(mine.has(p)||p===table) return true; } return false;};
  __b.scene.updateMatrixWorld(true);
  __b.scene.traverse(o=>{
    if(!o.isMesh||!o.visible||skip(o)) return;
    const mats=Array.isArray(o.material)?o.material:[o.material];
    if(mats.every(m=>m.transparent&&m.opacity<.6)) return;          // glass
    const g=o.geometry; if(!g.boundingBox) g.computeBoundingBox();
    if(o.isInstancedMesh){
      for(let i=0;i<o.count;i++){
        o.getMatrixAt(i,m4); if(Math.abs(m4.determinant())<1e-12) continue;   // hidden instance
        m4.premultiply(o.matrixWorld);
        const B=obb(m4,g.boundingBox);
        for(const bx of boxes){const pen=overlap(bx.o,B); if(pen) bx.hits.push({what:(o.name||o.material.name||o.uuid.slice(0,6))+'#'+i, pen:+pen.toFixed(3), mat:o.material.color?.getHexString(), mt:o.material.type+(o.material.transparent?'/T'+o.material.opacity:'')+(o.material.transmission?'/tx':''), mn:o.material.name, half:B.half.map(x=>+x.toFixed(3)), dy:+(B.c.y-bx.o.c.y).toFixed(3)});}
      }
      return;
    }
    const pos=g.attributes.position; if(!pos) return;
    const world=o.matrixWorld, idx=g.index?g.index.array:null, n=idx?idx.length:pos.count;
    // quick reject: the mesh's world box against the books
    const wb=g.boundingBox.clone().applyMatrix4(world);
    const near=boxes.filter(bx=>wb.distanceToPoint(bx.o.c)<bx.o.r); if(!near.length) return;
    const a=new T.Vector3(), b2=new T.Vector3(), c2=new T.Vector3();
    const counts=new Map();
    for(let t=0;t<n;t+=3){
      const i0=idx?idx[t]:t, i1=idx?idx[t+1]:t+1, i2=idx?idx[t+2]:t+2;
      a.fromBufferAttribute(pos,i0).applyMatrix4(world); b2.fromBufferAttribute(pos,i1).applyMatrix4(world); c2.fromBufferAttribute(pos,i2).applyMatrix4(world);
      c.copy(a).add(b2).add(c2).multiplyScalar(1/3);
      for(const bx of near) if(c.distanceTo(bx.o.c)<bx.o.r && insideOBB(bx.o,c,eps)) counts.set(bx,(counts.get(bx)||0)+1);
    }
    for(const [bx,k] of counts) bx.hits.push({what:(o.name||o.parent?.name||'mesh')+' triangles', n:k});
  });
  return boxes.map(b=>({id:b.id, half:b.o.half.map(x=>+x.toFixed(3)), hits:b.hits.slice(0,8), total:b.hits.length}));
}"""

ROOMS = {'damascus': 'index.html?view=shelf&dbg', 'mogila': 'index.html?embed&room=mogila&view=shelf&dbg',
         'sultanhasan': 'index.html?embed&room=sultanhasan&view=shelf&dbg'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', type=int, default=8981)
    ap.add_argument('--rooms', default='damascus,mogila,sultanhasan')
    ap.add_argument('--shots', default=None)
    ap.add_argument('--eps', type=float, default=.01)
    ap.add_argument('--width', type=int, default=400)
    a = ap.parse_args()
    bad = 0
    with sync_playwright() as p:
        br = p.chromium.launch(channel='msedge', args=['--use-gl=angle', '--use-angle=swiftshader',
                                                         '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for room in a.rooms.split(','):
            pg = br.new_page(viewport={'width': 1300, 'height': 850})
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            pg.goto(f'http://127.0.0.1:{a.port}/library/{ROOMS[room]}', wait_until='load', timeout=180000)
            ok = False
            for _ in range(240):
                try:
                    if pg.evaluate("!!(window.__shelf && window.__shelf.books && window.__shelf.books.length)"):
                        ok = True; break
                except Exception:
                    pass
                pg.wait_for_timeout(1000)
            if not ok:
                print(f'{room}: no shelf appeared', errs[:3]); bad += 1; pg.close(); continue
            pg.wait_for_timeout(6000)          # textures, the sharp scan and its carving
            res = pg.evaluate(MEASURE, a.eps)
            n = sum(1 for r in res if r['total'])
            print(f'{room}: {len(res)} lent books and cards, {n} overlapping')
            for r in res:
                if r['total']:
                    print('  ', r['id'], r['half'], r['total'], json.dumps(r['hits'])[:a.width])
            bad += n
            if a.shots:
                os.makedirs(a.shots, exist_ok=True)
                pg.screenshot(path=os.path.join(a.shots, f'{room}.png'))
            if errs: print('  page errors:', errs[:3])
            pg.close()
        br.close()
    print('result:', 'clean' if not bad else f'{bad} overlapping')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
