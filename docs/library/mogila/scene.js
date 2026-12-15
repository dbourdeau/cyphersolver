import * as THREE from 'three';
import { GLTFLoader } from '../vendor/loaders/GLTFLoader.js';
import { MeshoptDecoder } from '../vendor/libs/meshopt_decoder.module.js';
import { KTX2Loader } from '../vendor/loaders/KTX2Loader.js';
import { addReadingTable } from '../reading-table.js';

// The codex is 18 cm high (one viewer unit). The OBJ is in metres, with Z up.
// Use the scanned floor beside the furniture to place a 74 cm reading table.
const metresToBookUnits = 1 / .18;
const tableTop = new THREE.Vector3(-1.35, 1.8, -.78);

// hd: after the room has loaded at web resolution, replace the scan with the one carrying the original
// 4096 px photographs (KTX2, GPU-compressed), when the renderer can transcode them.
// Where the site's name board stands (wordmark-sign.js): on the low red-panelled cabinet under the window, its
// back against the wall, in view from the reading table. Measured by casting rays down onto the cabinet top
// (y = 1.36-1.39 over a 10-unit run, 30 Nov 2026); the board is about 65 cm wide.
export const SIGN = { position: new THREE.Vector3(8.427, 1.36, -20.149), outward: new THREE.Vector3(-.7317, 0, .6816), width: 3.8, lean: .1 };

export async function furnishMogila(scene, anisotropy, { renderer = null, hd = false, onSharper = null } = {}) {
  // Photo-scanned furniture from Poly Haven (CC0): a carved Gothic table raised to desk height, the book's
  // contact plane (y = 0) on its top, and two carved chairs. If it cannot load, a plain modelled table stands in.
  const FLOOR = -4.12;
  const furnish = async () => {
    const gl = new GLTFLoader();
    const [table, chair] = await Promise.all(['gothic_coffee_table/gothic_coffee_table_2k.gltf', 'WoodenChair_01/WoodenChair_01_2k.gltf']
      .map(f => gl.loadAsync(new URL(`./furniture/${f}`, import.meta.url).href).then(g => g.scene)));
    const prepare = (obj, scale) => {
      obj.scale.setScalar(scale);
      obj.traverse(o => {
        if (!o.isMesh) return;
        o.castShadow = o.receiveShadow = true;
        for (const map of ['map', 'normalMap', 'roughnessMap', 'aoMap']) if (o.material[map]) o.material[map].anisotropy = anisotropy;
      });
      return obj;
    };
    const tableHeight = new THREE.Box3().setFromObject(table).max.y;
    prepare(table, -FLOOR / tableHeight);                 // its top at the book's contact plane
    table.position.y = FLOOR;
    scene.add(table);
    const chairScale = metresToBookUnits;                  // Poly Haven models are in metres
    for (const [x, z, turn] of [[0, -6.4, 0], [-6.6, -.6, Math.PI / 2]]) {   // behind the table and to its left, clear of the shelf
      const c = prepare(chair.clone(), chairScale);
      c.position.set(x, FLOOR, z); c.rotation.y = turn;
      scene.add(c);
    }
  };
  await furnish().catch(error => {
    console.warn('The furniture could not load; using a plain table.', error);
    const wood = new THREE.MeshStandardMaterial({ color: 0x5a3d26, roughness: .84 });
    addReadingTable(scene, wood, { width: 8.6, depth: 4.6, floor: FLOOR, thickness: .24, leg: .27 });
  });

  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
  // Photogrammetry textures already contain the room's illumination.
  const place = scan => {
    scan.name = 'Mogila Abbey library scan';
    scan.getObjectByName('Cone')?.removeFromParent();
    scan.getObjectByName('skan_meble')?.removeFromParent();
    // The source also holds the scanned furniture (untextured 'stolik') and a lamp cone ('Material.004'); the
    // reading table replaces them. In the full-resolution build they are primitives of the merged mesh.
    const drop = [];
    scan.traverse(o => { if (o.isMesh && ['stolik', 'Material.004'].includes(o.material?.name)) drop.push(o); });
    for (const o of drop) o.removeFromParent();
    scan.scale.setScalar(metresToBookUnits);
    scan.rotation.x = -Math.PI / 2;
    scan.position.copy(tableTop).multiplyScalar(-metresToBookUnits).applyEuler(scan.rotation);
    const materials = new Map();
    const bakedMaterial = material => {
      if (!materials.has(material)) {
        if (material.map) material.map.anisotropy = anisotropy;
        const baked = new THREE.MeshBasicMaterial({
          map: material.map, color: material.color, side: THREE.DoubleSide, toneMapped: false,
        });
        // alpha .5 marks the scan for atmosphere.js, which then leaves its photographed light untouched by tone mapping
        baked.onBeforeCompile = shader => { shader.fragmentShader = shader.fragmentShader.replace('#include <dithering_fragment>', '#include <dithering_fragment>\n  gl_FragColor.a = .5;'); };
        baked.customProgramCacheKey = () => 'baked-scan';
        materials.set(material, baked);
      }
      return materials.get(material);
    };
    scan.traverse(object => {
      if (object.isMesh) object.material = Array.isArray(object.material)
        ? object.material.map(bakedMaterial) : bakedMaterial(object.material);
    });
    return scan;
  };
  const { scene: scan } = await loader.loadAsync(new URL('./library.glb', import.meta.url).href);
  scene.add(place(scan));
  shelfRoom.scene = scene; shelfRoom.scans.add(scan); carve(scan);
  if (hd && renderer) {
    const ktx2 = new KTX2Loader().setTranscoderPath(new URL('../vendor/libs/basis/', import.meta.url).href).detectSupport(renderer);
    new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).setKTX2Loader(ktx2)
      .loadAsync(new URL('./library-hd.glb', import.meta.url).href).then(({ scene: sharp }) => {
        scene.add(place(sharp));
        shelfRoom.scans.add(sharp); carve(sharp);
        scan.removeFromParent(); shelfRoom.scans.delete(scan);
        scan.traverse(o => { if (o.isMesh) { o.geometry.dispose(); [].concat(o.material).forEach(m => { m.map?.dispose(); m.dispose(); }); } });
        ktx2.dispose();
        onSharper?.();
      }).catch(error => console.warn('The sharper scan could not load; keeping the web-resolution one.', error));
  }
}

