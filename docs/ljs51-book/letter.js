// A letter laid on the table as a letter, not as a bound book. Most of the reading room's documents are dispatches:
// a sheet written on the inside, folded into a packet, sealed with wax and docketed on the outside. Here the first
// sheet arrives folded, docket side up; opened, it turns over (the broken seal on its flap), its side flaps open,
// then its upper and lower thirds, and it lies flat on the table with the first page up. Further sheets lie beneath
// it and turn over to the left like loose leaves.
//
// The folding is a common pattern (thirds, then the sides), not a record of how each letter was folded. The docket
// written on the packet is the route the target's profile records (sender → recipient), in a modern hand, as an
// archivist's note: no address is invented. The pages are the book's own pages (figures from the write-up, or the
// made book's photographs), in the same order.
//
// Sheet coordinates: x from 0 (left edge) to W, z from -H/2 (head) to H/2 (foot), y up; the open sheets lie with
// their left edge on x = 0, the unturned pile to the right, turned sheets to the left (as an open book).
const EPS = .0017;                   // paper thickness, in leaf heights
const A = .2, B = .8;                // the side folds, as fractions of the width
const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const clamp01 = x => Math.max(0, Math.min(1, x));
const phase = (u, a, b) => ease(clamp01((u - a) / (b - a)));
const SERIF = '"Palatino Linotype", Palatino, "Book Antiqua", Georgia, serif';

function paperCanvas(w, h, seed = 7) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d');
  g.fillStyle = '#e9dcbf'; g.fillRect(0, 0, w, h);
  let s = seed;
  const r = () => ((s = Math.imul(s ^ (s >>> 15), 2246822507) ^ Math.imul(s ^ (s >>> 13), 3266489909)) >>> 0) / 4294967296;
  for (let i = 0; i < 2200; i++) {
    g.fillStyle = `rgba(${110 + r() * 60 | 0},${85 + r() * 40 | 0},${50 + r() * 30 | 0},${.02 + r() * .05})`;
    g.fillRect(r() * w, r() * h, 1 + r() * 3, 1 + r() * 2);
  }
  // chain and laid lines of hand-made paper, faint
  g.strokeStyle = 'rgba(120,95,60,.05)'; g.lineWidth = 1;
  for (let x = 0; x < w; x += w / 9) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
  const v = g.createRadialGradient(w / 2, h / 2, Math.min(w, h) * .3, w / 2, h / 2, Math.max(w, h) * .8);
  v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(110,80,40,.25)');
  g.fillStyle = v; g.fillRect(0, 0, w, h);
  return [c, g];
}

// The outside of the first sheet: plain paper, soiled where the packet was handled, the docket on the panel that is
// outermost when folded. The canvas is drawn as the outside is seen (the back's u runs the other way).
function outsideCanvas(W, docket, date) {
  const PX = 1200, w = PX, h = Math.round(PX / W);
  const [c, g] = paperCanvas(w, h, 31);
  // the packet's outer panel: x from A to B of the width, the middle third of the height (mirrored: 1-B..1-A)
  const x0 = (1 - B) * w, x1 = (1 - A) * w, y0 = h / 3, y1 = 2 * h / 3;
  const grime = g.createRadialGradient((x0 + x1) / 2, (y0 + y1) / 2, 10, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) * .7);
  grime.addColorStop(0, 'rgba(90,65,35,0)'); grime.addColorStop(1, 'rgba(90,65,35,.16)');
  g.fillStyle = grime; g.fillRect(x0, y0, x1 - x0, y1 - y0);
  // the fold lines, a little darker where the paper was creased and rubbed
  g.strokeStyle = 'rgba(80,60,35,.22)'; g.lineWidth = 2;
  for (const x of [x0, x1]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
  for (const y of [y0, y1]) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  // the docket, in a light pencil hand, centred on the outer panel
  g.save(); g.translate((x0 + x1) / 2, (y0 + y1) / 2);
  g.fillStyle = 'rgba(52,44,38,.82)'; g.textAlign = 'center';
  const maxw = (x1 - x0) * .86;
  let size = 46; g.font = `italic ${size}px ${SERIF}`;
  const words = String(docket || '').split(/\s+/), lines = []; let cur = '';
  for (const wd of words) { const t = cur ? cur + ' ' + wd : wd; if (g.measureText(t).width <= maxw || !cur) cur = t; else { lines.push(cur); cur = wd; } }
  if (cur) lines.push(cur);
  while (lines.length > 3 && size > 26) { size -= 4; g.font = `italic ${size}px ${SERIF}`; }
  const shown = lines.slice(0, 4);
  const lh = size * 1.25, top = -((shown.length + (date ? 1 : 0)) * lh) / 2 + size * .8;
  shown.forEach((l, i) => g.fillText(l, 0, top + i * lh, maxw));
  if (date) { g.font = `${Math.round(size * .78)}px ${SERIF}`; g.fillText(date, 0, top + shown.length * lh + 6, maxw); }
  g.restore();
  return c;
}

