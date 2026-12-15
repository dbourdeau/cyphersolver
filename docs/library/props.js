// The things a reader has beside the book on the table (docs/library/), and the light the book is read by.
// Nothing here is a record of the room: they are the ordinary furniture of reading, made of plain shapes and drawn
// textures, kept clear of the book's footprint and of any lettering or sign. Per room:
//  - Damascus (the Ẓāhirīya): an inkwell of glazed earthenware with a reed pen, two loose sheets, a stone weight;
//  - Kraków (Mogiła): the same writing things, and a candle in a brass stick whose flame flickers and lights the page;
//  - Cairo (Sultan Hasan): the inkwell, pen and sheets only.
// Every size is in the book's units (one unit = 18 cm); the table's top is y = 0.
import * as THREE from 'three';

const cm = x => x / 18;
function sheetTexture(seed, rtl) {
  const c = document.createElement('canvas'); c.width = 512; c.height = 720;
  const g = c.getContext('2d');
  const rnd = (() => { let s = seed * 9301 + 49297; return () => (s = (s * 9301 + 49297) % 233280) / 233280; })();
  g.fillStyle = '#e9dcc0'; g.fillRect(0, 0, 512, 720);
  // the paper's own tone, uneven
  for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(${150 + rnd() * 40},${120 + rnd() * 30},${80 + rnd() * 20},${.025 + rnd() * .03})`;
    g.beginPath(); g.arc(rnd() * 512, rnd() * 720, 10 + rnd() * 60, 0, 6.3); g.fill(); }
  // a few lines of notes: strokes that read as handwriting at a distance and as nothing up close
  g.strokeStyle = 'rgba(52,36,24,.78)'; g.lineCap = 'round';
  const lines = 7 + Math.floor(rnd() * 9);
  for (let l = 0; l < lines; l++) {
    const y = 70 + l * 44 + rnd() * 6;
    let x = rtl ? 450 : 60; const end = rtl ? 60 + rnd() * 160 : 450 - rnd() * 160;
    g.lineWidth = 1.6 + rnd() * .8; g.beginPath(); g.moveTo(x, y);
    while (rtl ? x > end : x < end) {
      const step = 4 + rnd() * 9; const nx = x + (rtl ? -step : step);
      g.quadraticCurveTo((x + nx) / 2, y - 6 - rnd() * 12 * (rnd() < .3 ? 1.6 : 1), nx, y + (rnd() - .5) * 3);
      if (rnd() < .12) { x = nx + (rtl ? -10 : 10); g.moveTo(x, y); } else x = nx;
    }
    g.stroke();
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}

export function addProps({ scene, room, bookHalfWidth = .7, bookHalfDepth = .5, finish = null, rtl = true }) {
  const g = new THREE.Group(); g.name = 'Reader’s things'; scene.add(g);
  const reach = Math.min(3.4, bookHalfWidth + .4);   // clear of the open book
  // two loose sheets, one over the other, at the reader's left
  for (const [k, dx, dz, turn] of [[0, -reach - .55, -.15, .16], [1, -reach - .4, .25, -.09]]) {
    const m = new THREE.MeshStandardMaterial({ map: sheetTexture(7 + k * 13, rtl), color: 0xcfc3ab, roughness: .9, side: THREE.DoubleSide });
    finish?.paperFinish(m);
    const sheet = new THREE.Mesh(new THREE.PlaneGeometry(cm(15), cm(21), 8, 8), m);
    // a sheet never lies quite flat: a slight lift at one corner
    const p = sheet.geometry.attributes.position;
    for (let i = 0; i < p.count; i++) { const x = p.getX(i) / cm(7.5), y = p.getY(i) / cm(10.5); p.setZ(i, .012 * Math.max(0, x + y) ** 2 * (k ? .6 : 1)); }
    sheet.geometry.computeVertexNormals();
    sheet.rotation.set(-Math.PI / 2, 0, turn); sheet.position.set(dx, .002 + k * .003, dz);
    sheet.receiveShadow = sheet.castShadow = true; g.add(sheet);
  }
  // the inkwell: a squat glazed pot, its mouth dark with ink, at the reader's right, back
  const glaze = new THREE.MeshPhysicalMaterial({ color: room === 'mogila' ? 0x3a3530 : 0x1f4f5a, roughness: .22, clearcoat: .8, clearcoatRoughness: .2 });
  const profile = [[0, 0], [1.9, 0], [2.4, .5], [2.6, 1.8], [2.3, 3.2], [1.4, 4.1], [1.2, 4.6], [1.5, 4.9], [1.3, 5.1], [.95, 4.9]].map(([r, y]) => new THREE.Vector2(cm(r), cm(y)));
  const pot = new THREE.Mesh(new THREE.LatheGeometry(profile, 40), glaze);
  const ink = new THREE.Mesh(new THREE.CircleGeometry(cm(1.0), 24), new THREE.MeshStandardMaterial({ color: 0x050403, roughness: .05 }));
  ink.rotation.x = -Math.PI / 2; ink.position.y = cm(4.5);
  const well = new THREE.Group(); well.add(pot, ink);
  well.position.set(reach + .5, 0, -.55); pot.castShadow = pot.receiveShadow = true; g.add(well);
  // the reed pen, cut to a nib, lying across in front of the inkwell
  const reed = new THREE.Mesh(new THREE.CylinderGeometry(cm(.45), cm(.5), cm(21), 10, 1), new THREE.MeshStandardMaterial({ color: 0xb08a55, roughness: .55 }));
  const nib = new THREE.Mesh(new THREE.ConeGeometry(cm(.45), cm(2.4), 10), new THREE.MeshStandardMaterial({ color: 0x2c2117, roughness: .6 }));
  nib.position.y = -cm(11.7); nib.rotation.x = Math.PI;
  const pen = new THREE.Group(); pen.add(reed, nib);
  pen.rotation.set(0, .5, Math.PI / 2); pen.position.set(reach + .35, cm(.5), -.12);
  reed.castShadow = nib.castShadow = true; g.add(pen);
  // a smooth stone to hold a sheet down (Damascus); in Kraków a brass weight
  const weight = new THREE.Mesh(new THREE.SphereGeometry(cm(3.2), 28, 14), room === 'mogila'
    ? new THREE.MeshStandardMaterial({ color: 0xa27a3c, metalness: .9, roughness: .35 })
    : new THREE.MeshStandardMaterial({ color: 0x8c8274, roughness: .5 }));
  weight.scale.set(1, .38, .82); weight.position.set(-reach - .45, cm(1.2) + .006, -.05);
  weight.castShadow = weight.receiveShadow = true;
  if (room !== 'sultanhasan') g.add(weight);

  // a candle in Kraków: a brass stick, the wax, a flame that moves, and the light it gives
  let flicker = null;
  if (room === 'mogila') {
    const brass = new THREE.MeshStandardMaterial({ color: 0xb08a48, metalness: .95, roughness: .3 });
    const stick = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [4, 0], [4.2, .5], [1.2, 1.4], [.9, 8], [1.6, 8.6], [1.7, 9.2], [1.2, 9.4]].map(([r, y]) => new THREE.Vector2(cm(r), cm(y))), 32), brass);
    const wax = new THREE.Mesh(new THREE.CylinderGeometry(cm(1.1), cm(1.15), cm(12), 20), new THREE.MeshStandardMaterial({ color: 0xefe3c8, roughness: .6, emissive: 0x3a2a10, emissiveIntensity: .25 }));
    wax.position.y = cm(15.4);
    const flame = new THREE.Mesh(new THREE.SphereGeometry(cm(.55), 14, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(6, 3.6, 1.4) }));
    flame.scale.set(1, 2.4, 1); flame.position.y = cm(22.6);
    const light = new THREE.PointLight(0xffb469, 9, 14, 2); light.position.y = cm(24); light.castShadow = false;
    const candle = new THREE.Group(); candle.add(stick, wax, flame, light);
    candle.position.set(reach + .6, 0, .55); stick.castShadow = wax.castShadow = true; g.add(candle);
    let last = 0;
    flicker = now => {
      if (now - last < 70) return false; last = now;   // about fourteen times a second is enough for a flame
      const t = now / 1000, f = .86 + .1 * Math.sin(t * 11.3) + .06 * Math.sin(t * 23.7 + 1.3) + .04 * Math.sin(t * 5.1);
      light.intensity = 9 * f; flame.scale.set(1, 2.4 * (.92 + .1 * f), 1); flame.position.x = cm(.06) * Math.sin(t * 7.7);
      return true;
    };
  }
  return { group: g, flicker };
}

// the light the book is read by: a soft warm pool from above and in front, without a shadow of its own (the room's
// sun already casts the book's), stronger at night
export function addReadingLight(scene, { strength = 1, color = 0xffe2b8, scale = 1 } = {}) {
  const spot = new THREE.SpotLight(color, 26 * strength * scale * scale, 0, .5, 1, 2);
  spot.position.set(.6 * scale, 5.2 * scale, 2.2 * scale);
  spot.target.position.set(0, 0, 0);
  spot.name = 'Reading light';
  scene.add(spot, spot.target);
  return spot;
}

// ---- surfaces that catch the light ------------------------------------------------------------------------------
// The room's photographed and drawn textures (wood, rug, stone, plaster) were flat colour. A relief is read off each
// texture's own light and dark (the grain, the pile, the joints), turned into a normal map, and the roughness follows
// it a little, so the surfaces change as the light and the eye move. Done once per texture, in a worker-free pass at
// up to 1024 px.
const reliefCache = new Map();
function relief(tex) {
  if (reliefCache.has(tex)) return reliefCache.get(tex);
  const img = tex.image;
  if (!img || !(img.width > 8)) return null;
  const s = Math.min(1, 1024 / Math.max(img.width, img.height));
  const w = Math.max(8, Math.round(img.width * s)), h = Math.max(8, Math.round(img.height * s));
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d', { willReadFrequently: true });
  try { g.drawImage(img, 0, 0, w, h); } catch { return null; }
  let d; try { d = g.getImageData(0, 0, w, h); } catch { return null; }
  const L = new Float32Array(w * h);
  for (let i = 0; i < w * h; i++) L[i] = (.3 * d.data[4 * i] + .59 * d.data[4 * i + 1] + .11 * d.data[4 * i + 2]) / 255;
  const n = g.createImageData(w, h), r = g.createImageData(w, h);
  const at = (x, y) => L[((y + h) % h) * w + ((x + w) % w)];
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const dx = (at(x + 1, y - 1) + 2 * at(x + 1, y) + at(x + 1, y + 1)) - (at(x - 1, y - 1) + 2 * at(x - 1, y) + at(x - 1, y + 1));
    const dy = (at(x - 1, y + 1) + 2 * at(x, y + 1) + at(x + 1, y + 1)) - (at(x - 1, y - 1) + 2 * at(x, y - 1) + at(x + 1, y - 1));
    let nx = -dx * 2.2, ny = dy * 2.2, nz = 1; const l = Math.hypot(nx, ny, nz); nx /= l; ny /= l; nz /= l;
    const i = 4 * (y * w + x);
    n.data[i] = (nx * .5 + .5) * 255; n.data[i + 1] = (ny * .5 + .5) * 255; n.data[i + 2] = (nz * .5 + .5) * 255; n.data[i + 3] = 255;
    const rough = 255 * (.82 + .18 * (1 - at(x, y)));             // the hollows and the darker grain are duller
    r.data[i] = r.data[i + 1] = r.data[i + 2] = rough; r.data[i + 3] = 255;
  }
  const make = data => { const cc = document.createElement('canvas'); cc.width = w; cc.height = h; cc.getContext('2d').putImageData(data, 0, 0);
    const t = new THREE.CanvasTexture(cc);
    t.wrapS = tex.wrapS; t.wrapT = tex.wrapT; t.repeat.copy(tex.repeat); t.offset.copy(tex.offset); t.rotation = tex.rotation; t.center.copy(tex.center);
    t.anisotropy = tex.anisotropy; t.channel = tex.channel; t.flipY = tex.flipY; t.needsUpdate = true; return t; };
  const out = { normal: make(n), rough: make(r) };
  reliefCache.set(tex, out);
  return out;
}
export function addRelief(root, { skip = new Set(), strength = .55 } = {}) {
  const done = new Set();
  const visit = m => {
    if (done.has(m) || !m?.isMeshStandardMaterial || !m.map || m.normalMap || m.transparent || m.userData?.window) return;
    done.add(m);
    const apply = () => { const rel = relief(m.map); if (!rel) return;
      m.normalMap = rel.normal; m.normalScale.set(strength, strength);
      if (!m.roughnessMap) m.roughnessMap = rel.rough;
      m.needsUpdate = true; };
    if (m.map.image?.complete === false) m.map.image.addEventListener('load', apply, { once: true }); else apply();
  };
  root.traverse(o => { if (!o.isMesh || skip.has(o)) return; let p = o; while (p) { if (skip.has(p)) return; p = p.parent; } [].concat(o.material).forEach(visit); });
}