// ---- the reading room's books on a scanned shelf -------------------------------------------------------
// The low case to the right of the table, measured by casting rays at the scan: its front runs along ALONG,
// faces OUTWARD towards the table, and the spines of its books stand at OUTWARD·p = -14.76. The two upper
// boards are at y = 2.28 and 0.89 (the case top at 3.7). The lent books stand on those boards just in front
// of the scanned spines: books that are read or explained on the upper shelf, unsolved ones below.
const ALONG = new THREE.Vector3(.593, 0, .805).normalize();
const OUTWARD = new THREE.Vector3(-ALONG.z, 0, ALONG.x);
const SPINES = -14.70, MIDDLE = 1.28;   // the lower shelf's scanned spines stand further forward
// Measured on the scan (raycasts down pixel columns): the upper shelf's books stand under the case
// top's lip at 3.70, the board's top under them at y = 2.2-2.3 (its rounded front reads 2.13-2.16), spines at
// OUTWARD·p = -14.80; the lower shelf's board top is at 0.89 (its lip runs
// down to 0.64, behind the spines) and the books there reach 2.09, spines bulging to -14.56.
// The three rows of the low case used for lent books, top down. The third (measured 30 Nov 2026 by horizontal rays:
// its books stand from y = -0.63 to 0.62, spines at -14.51 to -14.59) is filled after the other two.
const ROWS = [{ name: 'upper', board: 2.28, room: 1.30, spines: -14.80, ceiling: 3.66, front: { y: 2.20, depth: -14.77 } },
  { name: 'lower', board: .895, room: 1.16, spines: -14.555, ceiling: 2.10, full: true, front: { y: .765, depth: -14.62 } },   // books there reach the board above
  { name: 'third', board: -.63, room: 1.2, spines: -14.51, ceiling: .62, full: true, front: { y: -.765, depth: -14.60 } }];
