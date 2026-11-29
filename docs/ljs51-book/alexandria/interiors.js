// Adapted from Alexandria Mouseion by Ethan Mollick (MIT). See LICENSE.
import { createArchitecturalTrim } from './architectural-trim.js';

/*
 * Decorative language, not an excavated interior. Coloured plaster, restrained
 * architectural mouldings and floral/geometric pebble floors have Classical
 * and early Hellenistic comparanda. None identifies a Library wall or floor.
 * Everything added here is flush to an existing surface: walking routes and
 * furniture clearances belong to the architecture, not to ornamental clutter.
 */
export function buildInteriors(ctx) {
  const { scene, materials, material, canvasTexture } = ctx;
  const wallTrim = createArchitecturalTrim(ctx);
  const TAU = Math.PI * 2;
  let seed = 73429;
  const random = () => { seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return seed / 4294967296; };
  const pigment = { chalk: '#e9d8b6', red: '#955339', blue: '#3b625e', ink: '#3e4036', gold: '#b69762' };

  function grain(c, n, count = 10000) {
    for (let i = 0; i < count; i++) {
      c.fillStyle = random() > .45 ? 'rgba(255,238,203,.065)' : 'rgba(44,37,24,.045)';
      c.fillRect(random() * n, random() * n, .5 + random() * 2, .6 + random() * 2);
    }
  }
  function fan(c, x, y, size, color) {
    c.fillStyle = color;
    for (let leaf = -3; leaf <= 3; leaf++) {
      c.save(); c.translate(x, y); c.rotate(leaf * .26);
      const h = size * (1 - Math.abs(leaf) * .06);
      c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-h * .19, -h * .3, -h * .13, -h * .85, 0, -h);
      c.bezierCurveTo(h * .15, -h * .83, h * .19, -h * .31, 0, 0); c.fill(); c.restore();
    }
    c.strokeStyle = color; c.lineWidth = size * .025;
    for (const sign of [-1, 1]) {
      c.beginPath(); c.moveTo(x, y + size * .03);
      c.bezierCurveTo(x + sign * size * .55, y + size * .34, x + sign * size * .68, y - size * .19, x + sign * size * .35, y - size * .13);
      c.bezierCurveTo(x + sign * size * .15, y - size * .09, x + sign * size * .31, y + size * .07, x + sign * size * .36, y - size * .025); c.stroke();
    }
  }
  const panel = canvasTexture(1024, (c, n) => {
    c.fillStyle = '#eee7d3'; c.fillRect(0, 0, n, n);
    c.strokeStyle = '#c6b68e'; c.lineWidth = 12; c.strokeRect(28, 28, n - 56, n - 56);
    c.strokeStyle = '#746b53'; c.lineWidth = 3; c.strokeRect(44, 44, n - 88, n - 88);
    c.strokeStyle = '#c9bea0'; c.lineWidth = 4; c.strokeRect(67, 67, n - 134, n - 134);
    // A painted central field, not a modern framed picture hung on the wall.
    c.fillStyle = '#e0d8c4'; c.fillRect(86, 86, n - 172, n - 172);
    for (const xx of [98, n - 98]) {
      c.fillStyle = '#bfb395'; c.fillRect(xx - 4, 96, 8, n - 192);
    }
    fan(c, n / 2, n * .77, n * .32, '#96977d');
    c.strokeStyle = '#aaa083'; c.lineWidth = 3;
    c.beginPath(); c.arc(n / 2, n * .41, n * .12, 0, TAU); c.stroke();
    for (let i = 0; i < 8; i++) {
      c.save(); c.translate(n / 2, n * .41); c.rotate(i * TAU / 8);
      c.fillStyle = '#aaa083'; c.beginPath(); c.ellipse(0, -n * .066, n * .023, n * .050, 0, 0, TAU); c.fill(); c.restore();
    }
    grain(c, n, 21000);
  });
  const anthemion = canvasTexture(1024, (c, n) => {
    c.fillStyle = pigment.blue; c.fillRect(0, 0, n, n);
    for (const y of [44, 94, 927, 969]) { c.fillStyle = pigment.gold; c.fillRect(0, y, n, 12); }
    // One motif per repeat preserves its shape at the long wall-band aspect.
    fan(c, n * .5, n * .69, n * .39, pigment.chalk);
    c.strokeStyle = pigment.gold; c.lineWidth = 6;
    c.beginPath(); c.moveTo(0, n * .77); c.bezierCurveTo(n * .25, n * .55, n * .30, n * .90, n * .5, n * .79);
    c.bezierCurveTo(n * .70, n * .67, n * .75, n * .65, n, n * .77); c.stroke();
    grain(c, n, 19000);
  });
  const eggBand = canvasTexture(512, (c, n) => {
    c.fillStyle = pigment.chalk; c.fillRect(0, 0, n, n);
    c.fillStyle = pigment.red; c.fillRect(0, 46, n, 20); c.fillRect(0, 447, n, 20);
    c.save(); c.scale(3, 1); c.translate(9, 0); c.scale(.9, 1);
    {
      const x = 64;
      c.strokeStyle = pigment.red; c.lineWidth = 12;
      c.beginPath(); c.moveTo(x - 63, 124); c.bezierCurveTo(x - 63, 390, x + 63, 390, x + 63, 124); c.stroke();
      c.fillStyle = pigment.gold; c.beginPath(); c.ellipse(x, 225, 33, 90, 0, 0, TAU); c.fill();
      c.fillStyle = pigment.blue; c.beginPath(); c.moveTo(x + 74, 104); c.lineTo(x + 89, 359); c.lineTo(x + 104, 104); c.fill();
    }
    c.restore();
    grain(c, n, 4500);
  });
  material('interiorPanel', '#ffffff', panel, { roughness: .98, bumpMap: panel, bumpScale: .004 });
  material('interiorAnthemion', '#ffffff', anthemion, { roughness: .98 });
  material('interiorEggBand', '#ffffff', eggBand, { roughness: .97 });

  // The small, slightly irregular stones matter at walking distance. The
  // circular floral centre and meander border are original decorative designs.
  const pebble = canvasTexture(1024, (c, n) => {
    c.fillStyle = '#a89c81'; c.fillRect(0, 0, n, n);
    const cell = n / 176;
    for (let row = 0; row < 176; row++) for (let col = 0; col < 176; col++) {
      const x = (col + .5) * cell, y = (row + .5) * cell;
      const u = x / n, v = y / n, edge = Math.min(u, v, 1 - u, 1 - v);
      const dx = u - .5, dy = v - .5, r = Math.hypot(dx, dy), a = Math.atan2(dy, dx);
      let color = '#d5c5a5';
      if (edge < .017 || edge > .092 && edge < .104) color = pigment.ink;
      else if (edge > .024 && edge < .083) {
        const along = (Math.min(u, 1 - u) < Math.min(v, 1 - v) ? v : u) * 28;
        const unit = along % 1, across = (edge - .024) / .059;
        const stroke = across < .15 || across > .83 || unit < .13 || unit > .68 && across > .32 || unit > .31 && unit < .8 && across > .32 && across < .47;
        color = stroke ? pigment.red : '#e7d5b2';
      }
      if (r > .305 && r < .319 || r > .269 && r < .281) color = pigment.ink;
      if (r > .283 && r < .302) color = pigment.red;
      if (r < .264) {
        color = '#d8c9a9';
        const petal = .069 + .183 * Math.pow(Math.max(0, Math.cos(a * 8)), .62);
        if (r > .065 && r < petal) color = Math.sin(a * 8) > 0 ? pigment.blue : '#819383';
        if (r < .052) color = pigment.red;
        if (r > .053 && r < .065) color = pigment.ink;
      }
      c.globalAlpha = .84 + random() * .16; c.fillStyle = color;
      c.beginPath(); c.ellipse(x + (random() - .5) * .8, y + (random() - .5) * .8, cell * (.35 + random() * .08), cell * (.35 + random() * .08), random() * Math.PI, 0, TAU); c.fill();
    }
    c.globalAlpha = 1;
  });
  const mosaic = materials.get('mosaic');
  mosaic.map?.dispose(); mosaic.map = pebble; mosaic.bumpMap = pebble; mosaic.bumpScale = .008; mosaic.roughness = .98;

  function wallPanel(x, z, yaw, width, height, y, color) {
    // A whole motif may move slightly within its wall field, never be sliced
    // across a window. The frame is shallow plaster attached to the wall face.
    wallTrim.panel({ id: `interior-panel:${x}:${z}`, x, z, yaw, width, height, y,
      material: 'interiorPanel', tint: color });
  }
  function crown(x, z, yaw, length, color = '#ffffff') {
    const face = { x, z, yaw, length }, id = `interior-crown:${x}:${z}:${yaw}`;
    wallTrim.boxOnWall({ ...face, id: `${id}:foot`, material: 'rust', y: 5.15, height: .06, depth: .025 });
    wallTrim.band({ ...face, id: `${id}:anthemion`, material: 'interiorAnthemion', y: 5.47, height: .55,
      motifWidth: .83, minimumMotifWidth: .55, tint: color, backingMaterial: 'blue', edgeWidth: .018 });
    wallTrim.boxOnWall({ ...face, id: `${id}:rail`, material: 'ochre', y: 5.79, height: .065, depth: .074 });
    wallTrim.band({ ...face, id: `${id}:egg`, material: 'interiorEggBand', y: 5.88, height: .20,
      motifWidth: .83 / 3, minimumMotifWidth: .19, backingMaterial: 'stone', edgeWidth: .018 });
    wallTrim.boxOnWall({ ...face, id: `${id}:cap`, material: 'stone', y: 6.025, height: .095, depth: .14 });
  }

  // Book room: painted panels between the high windows, deep green frieze
  // above them, and larger ochre fields beside the entrance.
  crown(-34.724, 0, Math.PI / 2, 25.35);
  crown(-28, -12.724, 0, 13.35);
  crown(-28, 12.724, Math.PI, 13.35);
  crown(-21.276, 0, -Math.PI / 2, 25.35);
  for (const z of [-11.3, -4, 4, 11.3]) wallPanel(-34.722, z, Math.PI / 2, z % 4 ? 1.22 : 2.02, 1.47, 4.16, '#d6bc8b');
  for (const z of [-7.6, 7.6]) wallPanel(-21.283, z, -Math.PI / 2, 3.35, 2.85, 2.78, '#b99972');
  for (const x of [-32.6, -23.4]) wallPanel(x, -12.722, 0, 1.8, 1.52, 4.17, '#c2b68f');
  for (const x of [-32.3, -27.9, -23.6]) wallPanel(x, 12.722, Math.PI, 2.32, 1.63, 4.1, '#c2b68f');
}
