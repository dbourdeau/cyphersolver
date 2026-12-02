// The site's name board: the CYPHERSOLVER wordmark of the home page (docs/home.js, style.css .wordmark), painted
// in gilt on a small dark wooden board that stands on a piece of the room's own furniture. As on the home page,
// each letter deciphers out of a run of cipher glyphs, left to right, once, with its cipher number beneath it,
// and a single gold sheen crosses it; then it stays still. It plays the first time the board comes into view,
// not before, and not at all under prefers-reduced-motion.
//
// Only for rooms that are not places of burial or prayer: it is placed in the Mogiła library, never in the
// Ẓāhirīya (the mausoleum of Baybars) or the Sultan Hasan iwan.
import * as THREE from 'three';

const LETTERS = [['C', '14'], ['Y', '61'], ['P', '37'], ['H', '22'], ['E', '05'], ['R', '48'], ['S', '53'], ['O', '30'],
  ['L', '26'], ['V', '71'], ['E', '09'], ['R', '44']];                   // the same numbers as the home page
const GLYPHS = '0123456789§¶†‡∴⊕ABDFGKMNQTXZ';
const GOLD = '#d9ac52', GOLD2 = '#f0cf86', HI = '#fff6dc';
const W = 2048, H = 560;

async function displayFont() {
  if (![...document.styleSheets].some(s => s.href?.includes('Source+Serif+4'))) {
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = 'https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,700&display=swap';
    document.head.append(link);
  }
  try {
    await Promise.race([document.fonts.load('700 200px "Source Serif 4"'), new Promise(r => setTimeout(r, 2500))]);
  } catch { /* the fallback serif will do */ }
  return document.fonts.check('700 200px "Source Serif 4"') ? '"Source Serif 4"' : 'Georgia, serif';
}

// the board's painted face: dark walnut, a gilt fillet, the letters in their present state
function paint(g, family, state, sheen) {
  const grd = g.createLinearGradient(0, 0, 0, H);
  grd.addColorStop(0, '#2b1c12'); grd.addColorStop(1, '#1d130c');
  g.fillStyle = grd; g.fillRect(0, 0, W, H);
  g.globalAlpha = .07;                                  // grain
  for (let i = 0; i < 160; i++) {
    const y = (i * 37.3) % H, w = 1 + (i % 3);
    g.fillStyle = i % 2 ? '#6b4a30' : '#0d0805'; g.fillRect(0, y, W, w);
  }
  g.globalAlpha = 1;
  g.strokeStyle = 'rgba(217,172,82,.55)'; g.lineWidth = 5; g.strokeRect(34, 34, W - 68, H - 68);
  g.strokeStyle = 'rgba(217,172,82,.28)'; g.lineWidth = 2; g.strokeRect(52, 52, W - 104, H - 104);
  const size = 230, track = .045 * size;
  g.font = `700 ${size}px ${family}`;
  g.textBaseline = 'alphabetic';
  const widths = LETTERS.map(([c]) => g.measureText(c).width);
  const total = widths.reduce((a, b) => a + b, 0) + track * (LETTERS.length - 1);
  let x = (W - total) / 2;
  const base = 318;
  for (const [i, [c, n]] of LETTERS.entries()) {
    const w = widths[i], s = state[i];
    if (s.enc) {                                        // a cipher glyph where the letter will be
      g.font = `400 ${size * .6}px system-ui, "Segoe UI", sans-serif`;
      g.fillStyle = GOLD; g.globalAlpha = .85; g.textAlign = 'center';
      g.fillText(s.glyph, x + w / 2, base - size * .2);
      g.globalAlpha = 1; g.textAlign = 'left';
      g.font = `700 ${size}px ${family}`;
    } else {
      const lg = g.createLinearGradient(x, base - size, x + w, base);
      if (sheen !== null) {                             // the one sweep of light, letter by letter
        const p = THREE.MathUtils.clamp(sheen * 1.6 - i * .07, 0, 1);
        lg.addColorStop(0, GOLD); lg.addColorStop(Math.max(.01, p * .9), GOLD2);
        lg.addColorStop(Math.min(.99, p), HI); lg.addColorStop(1, GOLD);
      } else { lg.addColorStop(0, GOLD2); lg.addColorStop(.55, GOLD); lg.addColorStop(1, '#b98b3a'); }
      g.fillStyle = s.flash ? HI : lg;
      g.fillText(c, x, base);
    }
    // the cipher number under each letter, as a clerk wrote the reading over the groups
    g.font = `600 ${Math.round(size * .17)}px system-ui, "Segoe UI", sans-serif`;
    g.fillStyle = s.enc ? GOLD2 : '#b9a27a'; g.textAlign = 'center';
    g.fillText(n, x + w / 2, base + size * .3);
    g.textAlign = 'left'; g.font = `700 ${size}px ${family}`;
    x += w + track;
  }
}

