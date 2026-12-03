// The reading room's books: volumes already standing in the glazed cases of the Ẓāhirīya model are lent
// out to the books listed in books/index.json. Each lent volume is hidden in the baked case and replaced by a
// book of the same size and pose dressed in that book's own spine, boards and page edges. Point at it to
// see what it is; click it to take it down: it slides out of the case, the book on the table is pushed aside,
// and it is carried to the table and opened.
// Units are those of the book viewer: one unit is 18 cm and the table top is y = 0.
import * as THREE from 'three';
import { loadStacks, shelfFaces, hash } from './genbook.js';

// The wall case on the reader's left, the nearest glazed case in view from the reading table.
const ANCHOR = new THREE.Vector3(-14.6, 3.2, -3.0);
const REACH = 9;                         // how far along the case books may be taken from
const EYE = { min: .6, max: 7.4 };       // shelf heights a reader can see into

// layout: for a room without lendable volumes (the Mogiła scan), a function that is given the books in
// shelf order and returns { slots, along, outward, centre, stand }: upright places on one of its shelves.
export async function addShelf({ world, camera, element, current, active, onTake, onStart, onReadCurrent, tableBook,
    index = 'books/index.json', layout = null, look = 'room' }) {
  // the Ẓāhirīya's lent books get the room's leather and page-edge finishes (materials.js); the scanned rooms are unlit
  const FINISH = look !== 'scan' ? await import('./materials.js') : null;
  // How the lent books are made to sit among the room's own: 'room' (the modelled Ẓāhirīya volumes, lit by the
  // scene, pale and matte under glass) or 'scan' (the Mogiła photogrammetry, whose light is baked into soft,
  // sun-faded photographs, so the books carry baked shading and an unlit material like the scan).
  // 'table' (Sultan Hasan): lit by the scene like 'room', but out in the open on a table, with no glass haze.
  // In the scan look the grain and the rubbed edges are painted into the pictures (grain, wear), the light being baked.
  const LOOK = look === 'scan'
    ? { filter: 'brightness(1.22) saturate(.7) sepia(.42) contrast(.84)', res: .26, blur: .7, baked: true, round: .55, tint: '#ffd9ad', grain: .32, wear: .16 }
    : look === 'table'
    ? { filter: 'brightness(1.05) saturate(.6) sepia(.2) contrast(.86)', res: .4, blur: .3, baked: false, round: .3 }
    : { filter: 'brightness(1.12) saturate(.38) sepia(.22) contrast(.72)', res: .4, blur: .4, baked: false, round: .25, haze: .18 };
  let grainTile = null;   // a small tile of fine noise, for the leather grain of the baked look
  const grainPattern = g => {
    if (!grainTile) {
      grainTile = document.createElement('canvas'); grainTile.width = grainTile.height = 96;
      const t = grainTile.getContext('2d'), px = t.createImageData(96, 96);
      let seed = 7; const rnd = () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296;
      for (let i = 0; i < px.data.length; i += 4) { const v = 96 + rnd() * 64 + (rnd() < .06 ? -40 : 0); px.data[i] = px.data[i + 1] = px.data[i + 2] = v; px.data[i + 3] = 255; }
      t.putImageData(px, 0, 0);
    }
    return g.createPattern(grainTile, 'repeat');
  };
  const list = await fetch(index).then(r => r.ok ? r.json() : []).catch(() => []);
  const lib = world.userData.librarySlots;
  if (!list.length || !(lib || layout)) return null;
  // shelf order: the first collection (finished targets, then the open catalogue items), then the books made from
  // the other write-ups (auto: targets/_bookshelf/auto.py). A room with fewer places lends the first ones.
  const first = list.filter(e => !e.auto);
  // After the first collection the shelves rotate: the newest write-ups, then a selection from the made books and the
  // closed stacks (books/writeups.json, bound in the browser) that changes every week. A room lends as many as it
  // has places for; every book is in the catalogue either way.
  const stacks = (await loadStacks()).map(e => ({ ...e, leaves: Math.ceil((e.figures || 2) / 2) + 4 }));
  const rest = [...list.filter(e => e.auto), ...stacks];
  const newest = rest.filter(e => e.added).sort((a, b) => b.added.localeCompare(a.added)).slice(0, 6);
  const week = Math.floor((Date.now() / 864e5 + 3) / 7);           // changes each Monday (UTC)
  const rotation = rest.filter(e => !newest.includes(e)).sort((a, b) => hash(a.id + week) - hash(b.id + week));
  const entries = [...first.filter(e => e.kind !== 'unsolved'), ...first.filter(e => e.kind === 'unsolved'), ...newest, ...rotation];
  const pos = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3();
  let chosen, along, outward, centre, stand, removedSlots = new Set();
  const bays = [];      // the stretches of case that hold lent books: { centre, along, outward, stand }
  if (layout) {
    const l = layout(entries, current);
    ({ along, outward, centre, stand } = l);
    chosen = entries.map(e => { const s = l.slots.find(x => x.id === e.id); return s ? { s, bay: s.bay ?? 0 } : null; });   // a book the room has no place for stays off the shelf
    bays.push({ centre, along, outward, stand, index: 0 });
    if (l.cabinet) bays.push({ ...l.cabinet, index: 1 });           // the new acquisitions on the cabinet
  } else {
  // ---- choose the volumes to lend, bay by bay ---------------------------------------------------------
  // Every lendable volume in the glazed cases is grouped by the case face it stands in (its outward direction
  // and the plane of the face) and cut into bays one post-to-post stretch long. The bays are filled nearest
  // the reading table first (the left wall case), so the first books are the ones in view from the table.
  const up = new THREE.Vector3(0, 1, 0);
  const faces = new Map();
  for (const s of lib.slots) {
    s.matrix.decompose(pos, q, sc);
    if (s.wrapped || s.w < .7 || s.h < .16 || pos.y < EYE.min || pos.y > EYE.max) continue;
    const out = new THREE.Vector3(0, 0, 1).applyQuaternion(q).setY(0).normalize();
    const turn = Math.round(Math.atan2(out.x, out.z) / (Math.PI / 4));
    const dir = new THREE.Vector3(Math.sin(turn * Math.PI / 4), 0, Math.cos(turn * Math.PI / 4));
    const key = `${turn}:${Math.round(pos.dot(dir) / 2)}`;
    if (!faces.has(key)) faces.set(key, { out: new THREE.Vector3(), cands: [] });
    faces.get(key).out.add(out);                  // the face's real direction: the mean of its volumes'
    faces.get(key).cands.push({ s, p: pos.clone(), q: q.clone() });
  }
  const SPAN = 5.2;
  const bayList = [];
  for (const f of faces.values()) {
    f.out.normalize();
    const al = new THREE.Vector3().crossVectors(up, f.out).normalize();
    f.cands.sort((x, y) => x.p.dot(al) - y.p.dot(al));
    let cur = null;
    for (const c of f.cands) {
      if (!cur || c.p.dot(al) > cur.from + SPAN) { cur = { from: c.p.dot(al), along: al, outward: f.out, cands: [] }; bayList.push(cur); }
      cur.cands.push(c);
    }
  }
  for (const bay of bayList) {
    bay.centre = bay.cands.reduce((a, c) => a.add(c.p), new THREE.Vector3()).divideScalar(bay.cands.length);
    bay.stand = bay.centre.clone().addScaledVector(bay.outward, 9.5).add(new THREE.Vector3(0, .4, 0));
  }
  const usable = bayList.filter(b => b.cands.length >= 2)
    .sort((x, y) => x.centre.distanceTo(ANCHOR) - y.centre.distanceTo(ANCHOR));
  if (!usable.length) return null;
  // Lend only volumes that can be seen from in front of their bay: posts, rails and other piles hide some.
  // Glass does not count as a blocker.
  const sight = new THREE.Raycaster();
  const blockers = [];
  world.traverse(o => { if (o.isMesh && !(o.material?.transparent)) blockers.push(o); });
  const removedAll = new Set(), lentSlots = new Set();
  chosen = [];
  for (const [bi, bay] of usable.entries()) {
    if (chosen.length >= list.length) break;
    const seen = bay.cands.filter(c => {
      const toward = c.p.clone().sub(bay.stand), far = toward.length();
      sight.set(bay.stand, toward.normalize()); sight.far = far + 2;
      const hit = sight.intersectObjects(blockers, false)[0];
      return hit && hit.distance > far - c.s.d / 2 - .45;        // the first thing hit is this volume's own face
    });
    const piles = new Map();
    for (const c of seen) {
      const key = `${Math.round(c.p.dot(bay.along) / .9)}:${Math.round(c.p.y / 3.2)}`;   // a pile on one shelf
      if (!piles.has(key)) piles.set(key, []);
      piles.get(key).push(c);
    }
    const ordered = [...piles.values()].map(p => p.sort((a, b) => b.p.y - a.p.y))
      .sort((a, b) => a[0].p.dot(bay.along) - b[0].p.dot(bay.along));
    // Every other volume of a pile, so that no lent book lies directly on another and each shows its whole
    // spine, and only where the book has room (clearance(), below).
    const room = clearance(lib, bay.centre, SPAN + 4, removedAll);
    const before = chosen.length;
    const tryLend = c => {
      if (!c || chosen.length >= list.length || lentSlots.has(c.s)) return;
      const fit = room.fit(c.s, lentSlots);
      if (!fit) return;
      for (const r of fit.remove) removedAll.add(r);
      c.s.fit = fit; c.bay = bi; lentSlots.add(c.s); chosen.push(c);
    };
    for (let depth = 0; chosen.length < list.length && depth < 9; depth += 2) for (const pile of ordered) tryLend(pile[depth]);
    for (let depth = 1; chosen.length < list.length && depth < 9; depth += 2) for (const pile of ordered) {
      if (lentSlots.has(pile[depth - 1]?.s) || lentSlots.has(pile[depth + 1]?.s)) continue;
      tryLend(pile[depth]);
    }
    if (chosen.length > before) bays.push({ ...bay, index: bays.length });
  }
  for (const c of chosen) c.bay = bays.findIndex(x => x.centre === usable[c.bay].centre);
  removedSlots = removedAll;
  ({ along, outward, centre, stand } = bays[0] || usable[0]);
  // bay by bay; in each, the books in reading order: top shelf first, along the case
  chosen.sort((a, b) => a.bay - b.bay || b.p.y - a.p.y || a.p.dot(bays[a.bay].along) - b.p.dot(bays[a.bay].along));
  }

  // The lent books' pictures wait until the open book on the table has its pages (book.js sends
  // 'library-table-ready'), then come three at a time, so a first visit is not spent on the shelf. Asked for the
  // shelf view, or after eight seconds, they start at once.
  const later = [];
  let running = 0, started = false;
  const pump = () => {
    while (started && running < 3 && later.length) {
      const [img, url] = later.shift(); running++;
      const done = () => { running--; pump(); };
      img.addEventListener('load', done, { once: true }); img.addEventListener('error', done, { once: true });
      img.src = url;
    }
  };
  const start = () => { if (!started) { started = true; pump(); } };
  const fetchLater = (img, url) => { later.push([img, url]); pump(); };
  if (window.__libraryTableReady || new URLSearchParams(location.search).get('view') === 'shelf') start();
  else { document.addEventListener('library-table-ready', start, { once: true }); setTimeout(start, 8000); }
  // ---- the lent books: each wears its own model's spine, boards and page edges ----------------------------
  // The volumes lie flat, as the cases store them, with the spine towards the glass.
  // Each photograph is graded to the room's palette, brought down to roughly the texture resolution of the
  // books around it, and (on spines) given the light and dark of a rounded back and the gap beside it.
  const load = (url, turn = 0, spine = false) => {
    const t = new THREE.Texture();
    t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
    if (turn) { t.center.set(.5, .5); t.rotation = turn; }
    const img = new Image();
    img.onload = () => {
      const w = Math.max(24, Math.round(img.width * LOOK.res)), h = Math.max(24, Math.round(img.height * LOOK.res));
      const c = document.createElement('canvas'); c.width = w; c.height = h;
      const g = c.getContext('2d');
      g.filter = `${LOOK.filter} blur(${LOOK.blur}px)`;
      g.drawImage(img, 0, 0, w, h);
      g.filter = 'none';
      if (LOOK.haze) { g.fillStyle = `rgba(214,206,190,${LOOK.haze})`; g.fillRect(0, 0, w, h); }
      if (LOOK.tint) {                               // the scan's warm, sunlit cast
        g.globalCompositeOperation = 'multiply'; g.fillStyle = LOOK.tint; g.fillRect(0, 0, w, h);
        g.globalCompositeOperation = 'source-over';
      }
      if (LOOK.grain) {                               // leather grain, faint
        g.globalCompositeOperation = 'soft-light'; g.globalAlpha = LOOK.grain; g.fillStyle = grainPattern(g); g.fillRect(0, 0, w, h);
        g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
      }
      if (LOOK.wear) {                                // edges and corners rubbed paler, as handled leather is
        const m = Math.max(2, Math.round(Math.min(w, h) * .06));
        for (const [x0, y0, x1, y1] of [[0, 0, m, 0], [w, 0, w - m, 0], [0, 0, 0, m], [0, h, 0, h - m]]) {
          const gr = g.createLinearGradient(x0, y0, x1, y1);
          gr.addColorStop(0, `rgba(255,236,206,${LOOK.wear})`); gr.addColorStop(1, 'rgba(255,236,206,0)');
          g.fillStyle = gr; g.fillRect(0, 0, w, h);
        }
      }
      if (spine) {                                   // across the spine: dark at the joints, light on the crown
        const across = g.createLinearGradient(0, 0, w, 0);
        across.addColorStop(0, `rgba(10,6,2,${.75 * LOOK.round})`);
        across.addColorStop(.18, `rgba(10,6,2,${.12 * LOOK.round})`);
        across.addColorStop(.45, `rgba(255,244,222,${.22 * LOOK.round})`);
        across.addColorStop(.62, 'rgba(0,0,0,0)');
        across.addColorStop(.86, `rgba(10,6,2,${.25 * LOOK.round})`);
        across.addColorStop(1, `rgba(10,6,2,${.8 * LOOK.round})`);
        g.fillStyle = across; g.fillRect(0, 0, w, h);
        const along = g.createLinearGradient(0, 0, 0, h);   // worn, darker head and tail
        along.addColorStop(0, `rgba(20,12,4,${.35 * LOOK.round})`); along.addColorStop(.06, 'rgba(0,0,0,0)');
        along.addColorStop(.94, 'rgba(0,0,0,0)'); along.addColorStop(1, `rgba(20,12,4,${.4 * LOOK.round})`);
        g.fillStyle = along; g.fillRect(0, 0, w, h);
      }
      t.image = c; t.needsUpdate = true; dirty = true;
    };
    fetchLater(img, url);
    return t;
  };
  // the scan is unlit: a lent book there carries its shading in the material colour, face by face
  const surface = (map, shade = 1) => LOOK.baked
    ? new THREE.MeshBasicMaterial({ map, color: new THREE.Color(shade, shade * .98, shade * .95), toneMapped: false })
    : new THREE.MeshStandardMaterial({ map, roughness: .96, metalness: 0 });
  async function assets(e) {
    if (e.gen) {                                       // a book from the stacks: its boards and spine drawn here
      const f = shelfFaces(e);
      return { urls: { spine: await f.spine, front: await f.front, back: await f.back }, rtl: false };
    }
    const base = e.id === 'ljs51' ? '' : e.id === 'voynich' ? 'voynich/' : `books/${e.id}/`;
    if (e.faces?.front) return { base, ...e.faces, rtl: e.id === 'ljs51' || e.direction === 'rtl' };   // listed in index.json
    const pages = await fetch(base + 'pages.json').then(r => r.json()).catch(() => null);
    if (!pages) return null;
    if (e.id === 'ljs51') return { base, spine: pages.at(-1).id, front: pages[0].id, back: pages.at(-2).id, rtl: true };
    const leaves = pages.filter(p => p.front);
    return { base, spine: pages.find(p => p.spine)?.spine.id, front: leaves[0].front.id, back: leaves.at(-1).back.id,
      rtl: e.direction === 'rtl' };
  }
  const edgeColor = LOOK.baked ? new THREE.MeshBasicMaterial({ color: 0xa8977c, toneMapped: false })
    : new THREE.MeshStandardMaterial({ color: 0xcfc4ad, roughness: .97 });
  const books = [];
  entries.forEach((e, i) => {
    const c = chosen[i]; if (!c) return;
    const { s } = c;
    if (!s.upright && lib && !layout) lib.setShown(s, false);   // a modelled volume makes way (a layout's flat books lie on furniture)
    if (i === 0) for (const r of removedSlots) lib.setShown(r, false);   // neighbours taken out to make room
    const tone = new THREE.Color(e.spine?.color || s.cover).lerp(new THREE.Color(LOOK.baked ? 0xa67a50 : 0xb8ad98), .55);
    const plain = LOOK.baked ? new THREE.MeshBasicMaterial({ color: tone, toneMapped: false }) : new THREE.MeshStandardMaterial({ color: tone, roughness: .96 });
    // BoxGeometry faces: +x, -x, +y (the upper board), -y, +z (the spine, facing the glass), -z (fore-edge)
    // flat: boards on +y/-y; upright (standing on a shelf): boards on +x/-x. The spine is +z either way.
    const mats = s.upright ? [plain, plain, edgeColor, edgeColor, plain, edgeColor] : [edgeColor, edgeColor, plain, plain, plain, edgeColor];
    const mesh = new THREE.Mesh(new THREE.BoxGeometry(s.w, s.h, s.fit?.depth ?? s.d), mats);
    // the Ẓāhirīya: leather grain and rubbed edges on the boards and spine, leaves on the page edges
    const half = [s.w / 2, s.h / 2, (s.fit?.depth ?? s.d) / 2];
    const finishMats = (list, edges) => {
      if (!FINISH) return list;
      const done = new Map();
      return list.map(m => {
        if (done.has(m)) return done.get(m);
        let f = m;
        if (m === edges || m === edgeColor) { f = m.clone(); FINISH.edgeFinish(f, { half, axis: s.upright ? 0 : 1, lines: 1400, ao: .3 }); }
        else FINISH.leatherFinish(f, { half, scale: 190, wear: .45, bump: .4 });
        done.set(m, f); return f;
      });
    };
    mesh.material = finishMats(mats.slice(), edgeColor);
    mesh.castShadow = mesh.receiveShadow = true;
    s.matrix.decompose(mesh.position, mesh.quaternion, sc);
    if (s.fit?.shift) mesh.position.addScaledVector(new THREE.Vector3(0, 0, 1).applyQuaternion(mesh.quaternion), s.fit.shift);
    mesh.userData = { entry: e, slot: s, bay: c.bay ?? 0, home: mesh.position.clone(), out: 0, want: 0,
      outward: new THREE.Vector3(0, 0, 1).applyQuaternion(mesh.quaternion) };
    mesh.visible = e.id !== current;                     // the book on the table leaves a gap in its pile
    world.add(mesh); books.push(mesh);
    assets(e).then(a => {
      if (!a) return;
      const m = (url, turn, shade = 1, spine = false) => surface(load(url, turn, spine), shade);
      const page = id => a.urls ? a.urls[id] : `${a.base}pages/${id}.jpg`;
      if (a.urls) Object.assign(a, { spine: 'spine', front: 'front', back: 'back' });
      // the spine photograph runs up the spine; lying flat it runs across, head to the reader's left
      const edges = m(a.urls ? 'books/stack-paper.jpg' : `${a.base}stack-left.jpg`, 0, .82);
      if (s.upright) {                                   // standing: the spine photograph as it is
        mats[4] = m(page(a.spine), 0, 1, true);
        mats[1] = m(page(a.front), 0, .58); mats[0] = m(page(a.back), 0, .5);
        mats[2] = mats[3] = mats[5] = edges;
        mesh.material = finishMats(mats.slice(), edges); dirty = true;
        return;
      }
      mats[4] = m(page(a.spine), a.rtl ? -Math.PI / 2 : Math.PI / 2, 1, true);
      // upper board: the front cover, its spine edge against the spine
      mats[2] = m(page(a.front), a.rtl ? Math.PI / 2 : -Math.PI / 2, .9);
      mats[3] = m(page(a.back), a.rtl ? -Math.PI / 2 : Math.PI / 2, .6);
      mats[0] = mats[1] = mats[5] = edges;
      mesh.material = finishMats(mats.slice(), edges);
      dirty = true;
    });
  });

  // ---- catalogue cards (modelled rooms only) -----------------------------------------------------------
  // The Ẓāhirīya is the mausoleum of Baybars: nothing of ours is put up in it but a plain paper card in each bay
  // that holds lent books, hung on the spine of one of the room's own volumes below them, as a librarian marks a
  // shelf. No name, no colour, no movement; a card is left out wherever it would touch anything.
  const cards = [];
  if (!layout && lib) {
    const near = new THREE.Vector3(), here = new THREE.Vector3();
    for (const bay of bays) {
      const inBay = books.filter(m => m.userData.bay === bay.index);
      if (!inBay.length) continue;
      const lowest = inBay.reduce((a, m) => m.userData.home.y < a.userData.home.y ? m : a);
      const lent = new Set(books.map(m => m.userData.slot));
      // the room's own volume just below the lowest lent book, in the same pile
      let host = null, best = Infinity;
      for (const sl of lib.slots) {
        if (lent.has(sl) || removedSlots.has(sl) || sl.wrapped) continue;
        sl.matrix.decompose(here, q, sc);
        const dy = lowest.userData.home.y - here.y;
        near.copy(here).setY(0);
        const flat = near.distanceTo(lowest.userData.home.clone().setY(0));
        if (dy > .05 && dy < 1.2 && flat < .35 && dy < best) { best = dy; host = sl; }
      }
      if (!host) continue;
      const years = inBay.flatMap(m => (String(m.userData.entry.date).match(/\b(1[0-9]{3})\b/g) || []).map(Number));
      const open = inBay.filter(m => m.userData.entry.kind === 'unsolved').length;
      const lines = [open === inBay.length ? 'Lent for reading · not yet deciphered' : 'Lent for reading',
        years.length ? `${Math.min(...years)}–${Math.max(...years)}` : `${inBay.length} books`];
      const c = document.createElement('canvas'); c.width = 384; c.height = 96;
      const g = c.getContext('2d');
      g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, 384, 96);
      g.fillStyle = '#2a2219'; g.textAlign = 'center';
      g.font = 'italic 30px "Palatino Linotype", Palatino, Georgia, serif'; g.fillText(lines[0], 192, 40);
      g.font = '28px "Palatino Linotype", Palatino, Georgia, serif'; g.fillText(lines[1], 192, 78);
      const map = new THREE.CanvasTexture(c); map.colorSpace = THREE.SRGBColorSpace;
      const w = Math.min(.62, host.w * .8), h = w / 4;
      const card = new THREE.Mesh(new THREE.BoxGeometry(w, h, .004),
        new THREE.MeshStandardMaterial({ map, roughness: .95, color: 0xd8d0be }));
      host.matrix.decompose(card.position, card.quaternion, sc);
      card.position.addScaledVector(new THREE.Vector3(0, 0, 1).applyQuaternion(card.quaternion), host.d / 2 + .035);   // clear of its boards (d + .035) and spine strap
      card.updateMatrixWorld(true);
      // leave it out if it would pass into the glass, the case or another volume
      const box = obbOf(card.matrixWorld, new THREE.Box3(new THREE.Vector3(-w / 2, -h / 2, -.002), new THREE.Vector3(w / 2, h / 2, .002)));
      let clear = true;
      for (const mesh of lib.instanced()) {
        if (!clear) break;
        if (!mesh.geometry.boundingBox) mesh.geometry.computeBoundingBox();
        const m4 = new THREE.Matrix4();
        for (let i = 0; i < mesh.count && clear; i++) {
          mesh.getMatrixAt(i, m4); if (Math.abs(m4.determinant()) < 1e-12) continue;
          m4.premultiply(mesh.matrixWorld);
          if (penetration(box, obbOf(m4, mesh.geometry.boundingBox), .001)) clear = false;
        }
      }
      world.traverse(o => { if (clear && o.isMesh && !o.isInstancedMesh && o.material?.transparent) {
        if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
        if (penetration(box, obbOf(o.matrixWorld, o.geometry.boundingBox), .001)) clear = false; } });   // the glazing
      if (!clear) continue;
      card.name = 'catalogue card'; world.add(card); cards.push(card);
    }
  }

  // ---- pointing and picking ----------------------------------------------------------------------------
  const tip = document.createElement('div');
  Object.assign(tip.style, { position: 'fixed', pointerEvents: 'none', zIndex: 20, padding: '7px 10px', maxWidth: '300px',
    borderRadius: '7px', background: 'rgba(20,17,14,.92)', border: '1px solid rgba(239,230,212,.2)', color: '#efe6d4',
    font: '13px/1.35 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif', display: 'none' });
  document.body.append(tip);
  const veil = document.createElement('div');
  Object.assign(veil.style, { position: 'fixed', inset: 0, background: '#14110e', opacity: 0, pointerEvents: 'none',
    transition: 'opacity .45s', zIndex: 30 });
  document.body.append(veil);

  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
  let hover = null, pressed = null, taking = null, dirty = true;
  function pick(x, y) {
    if (taking || !active()) return null;
    const r = element.getBoundingClientRect();
    ndc.set(((x - r.left) / r.width) * 2 - 1, -((y - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, camera);
    const hit = ray.intersectObjects(books.filter(m => m.visible), false)[0];
    return hit && hit.distance < 45 ? hit.object : null;
  }
  function setHover(m, x, y) {
    if (hover !== m) {
      if (hover) hover.userData.want = 0;
      hover = m; dirty = true;
      if (m) m.userData.want = 1;
      element.style.cursor = m ? 'pointer' : '';
    }
    if (!m) { tip.style.display = 'none'; return; }
    const e = m.userData.entry;
    tip.replaceChildren();
    const line = (text, css) => { const el = document.createElement('div'); el.textContent = text; Object.assign(el.style, css); tip.append(el); };
    line(e.title, { fontWeight: '600' });
    line([e.date, e.place].filter(Boolean).join(' · '), { color: '#a99f8c' });
    if (e.shelf) line(e.shelf, { color: '#8f8676', fontSize: '12px', fontStyle: 'italic' });
    // the outcome in the site's own wording (outcome.method), and for the open catalogue items, that they are open
    line(e.kind === 'unsolved' ? `Not solved · open in the catalogue${e.catalogueId ? ` (no. ${e.catalogueId})` : ''}` : (e.outcome || ''),
      { color: e.kind === 'unsolved' ? '#c9a0a0' : '#b8c7a6', marginTop: '3px' });
    line(matchMedia('(pointer:coarse)').matches ? 'Tap again to take it to the table' : 'Click to take it to the table', { color: '#d9a65a', marginTop: '3px' });
    tip.style.display = 'block';
    const r = element.getBoundingClientRect();
    tip.style.left = `${Math.max(8, Math.min(x + 16, r.right - Math.min(310, innerWidth - 16)))}px`; tip.style.top = `${Math.min(y + 18, innerHeight - 170)}px`;
    tip.style.maxWidth = `${Math.min(300, innerWidth - 24)}px`;
  }
  element.addEventListener('pointermove', e => {
    if (document.pointerLockElement === element) return;
    setHover(pick(e.clientX, e.clientY), e.clientX, e.clientY);
  });
  element.addEventListener('pointerleave', () => setHover(null));
  // Capture phase: a press on a lent book must not start the fly controls' drag-to-look or the orbit.
  element.addEventListener('pointerdown', e => {
    if (e.button !== 0 || document.pointerLockElement === element) return;
    const m = pick(e.clientX, e.clientY);
    if (!m) return;
    pressed = { m, x: e.clientX, y: e.clientY };
    e.stopImmediatePropagation(); e.preventDefault();
  }, true);
  element.addEventListener('pointerup', e => {
    if (!pressed) return;
    const { m, x, y } = pressed; pressed = null;
    if (Math.hypot(e.clientX - x, e.clientY - y) >= 8 || pick(e.clientX, e.clientY) !== m) return;
    if (e.pointerType !== 'mouse' && hover !== m) { setHover(m, e.clientX, e.clientY); return; }   // touch: look first
    take(m.userData.entry.id);
  }, true);
  // In mouse-look (pointer lock) the book under the centre of the screen is the one pointed at.
  document.addEventListener('mousedown', e => {
    if (document.pointerLockElement !== element || e.button !== 0) return;
    const r = element.getBoundingClientRect();
    const m = pick(r.left + r.width / 2, r.top + r.height / 2);
    if (m) { document.exitPointerLock(); take(m.userData.entry.id); }
  });

  // ---- taking a book down ------------------------------------------------------------------------------
  function take(id) {
    if (taking) return;
    if (id === current) { onReadCurrent?.(); return; }
    const m = books.find(b => b.userData.entry.id === id);
    if (!m || !m.visible) { onTake(id); return; }
    setHover(null);
    const u = m.userData;
    const start = m.position.clone(), startQ = m.quaternion.clone();
    const pulled = start.clone().addScaledVector(u.outward, u.slot.d + 1.2);
    const end = new THREE.Vector3(0, (u.slot.upright ? u.slot.w : u.slot.h) / 2 + .002, 0);
    const lift = pulled.clone().lerp(end, .5).setY(Math.max(pulled.y, end.y) + 2.2);
    // lying flat on the table with its spine to the reader's left
    const endQ = u.slot.upright
      ? new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(   // thickness up, spine left
        new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, 0, -1), new THREE.Vector3(-1, 0, 0)))
      : new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), u.slot.spineSide > 0 ? Math.PI : 0);
    onStart?.(id);
    taking = { m, id, t0: performance.now(), start, startQ, pulled, lift, end, endQ, tableFrom: tableBook?.position.clone() };
  }
  const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  const bez = (a, b, c, t, out) => out.copy(a).multiplyScalar((1 - t) ** 2).addScaledVector(b, 2 * (1 - t) * t).addScaledVector(c, t * t);
  const tmp = new THREE.Vector3();

  // Where to stand to see the lent books: in front of the case, at eye level.
  // Stand back far enough that every lent book fits in the clear band of the screen, between the title
  // panel at the top and the control bar at the foot (measured from the page, so it follows the layout).
  function viewpoint(bay = 0) {
    const box = new THREE.Box3();
    const facing = bays[bay]?.outward ?? outward;
    for (const m of books) if (m.visible && m.userData.bay === bay) box.expandByPoint(m.userData.home);
    if (box.isEmpty()) return { position: stand.clone(), target: centre.clone() };
    const H = element.clientHeight || innerHeight;
    const top = Math.min(H * .4, document.querySelector('header')?.getBoundingClientRect().bottom ?? 0) + 24;
    const foot = Math.max(H * .6, document.getElementById('bar')?.getBoundingClientRect().top ?? H) - 24;
    const band = (foot - top) / H, shift = ((top + foot) / 2 - H / 2) / H;    // fraction of the screen height
    const half = Math.tan(THREE.MathUtils.degToRad(30));                      // the shelf view uses a 60 degree field
    const size = box.getSize(new THREE.Vector3()), mid = box.getCenter(new THREE.Vector3());
    const distance = Math.max(7, (size.y + .9) / (2 * half * band));
    // move the aim up so the books' middle lands in the middle of the band, not of the screen
    const target = mid.clone().add(new THREE.Vector3(0, shift * 2 * half * distance, 0));
    const position = target.clone().addScaledVector(facing, distance);
    // books lying flat on a table (no case): look down on the piles, about thirty degrees, instead of at their edges
    if (!books.some(m => m.visible && m.userData.bay === bay && m.userData.slot?.upright)) {
      position.addScaledVector(facing, -distance * .14).y += distance * .52;
    }
    return { position, target };
  }
  return {
    take, viewpoint, books, bays, cards,
    update(now) {
      let changed = dirty; dirty = false;
      for (const m of books) {   // a pointed-at book slides partway out of its pile
        const u = m.userData;
        if (taking?.m === m) continue;
        if (Math.abs(u.out - u.want) > .001) {
          u.out += (u.want - u.out) * .2; changed = true;
          m.position.copy(u.home).addScaledVector(u.outward, .45 * u.out);
        }
      }
      if (taking) {
        const k = (now - taking.t0) / 1000, m = taking.m;
        if (k < .6) {                                    // out of the case
          m.position.lerpVectors(taking.start, taking.pulled, ease(k / .6));
        } else if (k < 2.0) {                            // carried to the table
          const t = ease((k - .6) / 1.4);
          bez(taking.pulled, taking.lift, taking.end, t, m.position);
          m.quaternion.slerpQuaternions(taking.startQ, taking.endQ, t);
        } else if (!taking.left) {
          m.position.copy(taking.end); m.quaternion.copy(taking.endQ);
          taking.left = true; veil.style.opacity = 1;
          setTimeout(() => onTake(taking.id), 480);
        }
        if (tableBook && taking.tableFrom && k < 1.4)    // the open book is slid away along the table
          tableBook.position.copy(taking.tableFrom).add(tmp.set(0, 0, -3.2 * ease(Math.min(1, k / 1.2))));
        changed = true;
      }
      return changed;
    },
  };
}

