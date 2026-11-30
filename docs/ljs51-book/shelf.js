// The reading room's books: volumes already standing in the glazed cases of the Ẓāhirīya model are lent
// out to the books listed in books/index.json. Each lent volume is hidden in the baked case and replaced by a
// book of the same size and pose dressed in that book's own spine, boards and page edges. Point at it to
// see what it is; click it to take it down: it slides out of the case, the book on the table is pushed aside,
// and it is carried to the table and opened.
// Units are those of the book viewer: one unit is 18 cm and the table top is y = 0.
import * as THREE from 'three';

// The wall case on the reader's left, the nearest glazed case in view from the reading table.
const ANCHOR = new THREE.Vector3(-14.6, 3.2, -3.0);
const REACH = 9;                         // how far along the case books may be taken from
const EYE = { min: .6, max: 7.4 };       // shelf heights a reader can see into

// layout: for a room without lendable volumes (the Mogiła scan), a function that is given the books in
// shelf order and returns { slots, along, outward, centre, stand }: upright places on one of its shelves.
export async function addShelf({ world, camera, element, current, active, onTake, onStart, onReadCurrent, tableBook,
    index = 'books/index.json', layout = null, look = 'room' }) {
  // How the lent books are made to sit among the room's own: 'room' (the modelled Ẓāhirīya volumes, lit by the
  // scene, pale and matte under glass) or 'scan' (the Mogiła photogrammetry, whose light is baked into soft,
  // sun-faded photographs, so the books carry baked shading and an unlit material like the scan).
  const LOOK = look === 'scan'
    ? { filter: 'brightness(1.22) saturate(.7) sepia(.42) contrast(.84)', res: .26, blur: .7, baked: true, round: .55, tint: '#ffd9ad' }
    : { filter: 'brightness(1.12) saturate(.38) sepia(.22) contrast(.72)', res: .4, blur: .4, baked: false, round: .25, haze: .18 };
  const list = await fetch(index).then(r => r.ok ? r.json() : []).catch(() => []);
  const lib = world.userData.librarySlots;
  if (!list.length || !(lib || layout)) return null;
  const entries = [...list.filter(e => e.kind !== 'unsolved'), ...list.filter(e => e.kind === 'unsolved')];
  const pos = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3();
  let chosen, along, outward, centre, stand;
  if (layout) {
    const l = layout(entries, current);
    ({ along, outward, centre, stand } = l);
    chosen = l.slots.map(s => ({ s }));
  } else {
  // ---- choose the volumes to lend: the top book of each pile in the case nearest the anchor -----------
  const candidates = [];
  for (const s of lib.slots) {
    s.matrix.decompose(pos, q, sc);
    if (s.wrapped || s.w < .7 || s.h < .16 || pos.y < EYE.min || pos.y > EYE.max) continue;
    if (pos.distanceTo(ANCHOR) > REACH) continue;
    candidates.push({ s, p: pos.clone(), q: q.clone() });
  }
  if (!candidates.length) return null;
  // the case's direction: the volumes' own x axis; its outward face: their +z
  along = new THREE.Vector3(1, 0, 0).applyQuaternion(candidates[0].q).setY(0).normalize();
  outward = new THREE.Vector3(0, 0, 1).applyQuaternion(candidates[0].q).setY(0).normalize();
  // keep to one stretch of the case between its posts: the window along it that holds the most volumes
  const at = c => c.p.dot(along), SPAN = 5.2;
  let best = 0, from = 0;
  for (const c of candidates) {
    const n = candidates.filter(d => at(d) >= at(c) && at(d) <= at(c) + SPAN).length;
    if (n > best) { best = n; from = at(c); }
  }
  const inBay = candidates.filter(c => at(c) >= from && at(c) <= from + SPAN);
  // Stand in front of that stretch, and lend only volumes that can be seen from there: posts, rails and
  // other piles hide some of them. Glass does not count as a blocker.
  centre = inBay.reduce((a, c) => a.add(c.p), new THREE.Vector3()).divideScalar(inBay.length);
  stand = centre.clone().addScaledVector(outward, 9.5).add(new THREE.Vector3(0, .4, 0));
  const sight = new THREE.Raycaster();
  const blockers = [];
  world.traverse(o => { if (o.isMesh && !(o.material?.transparent)) blockers.push(o); });
  const seen = inBay.filter(c => {
    const toward = c.p.clone().sub(stand), far = toward.length();
    sight.set(stand, toward.normalize()); sight.far = far + 2;
    const hit = sight.intersectObjects(blockers, false)[0];
    return hit && hit.distance > far - c.s.d / 2 - .45;        // the first thing hit is this volume's own face
  });
  const piles = new Map();
  for (const c of seen) {
    const key = `${Math.round(c.p.dot(along) / .9)}:${Math.round(c.p.y / 3.2)}`;   // a pile on one shelf
    if (!piles.has(key)) piles.set(key, []);
    piles.get(key).push(c);
  }
  const ordered = [...piles.values()].map(p => p.sort((a, b) => b.p.y - a.p.y))
    .sort((a, b) => a[0].p.dot(along) - b[0].p.dot(along));
  chosen = [];
  // every other volume of a pile, so that no lent book lies directly on another and each shows its whole spine
  for (let depth = 0; chosen.length < list.length && depth < 9; depth += 2)
    for (const pile of ordered) if (pile[depth] && chosen.length < list.length) chosen.push(pile[depth]);
  // solved books on the upper shelves, unsolved ones below
  chosen.sort((a, b) => b.p.y - a.p.y || a.p.dot(along) - b.p.dot(along));
  }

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
    img.src = url;
    return t;
  };
  // the scan is unlit: a lent book there carries its shading in the material colour, face by face
  const surface = (map, shade = 1) => LOOK.baked
    ? new THREE.MeshBasicMaterial({ map, color: new THREE.Color(shade, shade * .98, shade * .95), toneMapped: false })
    : new THREE.MeshStandardMaterial({ map, roughness: .96, metalness: 0 });
  async function assets(e) {
    const base = e.id === 'ljs51' ? '' : e.id === 'voynich' ? 'voynich/' : `books/${e.id}/`;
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
    if (!s.upright) lib.setShown(s, false);
    const tone = new THREE.Color(e.spine?.color || s.cover).lerp(new THREE.Color(LOOK.baked ? 0xa67a50 : 0xb8ad98), .55);
    const plain = LOOK.baked ? new THREE.MeshBasicMaterial({ color: tone, toneMapped: false }) : new THREE.MeshStandardMaterial({ color: tone, roughness: .96 });
    // BoxGeometry faces: +x, -x, +y (the upper board), -y, +z (the spine, facing the glass), -z (fore-edge)
    // flat: boards on +y/-y; upright (standing on a shelf): boards on +x/-x. The spine is +z either way.
    const mats = s.upright ? [plain, plain, edgeColor, edgeColor, plain, edgeColor] : [edgeColor, edgeColor, plain, plain, plain, edgeColor];
    const mesh = new THREE.Mesh(new THREE.BoxGeometry(s.w + .02, s.h, s.d + .02), mats);
    mesh.castShadow = mesh.receiveShadow = true;
    s.matrix.decompose(mesh.position, mesh.quaternion, sc);
    mesh.userData = { entry: e, slot: s, home: mesh.position.clone(), out: 0, want: 0,
      outward: new THREE.Vector3(0, 0, 1).applyQuaternion(mesh.quaternion) };
    mesh.visible = e.id !== current;                     // the book on the table leaves a gap in its pile
    world.add(mesh); books.push(mesh);
    assets(e).then(a => {
      if (!a) return;
      const m = (url, turn, shade = 1, spine = false) => surface(load(url, turn, spine), shade);
      const page = id => `${a.base}pages/${id}.jpg`;
      // the spine photograph runs up the spine; lying flat it runs across, head to the reader's left
      const edges = m(`${a.base}stack-left.jpg`, 0, .82);
      if (s.upright) {                                   // standing: the spine photograph as it is
        mats[4] = m(page(a.spine), 0, 1, true);
        mats[1] = m(page(a.front), 0, .58); mats[0] = m(page(a.back), 0, .5);
        mats[2] = mats[3] = mats[5] = edges;
        mesh.material = mats.slice(); dirty = true;
        return;
      }
      mats[4] = m(page(a.spine), a.rtl ? -Math.PI / 2 : Math.PI / 2, 1, true);
      // upper board: the front cover, its spine edge against the spine
      mats[2] = m(page(a.front), a.rtl ? Math.PI / 2 : -Math.PI / 2, .9);
      mats[3] = m(page(a.back), a.rtl ? -Math.PI / 2 : Math.PI / 2, .6);
      mats[0] = mats[1] = mats[5] = edges;
      mesh.material = mats.slice();
      dirty = true;
    });
  });

  // ---- pointing and picking ----------------------------------------------------------------------------
  const tip = document.createElement('div');
  Object.assign(tip.style, { position: 'fixed', pointerEvents: 'none', zIndex: 20, padding: '7px 10px', maxWidth: '300px',
    borderRadius: '7px', background: 'rgba(20,17,14,.9)', border: '1px solid rgba(239,230,212,.2)', color: '#efe6d4',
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
    const t = document.createElement('div'); t.style.fontWeight = '600'; t.textContent = e.title;
    const d = document.createElement('div'); d.style.color = '#a99f8c';
    d.textContent = [e.date, e.place, e.kind === 'unsolved' ? 'unsolved' : null].filter(Boolean).join(' · ');
    const h = document.createElement('div'); h.style.color = '#d9a65a'; h.style.marginTop = '3px';
    h.textContent = 'Click to take it to the table';
    tip.append(t, d, h);
    tip.style.display = 'block';
    const r = element.getBoundingClientRect();
    tip.style.left = `${Math.min(x + 16, r.right - 310)}px`; tip.style.top = `${y + 18}px`;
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
    if (Math.hypot(e.clientX - x, e.clientY - y) < 8 && pick(e.clientX, e.clientY) === m) take(m.userData.entry.id);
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
  function viewpoint() {
    const box = new THREE.Box3();
    for (const m of books) if (m.visible) box.expandByPoint(m.userData.home);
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
    return { position: target.clone().addScaledVector(outward, distance), target };
  }
  return {
    take, viewpoint, books,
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