// front: the middle of each board's front edge, where the abbey's paper number labels are stuck (horizontal rays,
// 30 Nov 2026): our slips go there too.
const hash = s => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return (h >>> 0) / 4294967296; };

// ---- the scanned books, one by one -------------------------------------------------------------------
// Where each scanned book starts and ends along its row, read off straight-on pictures of the sharp scan
// (targets/_bookshelf/mgshoot.py + mgbounds.py, 30 Nov 2026): the dark gaps between spines. The first and last
// values of each row are the inner faces of the case's side posts.
const BOUNDS = {
  upper: [-1.265, -1.137, -0.991, -0.809, -0.627, -0.445, -0.274, -0.08, 0.157, 0.352, 0.528, 0.68, 0.886, 1.117,
    1.366, 1.67, 1.883, 2.168, 2.448, 2.697, 2.971, 3.195, 3.335, 3.469, 3.615, 3.73, 3.839, 3.943, 4.107],
  lower: [-1.259, -1.143, -0.931, -0.663, -0.499, -0.293, -0.086, 0.084, 0.181, 0.431, 0.607, 0.856, 1.05, 1.421,
    1.646, 1.767, 1.992, 2.181, 2.393, 2.569, 2.794, 2.971, 3.171, 3.396, 3.657, 3.791, 3.87],
  third: [-1.168, -0.918, -0.578, -0.347, -0.122, 0.133, 0.364, 0.631, 0.88, 1.123, 1.391, 1.634, 1.859, 2.071, 2.266,
    2.484, 2.703, 2.928, 3.165, 3.42, 3.669, 3.815, 4.07],
};