// ---- clearance -----------------------------------------------------------------------------------------
// Oriented boxes for every instanced part of the room near the shelf (volumes, boards, rails, case backs), each
// with the lendable volume it belongs to, if any. fit(slot) says whether a book can stand in the slot's place:
//  - the slot's own parts are hidden and do not count;
//  - a neighbouring volume the book would cut into is taken out too, but only one that nothing rests on, that is
//    not a wrapped bundle (its tongue would stay behind) and that is not beneath the book itself;
//  - the case (a board, a rail, the back panel) is never cut: where only the back is in the way the book is made
//    shallower from the back, by at most a third; anything else and the slot is not used.
const EPS = .006;                         // about a millimetre: touching is allowed, passing through is not
export function obbOf(matrix, box) {
  const c = box.getCenter(new THREE.Vector3()).applyMatrix4(matrix), size = box.getSize(new THREE.Vector3()).multiplyScalar(.5);
  const e = matrix.elements, ax = [0, 1, 2].map(i => new THREE.Vector3(e[i * 4], e[i * 4 + 1], e[i * 4 + 2]));
  const half = ax.map((a, i) => { const l = a.length(); a.divideScalar(l || 1); return size.getComponent(i) * l; });
  return { c, ax, half, r: Math.hypot(...half) };
}
// how far A and B pass into each other (0 when they are apart or only touch)
export function penetration(A, B, eps = EPS) {
  const d = B.c.clone().sub(A.c);
  if (d.length() > A.r + B.r) return 0;
  const axes = [...A.ax, ...B.ax];
  for (const a of A.ax) for (const b of B.ax) { const x = a.clone().cross(b); if (x.lengthSq() > 1e-8) axes.push(x.normalize()); }
  let least = Infinity;
  for (const L of axes) {
    const ra = A.ax.reduce((s, a, i) => s + A.half[i] * Math.abs(a.dot(L)), 0);
    const rb = B.ax.reduce((s, a, i) => s + B.half[i] * Math.abs(a.dot(L)), 0);
    const pen = ra + rb - Math.abs(d.dot(L));
    if (pen < eps) return 0;
    least = Math.min(least, pen);
  }
  return least;
}
// the overlap of B with A along A's own axis i, and on which side of A it lies
function alongAxis(A, B, i) {
  const L = A.ax[i], d = B.c.clone().sub(A.c).dot(L);
  const rb = B.ax.reduce((s, a, k) => s + B.half[k] * Math.abs(a.dot(L)), 0);
  return { pen: A.half[i] + rb - Math.abs(d), side: Math.sign(d) };
}
export function clearance(lib, centre, radius, removed = new Set()) {
  const m4 = new THREE.Matrix4(), owner = new Map(), items = [];
  for (const s of lib.slots) for (const [zone, material, index] of s.parts) {
    const mesh = lib.meshFor(zone, material); if (mesh) owner.set(mesh.uuid + ':' + index, s);
  }
  const at = new THREE.Vector3();
  for (const mesh of lib.instanced()) {
    mesh.updateMatrixWorld(true);
    if (!mesh.geometry.boundingBox) mesh.geometry.computeBoundingBox();
    for (let i = 0; i < mesh.count; i++) {
      mesh.getMatrixAt(i, m4);
      if (Math.abs(m4.determinant()) < 1e-12) continue;
      m4.premultiply(mesh.matrixWorld);
      const o = obbOf(m4, mesh.geometry.boundingBox);
      if (o.c.distanceTo(centre) > radius + o.r) continue;
      items.push({ o, slot: owner.get(mesh.uuid + ':' + i) ?? null });
    }
  }
  const box = new THREE.Box3();
  const slotBox = (s, depth = s.d, shift = 0) => {
    box.min.set(-s.w / 2, -s.h / 2, -depth / 2 + shift); box.max.set(s.w / 2, s.h / 2, depth / 2 + shift);
    return obbOf(s.matrix, box);
  };
  const lentBox = s => slotBox(s, s.fit?.depth ?? s.d, s.fit?.shift ?? 0);
  const partsOf = new Map();
  for (const it of items) if (it.slot) { if (!partsOf.has(it.slot)) partsOf.set(it.slot, []); partsOf.get(it.slot).push(it.o); }
  const middle = s => { const ps = partsOf.get(s) || []; return ps.reduce((a, o) => a + o.c.y, 0) / (ps.length || 1); };
  const up = new THREE.Vector3(0, 1, 0);
  // does anything still standing rest on volume n: a part of another volume, or a lent book, just above it?
  function holdsUp(n, lentBoxes) {
    const own = partsOf.get(n) || [];
    const raised = own.map(o => ({ ...o, c: o.c.clone().addScaledVector(up, .035) }));
    const floor = Math.max(...own.map(o => o.c.y));
    for (const it of items) {
      if (it.slot === n || (it.slot && removed.has(it.slot)) || it.o.c.y <= floor) continue;
      if (raised.some(o => penetration(o, it.o))) return true;
    }
    for (const L of lentBoxes) if (L.c.y > floor && raised.some(o => penetration(o, L))) return true;
    return false;
  }
  return {
    removed,
    remove(s) { removed.add(s); },
    fit(s, lent) {
      let depth = s.d, shift = 0;
      let A = slotBox(s);
      // the case first: only the back may be dealt with, by a shallower book
      for (const it of items) {
        if (it.slot || !penetration(A, it.o)) continue;
        const z = alongAxis(A, it.o, 2);
        const free = s.d - z.pen - EPS;
        if (z.side > 0 || free < s.d * .67) return null;   // on the glass side, or too deep a cut
        if (free < depth) { depth = free; shift = (s.d - depth) / 2; }
      }
      if (depth !== s.d) {
        A = slotBox(s, depth, shift);
        for (const it of items) if (!it.slot && penetration(A, it.o)) return null;
      }
      const others = [...lent].map(lentBox);
      if (others.some(L => penetration(A, L))) return null;
      const remove = new Set();
      for (const it of items) {
        const n = it.slot;
        if (!n || n === s || removed.has(n) || remove.has(n) || lent.has(n) || !penetration(A, it.o)) continue;
        if (n.wrapped) return null;
        if (middle(n) < A.c.y - A.half[1] * .6) return null;   // it lies under the book and holds it up
        remove.add(n);
      }
      for (const n of remove) removed.add(n);
      const blocked = [...remove].some(n => holdsUp(n, [...others, A]));
      for (const n of remove) removed.delete(n);
      if (blocked) return null;
      return { depth, shift, remove: [...remove] };
    },
  };
}