export function makeLetter({ THREE, W, H = 1, pages, docket, date, load, anisotropy = 8 }) {
  const group = new THREE.Group(); group.name = 'letter';
  const sheetsN = 1 + Math.ceil(Math.max(0, pages.length - 1) / 2);
  const pageMat = page => {
    const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .9 });
    m.userData.page = page;
    if (page) load(page, m); else m.map = blankTexture;
    return m;
  };
  const blankTexture = new THREE.CanvasTexture(paperCanvas(256, Math.round(256 / W), 3)[0]);
  blankTexture.colorSpace = THREE.SRGBColorSpace;
  const outside = new THREE.CanvasTexture(outsideCanvas(W, docket, date));
  outside.colorSpace = THREE.SRGBColorSpace; outside.anisotropy = anisotropy;
  const outsideMat = new THREE.MeshStandardMaterial({ map: outside, roughness: .92 });
  const pickables = [];

  // a rectangle of the sheet (sheet coordinates), as a front face (up) and a back face (down), placed relative to
  // the hinge at (hx, hz): returns a group whose origin is the hinge
  function panel(parent, x0, x1, z0, z1, hx, hz, front, back, segs = 1) {
    // the parent's own hinge, in sheet coordinates (the body's is the sheet's origin)
    const [px, pz] = parent.userData.hinge || [0, 0];
    const g = new THREE.Group(); g.position.set(hx - px, 0, hz - pz); g.userData.hinge = [hx, hz]; parent.add(g);
    for (const [mat, up] of [[front, true], [back, false]]) {
      const geo = new THREE.PlaneGeometry(x1 - x0, z1 - z0, segs, segs);
      geo.rotateX(up ? -Math.PI / 2 : Math.PI / 2);   // faces +y (front) or -y (back)
      const pos = geo.attributes.position, uv = geo.attributes.uv;
      for (let i = 0; i < pos.count; i++) {
        const x = pos.getX(i) + (x0 + x1) / 2, z = pos.getZ(i) + (z0 + z1) / 2;
        pos.setXYZ(i, x - hx, up ? 0 : -.0002, z - hz);
        const u = x / W, v = 1 - (z + H / 2) / H;
        uv.setXY(i, up ? u : 1 - u, v);
      }
      geo.computeVertexNormals(); geo.computeBoundingSphere();
      const m = new THREE.Mesh(geo, mat); m.castShadow = up; m.receiveShadow = true;
      g.add(m); pickables.push(m);
    }
    return g;
  }

  // ---- the first sheet, folded --------------------------------------------------------------------------
  const s0 = { turn: new THREE.Group(), t: 0, page: pageMat(pages[0]) };   // turns about x = 0 once it is open
  group.add(s0.turn);
  const flip = new THREE.Group(); flip.position.set(W / 2, 0, 0); s0.turn.add(flip);   // the packet turns over about its middle
  const body = new THREE.Group(); body.position.set(-W / 2, 0, 0); flip.add(body);
  const hz = H / 6, aw = A * W, bw = B * W;
  panel(body, aw, bw, -hz, hz, 0, 0, s0.page, outsideMat);
  const T = panel(body, aw, bw, -H / 2, -hz, 0, -hz, s0.page, outsideMat);
  const Bt = panel(body, aw, bw, hz, H / 2, 0, hz, s0.page, outsideMat);
  const L = panel(body, 0, aw, -hz, hz, aw, 0, s0.page, outsideMat);
  const LT = panel(L, 0, aw, -H / 2, -hz, aw, -hz, s0.page, outsideMat);
  const LB = panel(L, 0, aw, hz, H / 2, aw, hz, s0.page, outsideMat);
  const Rg = panel(body, bw, W, -hz, hz, bw, 0, s0.page, outsideMat);
  const RT = panel(Rg, bw, W, -H / 2, -hz, bw, -hz, s0.page, outsideMat);
  const RB = panel(Rg, bw, W, hz, H / 2, bw, hz, s0.page, outsideMat);
  // the seal: red wax, broken when the letter was opened; one half on the right flap's free edge, one on the
  // upper third it was pressed onto. Folded, both lie on top of the packet; open, both are under the sheet.
  const wax = new THREE.MeshStandardMaterial({ color: 0x8e1d17, roughness: .42, metalness: 0 });
  const sealR = Math.min(.055, W * .08), sealT = .006;
  const sealParts = [];
  const half = (parent, x, z) => {
    // theta from pi to 2 pi: the half disc on the -x side of its centre (in its parent's frame)
    const m = new THREE.Mesh(new THREE.CylinderGeometry(sealR, sealR * 1.04, sealT, 28, 1, false, Math.PI, Math.PI), wax);
    m.position.set(x, -sealT / 2 - .0003, z); m.castShadow = true; m.receiveShadow = true; parent.add(m); pickables.push(m); sealParts.push(m);
    // the impression of the seal matrix: a shallow disc of darker wax on the outer face
    const face = new THREE.Mesh(new THREE.CircleGeometry(sealR * .7, 28, Math.PI, Math.PI),
      new THREE.MeshStandardMaterial({ color: 0x6d1410, roughness: .55 }));
    face.rotation.x = Math.PI / 2; face.position.set(x, -sealT - .0005, z); parent.add(face); sealParts.push(face);
    return m;
  };
  // the flap's free edge is at x' = W - bw in its own frame, its back faces down until it is folded over; the half
  // on the -x' side lies on the flap, and folded it points right
  half(Rg, W - bw - .003, 0);
  // the upper third: hinge on x (any x), so its frame has the sheet's x; folded, its point (x, z' = -hz) comes to
  // the packet's middle; the half on the -x side meets the flap's half at x = 2 bw - W
  half(T, 2 * bw - W - .003, -hz);

  // ---- the other sheets: loose leaves under the first, each with two pages ---------------------------------
  const sheets = [s0];
  const NX = 18;
  for (let i = 1; i < sheetsN; i++) {
    const turn = new THREE.Group(); group.add(turn);
    const f = pageMat(pages[2 * i - 1]), b = pageMat(pages[2 * i] ?? null);
    const geos = [true, false].map(up => {
      const g = new THREE.PlaneGeometry(W, H, NX, 1);
      g.rotateX(up ? -Math.PI / 2 : Math.PI / 2);
      const uv = g.attributes.uv, pos = g.attributes.position;
      for (let k = 0; k < pos.count; k++) {
        const x = pos.getX(k) + W / 2; pos.setX(k, x); pos.setY(k, up ? 0 : -.0002);
        uv.setX(k, up ? x / W : 1 - x / W);
      }
      g.userData.rest = Float32Array.from(pos.array);
      return g;
    });
    const mf = new THREE.Mesh(geos[0], f), mb = new THREE.Mesh(geos[1], b);
    mf.castShadow = true; mf.receiveShadow = mb.receiveShadow = true;
    turn.add(mf, mb); pickables.push(mf, mb);
    turn.visible = false;
    sheets.push({ turn, t: 0, geos, page: f, back: b });
  }

  // ---- state: step 0 folded (docket up); step k (1..sheetsN): k-1 sheets turned -----------------------------
  let step = 0, u = 0, uGoal = 0;          // u: 0 folded, 1 open
  const lastBack = sheetsN > 1 && 2 * (sheetsN - 1) < pages.length;   // the last sheet's back has a page
  const steps = sheetsN + (lastBack ? 1 : 0);   // step k: k - 1 sheets turned
  function setStep(n, animate = true) {
    n = Math.max(0, Math.min(steps, Math.round(n)));
    step = n;
    uGoal = n > 0 ? 1 : 0;
    if (!animate) u = uGoal;
    sheets.forEach((s, i) => { s.goal = i < n - 1 ? 1 : 0; if (!animate) s.t = s.goal; });
    if (!animate && posed) { pose(); group.position.x = centre(); }
  }
  let posed = false;
  setStep(0, false);

  const bend = (s, t) => {                 // a loose sheet in flight curls a little at its free edge
    const k = .55 * Math.sin(Math.PI * t);
    for (const g of s.geos) {
      const pos = g.attributes.position, rest = g.userData.rest;
      for (let i = 0; i < pos.count; i++) {
        const x = rest[3 * i], sn = x / W, phi = Math.PI * t + k * sn * sn;
        // integrate along x: approximate with the local angle at sn (cheap and smooth for small k)
        const r = x;
        pos.setXYZ(i, r * Math.cos(phi) * (1 - .04 * k), r * Math.sin(phi) * (1 - .3 * k * sn) + rest[3 * i + 1], rest[3 * i + 2]);
      }
      pos.needsUpdate = true; g.computeVertexNormals(); g.computeBoundingSphere();
    }
  };

  function pose() {
    // folding: the packet turns over (0 - .22), the seal parts (.22 - .3), the side flaps open (.3 - .6), the upper
    // and lower thirds open (.6 - .92)
    const fl = phase(u, 0, .22), sides = phase(u, .3, .6), ends = phase(u, .6, .92);
    flip.rotation.z = Math.PI * (1 - fl);
    flip.position.y = Math.sin(Math.PI * fl) * .16 + (1 - fl) * (6 * EPS + sealT + .0012);   // lifted while it turns; docket up: on its back
    const rest = .045;                      // an old fold never quite lies flat
    T.rotation.x = Math.PI * (1 - ends) + rest * ends;  T.position.y = EPS * (1 - ends);
    Bt.rotation.x = -Math.PI * (1 - ends) - rest * ends; Bt.position.y = 2 * EPS * (1 - ends);
    LT.rotation.x = Math.PI * (1 - ends) + rest * ends;  LT.position.y = EPS * (1 - ends);
    RT.rotation.x = Math.PI * (1 - ends) + rest * ends;  RT.position.y = EPS * (1 - ends);
    LB.rotation.x = -Math.PI * (1 - ends) - rest * ends; LB.position.y = 2 * EPS * (1 - ends);
    RB.rotation.x = -Math.PI * (1 - ends) - rest * ends; RB.position.y = 2 * EPS * (1 - ends);
    L.rotation.z = -Math.PI * (1 - sides) - rest * sides; L.position.y = 5 * EPS * (1 - sides);
    Rg.rotation.z = Math.PI * (1 - sides) + rest * sides; Rg.position.y = 5 * EPS * (1 - sides);
    // the seal is on the outside of the first sheet: once another sheet lies on it, it is out of sight
    const buried = sheets.length > 1 && sheets[1].t > .02;
    for (const m of sealParts) m.visible = !buried;
    // the pile: unturned sheets on the right, the top one first; turned ones on the left
    sheets.forEach((s, i) => {
      if (i > 0) s.turn.visible = u > .9;
      const right = (sheetsN - i) * EPS * 1.4, left = (i + 1) * EPS * 1.4;
      if (i === 0) {
        s.turn.rotation.z = Math.PI * ease(s.t);
        s.turn.position.y = right + (left - right) * s.t + Math.sin(Math.PI * s.t) * .02;
        // folded, the packet stands for the whole letter at the sheet's middle
      } else {
        bend(s, ease(s.t));
        s.turn.position.y = right + (left - right) * s.t;
      }
    });
  }
  pose(); posed = true;

  // where the group should sit so that what is on the table is centred: the packet, the first page alone, an
  // opening of two pages, or the last page turned
  function centre() {
    if (step <= 1) return -W / 2;
    if (step - 1 >= sheetsN) return W / 2;        // every sheet turned: the last page alone, on the left
    return 0;
  }
  group.position.x = centre();

  function update(now, dt) {
    let moving = false;
    if (u !== uGoal) { u += Math.sign(uGoal - u) * Math.min(Math.abs(uGoal - u), dt / 2.6); moving = true; }
    for (const s of sheets) if (s.t !== s.goal) {
      // a sheet turns only once the letter is open
      if (u < .99 && s.goal > s.t) continue;
      s.t += Math.sign(s.goal - s.t) * Math.min(Math.abs(s.goal - s.t), dt / .9); moving = true;
    }
    const cx = centre(), d = cx - group.position.x;
    if (Math.abs(d) > 1e-4) { group.position.x += d * Math.min(1, dt * 4); moving = true; } else group.position.x = cx;
    if (moving) pose();
    return moving;
  }

  // the pages face up now (for the labels and sharper textures): [left, right]
  function visible() {
    if (step === 0) return [null, null];
    const k = step - 1;                       // sheets turned
    const leftPage = k === 0 ? null : k === 1 ? 'outside' : pages[2 * (k - 1)] ?? null;
    const rightPage = k >= sheetsN ? null : k === 0 ? pages[0] : pages[2 * k - 1] ?? null;
    return [leftPage, rightPage];
  }
  // which side of the table a picked mesh belongs to: the packet, or the left/right pile
  function sideOf(mesh) {
    if (step === 0) return 'packet';
    const p = new THREE.Vector3(); mesh.getWorldPosition(p);
    const local = group.worldToLocal(p.clone());
    return local.x < 0 ? 'left' : 'right';
  }
  return {
    group, pickables, steps, sheets: sheetsN,
    get step() { return step; },
    setStep, update, visible, sideOf, debugPose(x) { u = uGoal = x; pose(); },
    folded: () => step === 0,
    materials: () => sheets.flatMap(s => [s.page, s.back].filter(Boolean)),
  };
}