// ---- carving the scanned books out where the lent ones stand ------------------------------------------
// The scan is one surface: its books are part of the room mesh. A row of lent books takes the place of a run of
// whole scanned books, from one gap between spines to another, so no scanned book is ever cut in half or left
// standing inside a lent one. The run is emptied from the board to the board above and back past the depth
// of the books. The place of the book out on the table stays empty, as on a real shelf.
const shelfRoom = { scene: null, scans: new Set(), regions: [] };
const inside = (p, r) => {
  const a = p.x * ALONG.x + p.z * ALONG.z, d = p.x * OUTWARD.x + p.z * OUTWARD.z;
  return a > r.along[0] && a < r.along[1] && p.y > r.y[0] && p.y < r.y[1] && d > r.depth[0] && d < r.depth[1];
};
function carve(scan) {
  if (!shelfRoom.regions.length || scan.userData.carved) return;
  scan.userData.carved = true;
  scan.updateMatrixWorld(true);
  const c = new THREE.Vector3();
  scan.traverse(o => {
    if (!o.isMesh || !o.geometry.index) return;
    const pos = o.geometry.attributes.position, idx = o.geometry.index.array, keep = [];
    const world = new THREE.Vector3();
    for (let t = 0; t < idx.length; t += 3) {
      c.set(0, 0, 0);
      let any = false;
      for (let k = 0; k < 3; k++) {
        world.fromBufferAttribute(pos, idx[t + k]).applyMatrix4(o.matrixWorld);
        c.add(world);
        if (!any && shelfRoom.regions.some(r => inside(world, r.core))) any = true;   // a corner well inside the run
      }
      c.multiplyScalar(1 / 3);
      if (!any && !shelfRoom.regions.some(r => inside(c, r))) keep.push(idx[t], idx[t + 1], idx[t + 2]);
    }
    if (keep.length !== idx.length) o.geometry.setIndex(keep);
  });
}
// The run of whole scanned books a row of lent books replaces: from bound i to bound j, at least as wide as
// the books need and as little wider as possible, near the middle of the case. The books are then widened a
// little to fill it exactly, so they stand shoulder to shoulder like the books around them.
function chooseRun(bounds, need, middle) {
  let best = null;
  for (let i = 0; i < bounds.length; i++) for (let j = i + 1; j < bounds.length; j++) {
    const width = bounds[j] - bounds[i];
    if (width < need) continue;
    if (width > need * 1.35) break;
    const score = (width - need) * 3 + Math.abs((bounds[i] + bounds[j]) / 2 - middle);
    if (!best || score < best.score) best = { from: bounds[i], to: bounds[j], score };
  }
  return best;
}
// A paper slip on the board's front edge, like the abbey's own number labels: what the lent books in the row are.
function slipText(es) {
  const years = es.flatMap(e => (String(e.date).match(/\b(1[0-9]{3})\b/g) || []).map(Number));
  const open = es.filter(e => e.kind === 'unsolved').length, done = es.length - open;
  const what = !open ? 'Deciphered' : !done ? 'Not yet deciphered' : 'Deciphered · not yet deciphered';
  return [what, years.length ? `${Math.min(...years)}–${Math.max(...years)}` : ''];
}
function slip([line1, line2]) {
  const c = document.createElement('canvas'); c.width = 512; c.height = 72;
  const g = c.getContext('2d');
  g.fillStyle = '#efe6d2'; g.fillRect(0, 0, 512, 72);
  g.strokeStyle = 'rgba(60,40,20,.35)'; g.lineWidth = 2; g.strokeRect(4, 4, 504, 64);
  g.fillStyle = '#1c140c'; g.textAlign = 'center';
  g.font = 'italic 700 31px "Palatino Linotype", Palatino, Georgia, serif'; g.fillText(line1, 256, 32);
  g.font = '600 27px "Palatino Linotype", Palatino, Georgia, serif'; g.fillText(line2, 256, 62);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  // unlit and a little warm, like the scan's own sun-faded labels
  return new THREE.Mesh(new THREE.PlaneGeometry(.72, .1), new THREE.MeshBasicMaterial({ map: t, color: 0xe8dcc4, toneMapped: false }));
}
// The scan has nothing behind its books: where a run is emptied, a dark back and the underside of the board
// above are put in, so a gap on the shelf (the book out on the table) reads as a shadowed empty place.
function liner(r) {
  const g = new THREE.Group(), w = r.along[1] - r.along[0], h = r.y[1] - r.y[0];
  const mid = (r.along[0] + r.along[1]) / 2, turn = Math.atan2(ALONG.x, ALONG.z) - Math.PI / 2;
  const back = new THREE.Mesh(new THREE.PlaneGeometry(w, h + .03), new THREE.MeshBasicMaterial({ color: 0x24170e, toneMapped: false }));
  back.position.copy(ALONG.clone().multiplyScalar(mid).addScaledVector(OUTWARD, r.depth[0] + .38)).setY((r.y[0] + r.y[1]) / 2);
  back.rotation.y = turn;
  const top = new THREE.Mesh(new THREE.PlaneGeometry(w + .1, .8), new THREE.MeshBasicMaterial({ color: 0x5a3c24, toneMapped: false }));
  top.position.copy(ALONG.clone().multiplyScalar(mid).addScaledVector(OUTWARD, r.depth[0] + .78)).setY(r.y[1] + .012);
  top.rotation.set(Math.PI / 2, turn, 0, 'YXZ');            // facing down, its width along the case
  g.add(back, top);
  if (r.slip) {
    const m = slip(r.slip.text);
    m.position.copy(ALONG.clone().multiplyScalar(r.slip.along).addScaledVector(OUTWARD, r.slip.depth)).setY(r.slip.y);
    m.rotation.y = turn;
    g.add(m);
  }
  return g;
}
export function mogilaShelfLayout(entries, current = null) {   // entries: the shelf in order
  const turn = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(ALONG, new THREE.Vector3(0, 1, 0), OUTWARD));
  const slots = [], regions = [];
  // The books in shelf order (finished targets first, then the open catalogue items) fill the rows top down,
  // as many to a row as fit between its posts; any left over are reached from the Read list, not the shelf.
  const GAP = .004, width = e => Math.min(.5, Math.max(.22, .18 + .0035 * (e.leaves || 40)));
  // New acquisitions: the three most recently written-up books lie in a small stack on the red cabinet, left of
  // the name board (SIGN), instead of on the shelf.
  let cabinet = null;
  const fresh = entries.filter(e => e.added && e.id !== current && e.kind !== 'unsolved')
    .sort((a, b) => b.added.localeCompare(a.added)).slice(0, 3);
  {
    const OUTC = SIGN.outward.clone().normalize(), ALC = new THREE.Vector3(OUTC.z, 0, -OUTC.x);
    const basis = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(ALC, new THREE.Vector3(0, 1, 0), OUTC));
    const foot = SIGN.position.clone().addScaledVector(ALC, -2.8).addScaledVector(OUTC, .9);   // left of the board, nearer the edge
    cabinet = { centre: foot.clone().setY(1.6), along: ALC, outward: OUTC, stand: foot.clone().addScaledVector(OUTC, 6).setY(3.2) };
    let y = 1.45;                                              // above the highest slat under the stack (1.444, measured)
    fresh.forEach((e, k) => {
      const h = .07 + .002 * Math.min(20, e.leaves || 5), w = .9 - .05 * k, d = 1.22 - .06 * k;
      const turn = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), (hash(e.id + 'stack') - .5) * .3);
      const p = foot.clone().addScaledVector(ALC, (hash(e.id) - .5) * .12).setY(y + h / 2);
      slots.push({ id: e.id, w, h, d, upright: false, spineSide: 1, bay: 1,
        matrix: new THREE.Matrix4().compose(p, turn.multiply(basis.clone()), new THREE.Vector3(1, 1, 1)) });
      y += h + .002;
    });
  }
  entries = entries.filter(e => !fresh.includes(e));
  let next = 0;
  for (const row of ROWS) {
    const bounds = BOUNDS[row.name], inner = bounds.at(-1) - bounds[0];
    let take = 0, sum = 0;
    while (next + take < entries.length && sum + width(entries[next + take]) + GAP <= inner - .01) sum += width(entries[next + take++]) + GAP;
    const books = entries.slice(next, next + take)
      .map(e => ({ id: e.id, w: width(e),
        h: (row.ceiling - row.board) * (row.full ? .985 + .012 * hash(e.id) : .94 + .04 * hash(e.id)), d: .62 }));   // as tall as the row allows, like their neighbours
    next += take;
    if (!books.length) continue;
    const need = books.reduce((a, b) => a + b.w + GAP, 0);
    const run = chooseRun(bounds, need, MIDDLE);
    if (!run) continue;
    const scale = (run.to - run.from - .008) / need;      // 4 mm clear of the scanned neighbour at each end
    let s = run.from + .004;
    for (const b of books) {
      const w = b.w * scale, gap = GAP * scale;
      const p = ALONG.clone().multiplyScalar(s + w / 2).addScaledVector(OUTWARD, row.spines - .01 - b.d / 2).setY(row.board + b.h / 2 + .006);
      // narrow dark gaps between volumes, and the slight settle of books that have stood for a long time
      const lean = new THREE.Quaternion().setFromAxisAngle(OUTWARD, (hash(b.id + 'lean') - .5) * .012);
      slots.push({ ...b, w: w - gap, upright: true, spineSide: 1,
        matrix: new THREE.Matrix4().compose(p, lean.multiply(turn.clone()), new THREE.Vector3(1, 1, 1)) });
      s += w + gap;
    }
    const depth = [row.spines - 1.05, row.spines + .25], y = [row.board + .02, row.ceiling - .01];
    const here = entries.filter(e => books.some(b => b.id === e.id));
    regions.push({ along: [run.from + .002, run.to - .002], y, depth,
      core: { along: [run.from + .03, run.to - .03], y, depth },
      slip: { text: slipText(here), along: run.from + .55, y: row.front.y, depth: row.front.depth + .006 } });
  }
  const centre = ALONG.clone().multiplyScalar(MIDDLE).addScaledVector(OUTWARD, SPINES).setY(1.9);
  // carve each row's run out of the scan, once
  if (!shelfRoom.regions.length) {
    shelfRoom.regions = regions;
    for (const scan of shelfRoom.scans) carve(scan);
    if (shelfRoom.scene) for (const r of regions) shelfRoom.scene.add(liner(r));
  }
  return { slots, cabinet, along: ALONG.clone(), outward: OUTWARD.clone(), centre, stand: centre.clone().addScaledVector(OUTWARD, 8).setY(2.6) };
}