// place: { position (the middle of the board's foot), outward (the way it faces), lean (radians back) }
export async function addWordmarkSign(scene, { position, outward, width = 3.8, lean = .1, baked = true, camera, anisotropy = 4 }) {
  const family = await displayFont();
  const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H;
  const g = canvas.getContext('2d');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const state = LETTERS.map(() => ({ enc: !still, glyph: GLYPHS[0], flash: false }));
  paint(g, family, state, null);
  const map = new THREE.CanvasTexture(canvas);
  map.colorSpace = THREE.SRGBColorSpace; map.anisotropy = anisotropy;
  const height = width * H / W, depth = .07;
  const mat = (m) => baked ? new THREE.MeshBasicMaterial({ ...m, toneMapped: false }) : new THREE.MeshStandardMaterial({ roughness: .55, ...m });
  const wood = mat({ color: baked ? 0x2a1a10 : 0x3a2618 });
  const face = mat({ map, color: baked ? 0xe6dccb : 0xffffff });
  const board = new THREE.Mesh(new THREE.BoxGeometry(width, height, depth), [wood, wood, wood, wood, face, wood]);
  const frame = new THREE.Group();
  const moulding = mat({ color: baked ? 0x3d2716 : 0x4a3020 });
  for (const [w, h, x, y] of [[width + .08, .05, 0, height / 2], [width + .08, .05, 0, -height / 2], [.05, height, -width / 2, 0], [.05, height, width / 2, 0]]) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, depth + .03), moulding);
    m.position.set(x, y, .005); frame.add(m);
  }
  const sign = new THREE.Group();
  board.position.y = height / 2 + .025; frame.position.y = board.position.y;
  sign.add(board, frame);
  sign.position.copy(position);
  sign.rotation.order = 'YXZ';
  sign.rotation.y = Math.atan2(outward.x, outward.z);
  sign.rotation.x = -lean;                              // its top against the wall behind
  sign.name = 'Cyphersolver name board';
  scene.add(sign);

  // ---- the decipherment, once, when the board first comes into view ------------------------------------
  let started = null, done = still, sheenFrom = null, lastPaint = 0;
  const frustum = new THREE.Frustum(), m4 = new THREE.Matrix4(), centre = new THREE.Vector3();
  const timing = LETTERS.map((_, i) => ({ start: 300 + i * 90, end: 300 + i * 90 + 380 + ((i * 53) % 260) }));
  const END = Math.max(...timing.map(t => t.end));
  return {
    object: sign,
    update(now) {
      if (done) return false;
      if (started === null) {
        m4.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse); frustum.setFromProjectionMatrix(m4);
        sign.getWorldPosition(centre); centre.y += height / 2;
        if (!frustum.containsPoint(centre) || camera.position.distanceTo(centre) > 45) return false;
        started = now;
      }
      const t = now - started;
      if (now - lastPaint < 55 && t < END + 1300) return false;
      lastPaint = now;
      for (const [i, s] of state.entries()) {
        const { start, end } = timing[i];
        s.flash = false;
        if (t < end) { s.enc = true; s.glyph = GLYPHS[Math.random() * GLYPHS.length | 0]; }
        else if (s.enc) { s.enc = false; s.flash = true; }
        if (t < start) s.glyph = GLYPHS[(i * 7) % GLYPHS.length];
      }
      let sheen = null;
      if (t >= END) { sheenFrom ??= now; sheen = Math.min(1, (now - sheenFrom) / 1200); }
      paint(g, family, state, sheen === 1 ? null : sheen);
      map.needsUpdate = true;
      if (sheen === 1) done = true;
      return true;
    },
  };
}
