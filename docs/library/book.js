// The Library (docs/library/): page-turnable 3D books in reconstructed reading rooms. The built-in book is Ibn al-Durayhim’s
// Cipher Casebook (Penn LJS 51), modelled from the OPenn photographs; ?book= opens the others (MS 408, the stacks, write-ups).
// An Arabic codex: the front cover has its spine on the right, unread leaves lie on the
// left, and each leaf turns from left to right.
//
// The binding is modelled, not measured. The spine is a strip whose length is the thickness
// of the book. Closed, it stands upright beside the text block; opened, it lies flat on the
// table under the gutter. Every leaf is sewn to the spine at its own place along the strip,
// so in an open book the leaves come out of the gutter and curve up to the top of their pile.
// The boards hinge on the two ends of the strip.
import * as THREE from 'three';
import {createFlyControls} from './fly-controls.js';
import { OrbitControls } from 'three/addons/OrbitControls.js';
import { addReadingTable } from './reading-table.js';

const params = new URLSearchParams(location.search);
const EMBED = params.has('embed');
const DESK = EMBED && params.has('desk');
const SULTANHASAN = !DESK && params.get('room') === 'sultanhasan';
const MOGILA = !DESK && (params.get('room') === 'mogila' || SULTANHASAN);   // a second glb room reuses every Mogila code path
// ?book=voynich reads Beinecke MS 408 instead of Penn LJS 51. It is a left-to-right codex, so the whole
// model is mirrored (the pages that LJS 51 turns from left to right turn from right to left) and scaled to
// its real size against the 18 cm LJS 51 unit.
// ?book=<id> reads another book from the shelf: voynich/ or books/<id>/ (books/index.json lists them).
const BOOK = /^[a-z0-9_-]{1,64}$/.test(params.get('book') || '') ? params.get('book') : 'ljs51';
const EXT = BOOK !== 'ljs51';                     // a book described by a config.json, not the built-in LJS 51
const VOY = BOOK === 'voynich';
// ?book=w-<slug>: a write-up from the closed stacks, bound in the browser from its own page (genbook.js)
const GEN = /^w-/.test(BOOK);
const BASE = GEN ? 'gen:' : !EXT ? '' : VOY ? (params.get('data') || 'voynich/') : `books/${BOOK}/`;
// Start independent requests together. Reuse the shelf list for the chooser below.
const useStage = (!EMBED || MOGILA) && !DESK;
const bookFirst = !EMBED && !MOGILA && params.get('view') === 'book' && params.get('intro') !== '1';
const hashOpening = new URLSearchParams(location.hash.slice(1)).get('o');
const initialOpening = bookFirst && /^[0-9]+$/.test(hashOpening) ? hashOpening : params.get('open');
function openingFor(count) {
  return Math.max(0, Math.min(count, parseInt(initialOpening ?? (MOGILA && !EXT ? '66' : '0'), 10) || 0));
}
const firstScans = new Map();
async function loadPages() {
  const list = await fetch(BASE + 'pages.json').then(r => r.json());
  if (bookFirst && (!EXT || VOY)) {
    const c = openingFor(VOY ? list.length - 1 : (list.length - 1) / 2);
    // Start the visible scans while the outlines are still downloading.
    const faces = VOY ? [list[c - 1]?.back, list[c]?.front] : [list[2*c - 1], list[2*c]];
    for (const face of faces) if (face?.id && face !== list.at(-1)) {
      const img = new Image();
      img.crossOrigin = 'anonymous';
      img.fetchPriority = 'high';
      const path = BASE + 'pages/' + face.id + '.jpg';
      img.src = path;
      firstScans.set(path, img);
      img.decode().catch(() => firstScans.delete(path));
    }
  }
  return list;
}
const shelfList = !EMBED || MOGILA || EXT ? fetch('books/index.json').then(r => r.ok ? r.json() : []).catch(() => []) : Promise.resolve([]);
const [gen, fileConfig, filePages, meshes, FINISH, atmosphere, stage, soundMod, library, shelfEntry] = await Promise.all([
  GEN && import('./genbook.js').then(m => m.makeGenBook(BOOK)),
  !GEN && EXT && fetch(BASE + 'config.json').then(r => r.json()),
  !GEN && loadPages(),
  !GEN && loadCutMeshes(),
  !DESK ? import('./materials.js') : null,
  useStage && !bookFirst && import('./atmosphere.js'),
  useStage ? import('./stage.js') : null,
  useStage ? import('./sound.js') : null,
  !EMBED && !MOGILA && !bookFirst && import('./library.js'),
  EXT && !GEN && !VOY ? shelfList.then(list => list.find(b => b.id === BOOK)) : null,
]);
const config = GEN ? gen.config : fileConfig;
const LTR = EXT && (config.direction ?? 'ltr') !== 'rtl';   // read left to right: the model is mirrored
// A dispatch is laid on the table as a folded letter (letter.js), not as a bound book: the shelf lists say which
// (books/index.json and books/writeups.json carry form 'letter' and the docket, from the target's profile).
// ?form=book shows it bound; ?form=letter folds any book from the shelf.
const formEntry = GEN ? gen.entry : shelfEntry;
const LETTER = EXT && !VOY && params.get('form') !== 'book' && (params.get('form') === 'letter' || formEntry?.form === 'letter');
const letterMod = LETTER ? await import('./letter.js') : null;
const S = EXT ? config.dims.heightMm / 180 : 1;
// The model is built for a right-to-left codex. A left-to-right one is that model mirrored in x: every
// x written to a mesh is multiplied by MX, and faces are drawn on the other side. (A negative scale on the
// group would do the same, but it breaks the shadow pass.)
const MX = LTR ? -1 : 1;
if (EMBED) document.body.classList.add('embed');
if (DESK) document.body.classList.add('reading-desk');
if (MOGILA) {
  document.body.classList.add('mogila');
  document.getElementById('gothicViewport').hidden = false;
}
const pages = GEN ? gen.pages : filePages;   // LJS 51: 225 images, the last is the spine
// Undo compress_reader_meshes in the site build. Fall back to the original
// binary on older browsers or when the compressed asset is unavailable.
async function meshBytes() {
  if ((!EXT || (VOY && !params.has('data'))) && typeof DecompressionStream === 'function') {
    try {
      const r = await fetch(BASE + 'leaf-meshes.delta.gz');
      if (r.ok) {
        const stream = r.body.pipeThrough(new DecompressionStream('gzip'));
        return { bin: await new Response(stream).arrayBuffer(), delta: true };
      }
    } catch { /* use the uncompressed file */ }
  }
  const r = await fetch(BASE + 'leaf-meshes.bin');
  if (!r.ok) throw new Error('missing outlines');
  return { bin: await r.arrayBuffer(), delta: false };
}
async function loadCutMeshes() {
  try {
    const [meta, { bin, delta }] = await Promise.all([fetch(BASE + 'leaf-meshes.meta.json').then(r => r.ok ? r.json() : Promise.reject()), meshBytes()]);
    if (bin.byteLength !== (meta.v * 4 + meta.i) * 2) throw new Error('size');
    const V = new Uint16Array(bin, 0, meta.v * 4), I = new Uint16Array(bin, meta.v * 8, meta.i), out = {};
    if (delta) {
      const fields = V.slice();
      let n = 0;
      for (let k = 0; k < 4; k++) {
        let prev = 0;
        for (let j = k; j < V.length; j += 4) V[j] = prev = (prev + fields[n++]) & 65535;
      }
      for (let j = 1; j < I.length; j++) I[j] += I[j - 1];
    }
    let v = 0, i = 0;
    for (const [id, nv, ni, rest] of meta.leaves) {
      out[id] = { packed: V.subarray(v, v + nv * 4), indices: I.subarray(i, i + ni), ...rest };
      v += nv * 4;
      i += ni;
    }
    return out;
  } catch { return (await fetch(BASE + 'leaf-meshes.json')).json(); }
}
const cutMeshes = GEN ? gen.cutMeshes : meshes;
const leaves = [];
let spineImg;
if (EXT) {                                                 // one object per leaf, plus the spine photograph
  for (const entry of pages) {
    if (entry.spine) spineImg = entry.spine;
    else leaves.push({ front: entry.front, back: entry.back, fold: entry.fold || null });
  }
} else {
  spineImg = pages.pop();
  for (let k = 0; k < pages.length / 2; k++) leaves.push({ front: pages[2*k], back: pages[2*k+1] });
}
const N = leaves.length;                                   // LJS 51: 112 leaves; 0 and N-1 are the boards

// ---- dimensions (text-block height = 1) -------------------------------------------------
const H = 1;
const W = EXT ? config.dims.leafAspect : 124/180;   // Penn's catalogue dimensions, in units of leaf height
const BOARD_H = EXT ? config.dims.coverToLeafHeight : H;   // the bound volume is 180 x 135 mm
const BT = EXT ? config.dims.boardThickness : .020;   // approximate board thickness from the end view at 9.95 s
const PAGES_T = EXT ? config.dims.pagesThickness : .108;   // thickness of the paper leaves together
const D = PAGES_T / (N - 2);
const NU = 48;                     // segments across a leaf
// Which faces' photographs are flipped before they are drawn. LJS 51's versos are photographed with the
// spine on the right, so only they need it. MS 408's photographs all have the spine on the left, and the
// model is mirrored, so every leaf photograph is flipped back.
const FLIP_FRONT = LTR, FLIP_BACK = true;
const FLIP_BOARD_FRONT = false, FLIP_BOARD_BACK = false;   // the boards are placed mirrored, not drawn mirrored
const WB = EXT ? W * config.dims.coverToLeafWidth : 135/180;   // board width
const isBoard = i => i === 0 || i === N - 1;
const th = leaves.map((_, i) => isBoard(i) ? BT : D);
const pre = [0]; for (let i = 0; i < N; i++) pre.push(pre[i] + th[i]);   // pre[i] = sum th[0..i-1]
const TOTAL = pre[N];
const hL = i => TOTAL - pre[i];    // top of leaf i in the left-hand pile
const hR = i => pre[i + 1];        // top of leaf i in the right-hand pile
const sewing = th.map((width,i) => (pre[i]+width/2)/TOTAL);
// Penn's collation. Folded sheets in each gathering share a sewing station.
// The degree of bunching is inferred; the endleaves keep their own positions.
let gatheringStart = 3;
for (const count of EXT ? [] : [2,10,8,8,10,4,6,10,10,10,10,10,8]) {
  const centre = (pre[gatheringStart]+pre[gatheringStart+count])/(2*TOTAL);
  for (let i=gatheringStart;i<gatheringStart+count;i++) sewing[i] += .42*(centre-sewing[i]);
  gatheringStart += count;
}
const uOf = i => sewing[i];   // where leaf i is sewn along the spine (0 = front board)

// ---- renderer ------------------------------------------------------------------------------
const host = MOGILA ? document.getElementById('gothicViewport')
  : document.getElementById('book3d') || document.body;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: params.has('dbg') });
// Supersampling: on a desktop the scene is drawn at up to 1.6 times the screen's own pixel density and scaled
// down, which sharpens spine lettering, page text and fine scan detail. If frames get slow the scale steps back
// towards 1 (see the frame loop). ?quality=low turns it off; ?quality=high forces it on any device.
const QUALITY = params.get('quality');
const DESKTOP = matchMedia('(pointer:fine)').matches && !/Mobi|Android/i.test(navigator.userAgent);
let renderScale = QUALITY === 'low' ? 1 : (DESKTOP || QUALITY === 'high') ? 1.6 : 1;
const pixelRatio = () => Math.max(Math.min(devicePixelRatio, 2), Math.min(devicePixelRatio * renderScale, 2.5));
renderer.setPixelRatio(pixelRatio());
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.shadowMap.autoUpdate = !EMBED && !bookFirst;
let redraw = true;
const tickers = [];   // things in the room that animate on their own for a while (each returns true while it moves)
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;
host.prepend(renderer.domElement);
const maxAniso = renderer.capabilities.getMaxAnisotropy();
const size = () => ({ w: host.clientWidth || innerWidth, h: host.clientHeight || innerHeight });

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x14110e);
scene.fog = MOGILA ? null : EMBED ? new THREE.Fog(0x14110e, 4.5, 10) : new THREE.Fog(0x665e57, 58, 90);
const camera = new THREE.PerspectiveCamera(32, 1, 0.05, EMBED && !MOGILA ? 30 : SULTANHASAN ? 2500 : 115);
const HOME = { pos: new THREE.Vector3(0, 2.5, 1.75), target: new THREE.Vector3(0, 0, 0.06) };
const HOME_TARGET = HOME.target.clone().multiplyScalar(S);   // the model, not the room, is scaled

const sky = new THREE.HemisphereLight(0xfff4e0, 0x2a2018, EMBED ? 0.85 : 1.2);
scene.add(sky);
const sun = new THREE.DirectionalLight(0xfff1dc, 2.2);
sun.position.set(-1.2, 3.2, 1.6);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -1.7 * S, right: 1.7 * S, top: 1.7 * S, bottom: -1.7 * S, near: 0.5, far: 8 + 4 * S });
sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.01;
scene.add(sun);
const fill = new THREE.DirectionalLight(0xd8e4ff, 0.35); fill.position.set(2, 1.5, -1); scene.add(fill);

// Combine light reflected by the glass with the books seen through it in
// linear radiance. Tone mapping a bright window before blending the pane
// clips its highlight and makes even sunlit glass look uniformly gray.
let roomBuffer, displayScene, displayCamera;
let roomReady = Promise.resolve(), requestRoom;
let roomBuilding = false, deskOnly = bookFirst;
const roomOffset = new THREE.Vector3();
// The room's air and lens (atmosphere.js): shade, sunlight through the windows, glow, depth of field, grain. It
// draws the scene into its own half-float buffer, so the glass's linear blending below is kept.
let atmos = atmosphere ? atmosphere.createAtmosphere({ renderer, scene, camera }) : null;
if (atmos && MOGILA) atmos.set('bakedTone', 1);   // the photographed scan keeps the light it was photographed in
if (!bookFirst && !atmos && !EMBED && !MOGILA && renderer.extensions.has('EXT_color_buffer_float')) {
  const gl = renderer.getContext();
  const samples = gl.getInternalformatParameter(gl.RENDERBUFFER, gl.RGBA16F, gl.SAMPLES);
  roomBuffer = new THREE.WebGLRenderTarget(1, 1, {
    type: THREE.HalfFloatType,
    samples: Array.from(samples).filter(n => n <= 4)[0] || 0,
    minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter
  });
  displayScene = new THREE.Scene();
  displayCamera = new THREE.Camera();
  const triangle = new THREE.BufferGeometry();
  triangle.setAttribute('position', new THREE.Float32BufferAttribute([-1,-1,0, 3,-1,0, -1,3,0], 3));
  const display = new THREE.ShaderMaterial({
    depthTest: false, depthWrite: false,
    uniforms: { radiance: { value: roomBuffer.texture } },
    vertexShader: `varying vec2 screenUV;
      void main(){screenUV=position.xy*.5+.5;gl_Position=vec4(position,1.);}`,
    fragmentShader: `uniform sampler2D radiance; varying vec2 screenUV;
      void main(){
        gl_FragColor=texture2D(radiance,screenUV);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`
  });
  const screen = new THREE.Mesh(triangle, display);
  screen.frustumCulled = false;
  displayScene.add(screen);
}

if (MOGILA) {
  const status = document.getElementById('room-load-status');
  status.hidden = false;
  if (SULTANHASAN) status.textContent = 'Loading the Sultan Hasan complex…';
  const setting = document.getElementById('setting');
  setting.querySelector('.setting-title').textContent = SULTANHASAN ? 'Cairo · Sultan Hasan complex (Coste plates, 1818–26)' : 'Kraków · Gothic Library at Mogiła Abbey';
  setting.querySelector('#archive').hidden = true;
  const note = setting.querySelector('#settingNote');
  if (note) {
    if (SULTANHASAN) note.textContent = 'A place of prayer and burial: the table stands in the qibla iwan of the mosque-madrasa of Sultan Hasan, before the door of the mausoleum built for him. It is lit for the hour of your visit, by the sun over Cairo or, at night, the hanging lamps (add ?hour=0-24 to the address for another hour).';
    else note.hidden = true;
  }
  // the room guide: where this room's books are
  const guide = setting.querySelector('#roomGuide');
  if (guide) guide.textContent = SULTANHASAN
    ? 'This room has no bookcase, and none has been added: the lent books lie on the second table, to the left of yours, and the rest are in the Catalogue.'
    : 'Lent books fill three rows of the low case to the right of the table; the newest lie on the red cabinet under the window. Use the Shelf button to stand in front of them, or the Catalogue to find one.';
  const credit = document.getElementById('roomCredit');
  if (credit) {
    credit.innerHTML = SULTANHASAN
      ? 'The mosque-madrasa-mausoleum of Sultan Hasan, Cairo (1356&ndash;63), built for this project from Pascal Coste&rsquo;s measured plates (1818&ndash;26) and a 1908 plan, both public domain in MIT Dome. Heights are read from the plates; the portal, windows, tomb and minarets are partly approximated, and no library is reconstructed. Sources and limits are in the <code>sultanhasan</code> folder of the repository.'
      : 'Historic library interior in Krak&oacute;w, Poland. 3D model by Pawe&#322; Szelest for Virtual Museums of Ma&#322;opolska, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a> (<a href="https://sketchfab.com/3d-models/gothic-library-abf15eb87b85435d9ace290b84d8d856" target="_blank" rel="noopener">on Sketchfab</a>). The scan was adapted for the web with the manuscripts, and with a table and chairs photo-scanned by <a href="https://polyhaven.com" target="_blank" rel="noopener">Poly Haven</a> (CC0).';
    credit.hidden = false;
  }
  roomReady = (SULTANHASAN ? import('./sultanhasan/scene.js').then(({ furnishSultanHasan }) => furnishSultanHasan(scene, maxAniso))
    : import('./mogila/scene.js').then(({ furnishMogila }) =>
    furnishMogila(scene, maxAniso, { renderer, hd: QUALITY !== 'low' && (DESKTOP || QUALITY === 'high'),
      onSharper: () => { redraw = true; renderer.shadowMap.needsUpdate = true; } }))).then(() => {
    status.hidden = true;
    redraw = true;
  }).catch(error => {
    status.textContent = `${SULTANHASAN ? 'The Sultan Hasan complex' : 'The Gothic library'} could not load. The book is still available.`;
    console.error(error);
  });
} else if (bookFirst) {
  // Match the Damascus desk without building the room or capturing its reflections.
  const wood = new THREE.MeshStandardMaterial({ color: 0x62412a, roughness: .66 });
  const desk = addReadingTable(scene, wood, { width: 10.6, depth: 4.8, floor: -4.15 });
  new THREE.TextureLoader().load('zahiriyya/walnut.jpg', map => {
    if (!desk.parent) { map.dispose(); return; }
    map.colorSpace = THREE.SRGBColorSpace;
    map.anisotropy = maxAniso;
    wood.color.set(0xffffff);
    wood.map = map; wood.needsUpdate = true; redraw = true;
  });
  // Resolve once, even if several controls ask for the room while it loads.
  roomReady = new Promise(resolve => { requestRoom = resolve; }).then(async () => {
    const [room, air] = await Promise.all([import('./library.js'), import('./atmosphere.js')]);
    roomOffset.copy(room.libraryOffset);
    atmos = air.createAtmosphere({ renderer, scene, camera });
    atmos?.resize(renderer.domElement.width, renderer.domElement.height, renderScale);
    renderer.shadowMap.autoUpdate = true;
    roomBuilding = true;
    const ready = room.furnishLibrary(scene, renderer, maxAniso);
    desk.removeFromParent();
    desk.children.forEach(part => part.geometry.dispose());
    wood.map?.dispose(); wood.dispose();
    return ready;
  }).finally(() => { roomBuilding = false; deskOnly = false; redraw = true; });
} else if (DESK) {
  addReadingTable(scene, new THREE.MeshStandardMaterial({ color: 0x62412a, roughness: .88 }));
} else if (EMBED) {
  const table = new THREE.Mesh(new THREE.CircleGeometry(6, 64),
    new THREE.MeshStandardMaterial({ color: 0x2b2119, roughness: 0.92 }));
  table.rotation.x = -Math.PI / 2; table.position.y = -0.0005; table.receiveShadow = true;
  scene.add(table);
} else {
  const { furnishLibrary, libraryOffset } = library;
  roomOffset.copy(libraryOffset);
  roomReady = furnishLibrary(scene, renderer, maxAniso);
}
// Coming in and going out (stage.js): the first visit to a room this session flies in to the table out of the dark;
// the panels step back while the reader is still; leaving goes down into the dark.
const introPlan = stage?.planIntro({ room: SULTANHASAN ? 'sultanhasan' : MOGILA ? 'mogila' : 'zahiriyya' });
let introPending = !!introPlan;   // the flight in is still to come or under way
if (stage) { stage.quietUI(); stage.fadeLinks(); }
// the room's sound (sound.js): its air, what comes in from outside, footsteps, pages; the Sound button and N
soundMod?.sound.setRoom(SULTANHASAN ? 'sultanhasan' : MOGILA ? 'mogila' : 'zahiriyya');
{
  const b = document.getElementById('soundBtn');
  if (b && soundMod) {
    const show = () => b.setAttribute('aria-pressed', String(soundMod.sound.on));
    b.hidden = false; show();
    b.onclick = () => { soundMod.sound.toggle(); show(); };
    addEventListener('keydown', e => { if (e.key.toLowerCase() === 'n' && !e.ctrlKey && !e.metaKey && !e.altKey && !/input|textarea|select/i.test(e.target.tagName) && !e.target.isContentEditable) { soundMod.sound.toggle(); show(); } });
  }
}
const root = new THREE.Group(); scene.add(root);
root.scale.setScalar(S);
const book = new THREE.Group(); root.add(book);

// ---- textures ---------------------------------------------------------------------------------
const loader = new THREE.TextureLoader();
if (GEN) {                       // a page of a book bound in the browser is drawn when it is first asked for
  const plain = loader.load.bind(loader);
  loader.load = (path, onLoad, onProgress, onError) => {
    if (!String(path).startsWith('gen:')) return plain(path, onLoad, onProgress, onError);
    const texture = new THREE.Texture();
    gen.render(path).then(url => plain(url, t => { texture.image = t.image; texture.needsUpdate = true; onLoad?.(texture); }, undefined, onError))
      .catch(error => onError?.(error));
    return texture;
  };
}
const texCache = new Map();
let pageLoads = 0;
let loading = document.getElementById('loading');
function paperTexture(channel, color) {
  const t = new THREE.DataTexture(new Uint8Array([...color, 255]), 1, 1);
  t.colorSpace = THREE.SRGBColorSpace;
  t.channel = channel;
  t.needsUpdate = true;
  return t;
}
const paperMaps = [0, 1, 2].map(channel => paperTexture(channel, [220, 198, 158]));
const boardMap = paperTexture(0, [112, 82, 56]);
const edgeMap = paperTexture(0, [155, 133, 104]);
function queueTexture(path, mat, { leaf = null, channel = 0, mirror = false,
    wrap = THREE.ClampToEdgeWrapping, fallback = paperMaps[channel] } = {}) {
  mat.map = fallback;
  mat.needsUpdate = true;
  texCache.set(mat, { path, mat, leaf, channel, mirror, wrap, state: 'queued' });
}
function dropTexture(mat) {
  texCache.get(mat)?.texture?.dispose();
  texCache.delete(mat);
  mat.map = null;
}
function texturePriority(entry) {
  const L = entry.leaf;
  if (L) {
    const facing = L.t === 0 ? L.frontMat : L.backMat;
    const closedCover = L.board && (current === 0 && L.i === 0 || current === N && L.i === N - 1);
    if (moving(L) || (entry.mat === facing && (L.exposed || closedCover))) return 0;
  }
  if (!L) return 2;
  const distance = Math.abs(L.i - current);
  const ahead = turnDirection && (turnDirection > 0 ? L.i >= current : L.i < current);
  return 3 + (ahead ? distance / 2 : distance);
}
// The loading veil lifts once a page facing the reader has its picture and the shaders are compiled (see the
// foot of this file), so the first thing seen is the drawn book.
let pageShown = false;
function liftVeil() {
  if (!pageShown || !shadersReady || !loading) return;
  const overlay = loading;
  overlay.style.opacity = 0;
  setTimeout(() => overlay.remove(), 600);
  loading = null;
  window.__libraryTableReady = true; document.dispatchEvent(new Event('library-table-ready'));   // the shelf may load now
}
function serviceTextures() {
  const pending = [...texCache.values()]
    .filter(entry => entry.state === 'queued' || entry.state === 'decoded');
  pending.sort((a, b) => texturePriority(a) - texturePriority(b));
  const turning = leaves.some(moving);
  let uploads = 0;
  for (const entry of pending) {
    // Don't spend the first frames uploading pile edges or hidden pages.
    if (bookFirst && !LETTER && !pageShown && texturePriority(entry) !== 0) continue;
    if (entry.state === 'queued' && firstScans.has(entry.path)) {
      const img = firstScans.get(entry.path);
      if (!img.complete) continue;
      firstScans.delete(entry.path);
      if (img.naturalWidth) {
        const t = new THREE.Texture(img);
        prepareTexture(entry, t);
        t.needsUpdate = true;
        entry.state = 'decoded';
      }
    }
    if (entry.state === 'decoded' && uploads < 2 &&
        (!turning || texturePriority(entry) <= 5)) {
      renderer.initTexture(entry.texture);
      entry.mat.map = entry.texture;
      entry.state = 'ready';
      redraw = true;
      uploads++;
      if (entry.leaf && texturePriority(entry) === 0) { pageShown = true; liftVeil(); }
    } else if (entry.state === 'queued' && pageLoads < 4) {
      entry.state = 'loading';
      pageLoads++;
      const finish = state => {
        pageLoads--;
        if (texCache.get(entry.mat) === entry) entry.state = state;
      };
      const t = loader.load(entry.path, async texture => {
        try {
          await texture.image.decode();
          finish('decoded');
        } catch {
          finish('failed');
        }
      }, undefined, () => finish('failed'));
      prepareTexture(entry, t);
    }
  }
}
function prepareTexture(entry, t) {
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = maxAniso;
  t.channel = entry.channel;
  t.wrapS = entry.wrap;
  if (entry.mirror) { t.repeat.x = -1; t.offset.x = 1; }
  entry.texture = t;
}
// Load new master crops after settling, and keep loaded ones on exposed or turning leaves.
const details = new Map();
let detailView = 'off', detailTarget = 'off', detailSince = 0;
function updateDetails(now) {
  const distance = camera.position.distanceTo(controls.target);
  const close = distance < 1.9 ||
    renderer.domElement.height / (2*Math.tan(camera.fov*Math.PI/360)*distance) > 1080;
  const key = close && !leaves.some(moving) ? current : 'off';
  for (const [id, entry] of details) {
    const { leaf, mat, base, texture } = entry;
    if (close && (leaf.exposed || moving(leaf)) && (key !== 'off' || mat.map === texture)) continue;
    if (mat.map === texture) {
      mat.map = base;
      redraw = true;
    }
    texture.dispose();
    details.delete(id);
  }
  if (key !== detailTarget) {
    detailTarget = key;
    detailSince = now;
    detailView = 'off';
  }
  if (key === detailView || now - detailSince < 180) return;
  const faces = [[leaves[current], false], [leaves[current - 1], true]]
    .filter(([L]) => L && (EXT ? !L.board : L.i >= 3 && L.i <= 108))
    .map(([L, back]) => ({
      leaf: L,
      id: (back ? L.back : L.front).id,
      mat: back ? L.backMat : L.frontMat,
    }));
  if (faces.some(({ mat }) => ['queued', 'loading', 'decoded'].includes(texCache.get(mat)?.state))) return;
  detailView = key;
  for (const { id, leaf, mat } of faces) {
    if (details.has(id) || texCache.get(mat)?.state !== 'ready') continue;
    const entry = { leaf, mat, base: mat.map };
    const texture = loader.load(`${BASE}detail/${id}.jpg`, async () => {
      try { await texture.image.decode(); } catch { return; }
      if (details.get(id) === entry && entry.mat.map === entry.base) {
        entry.mat.map = texture;
        redraw = true;
      }
    }, undefined, () => { if (details.get(id) === entry) { details.delete(id); texture.dispose(); } });
    texture.colorSpace = entry.base.colorSpace;
    texture.anisotropy = maxAniso; texture.channel = entry.base.channel;
    texture.wrapS = entry.base.wrapS; texture.repeat.copy(entry.base.repeat); texture.offset.copy(entry.base.offset);
    entry.texture = texture; details.set(id,entry);
  }
}

// U follows physical leaf depth on every wall and rim, including during turns.
function stackMaterial(right) {
  const mat = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, toneMapped: false });
  queueTexture(`${BASE}stack-${right ? 'right' : 'left'}.jpg`, mat, { mirror: right, fallback: edgeMap });
  return mat;
}
const stackMats = [stackMaterial(false),stackMaterial(true)];
const boardEdgeMat = new THREE.MeshStandardMaterial({ color: 0x4a3426, roughness: 0.8 });
FINISH?.leatherFinish(boardEdgeMat, { half: [WB / 2, BT * .48, BOARD_H / 2], scale: 150, wear: .6 });

// ---- the spine ------------------------------------------------------------------------------------
// f: share of the book's thickness lying on the right (moving leaves count in part).
// open: 0 while the book is closed, 1 once it is opened past the boards.
const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const SP = { f: 0, open: 0, right: false };
function updateSpineState() {
  let s = 0; for (const L of leaves) s += th[L.i] * L.t;
  SP.f = s / TOTAL;
  SP.right = SP.f > 0.5;
  // fully flat by the time a board has turned (a board is BT / TOTAL = 8.9% of the thickness), so a
  // leaf laid on the opened board never meets a board still tilted up at the hinge
  SP.open = smooth(0, 0.8 * BT / TOTAL, Math.min(SP.f, 1 - SP.f));
}
const BULGE = 0.022;
// outer surface of the spine at u (0 = front-board end, 1 = back-board end)
function spinePoint(u, out = { x: 0, y: 0 }) {
  const w = Math.sin(Math.PI * u), o = SP.open;
  const cx = SP.right ? -BULGE * w : BULGE * w;
  const cy = SP.right ? TOTAL * u : TOTAL * (1 - u);
  const fx = (SP.f - u) * TOTAL, fy = 0;
  out.x = cx + (fx - cx) * o; out.y = cy + (fy - cy) * o;
  return out;
}
// where leaf i leaves the spine: one board thickness inside the outer surface
function attach(i, out = { x: 0, y: 0 }) {
  spinePoint(uOf(i), out);
  const o = SP.open, ix = (SP.right ? 1 : -1) * (1 - o), iy = o, n = Math.hypot(ix, iy) || 1;
  out.x += ix / n * BT * 0.9; out.y += iy / n * BT * 0.9;
  return out;
}

// ---- how a leaf lies -----------------------------------------------------------------------------
// A leaf is a strip of length W, its direction phi(s) at distance s from the spine.
// At rest on a pile it climbs (or drops) from where it is sewn to the top of the pile over a
// gutter length G, then lies flat: phi = PI - a*(1 - s/G)^2 on the left, a*(1 - s/G)^2 on the right.
const climbCache = new Map();
function climb(delta) {
  const key = Math.round(delta * 1e5);
  if (climbCache.has(key)) return climbCache.get(key);
  const G = Math.min(0.46, Math.max(0.05, Math.abs(delta) * 2.6));
  const rise = a => { let r = 0; for (let k = 0; k < 24; k++) { const u = (k + 0.5) / 24; r += Math.sin(a * (1 - u) * (1 - u)); } return r / 24 * G; };
  let lo = -1.45, hi = 1.45;
  for (let it = 0; it < 26; it++) { const m = (lo + hi) / 2; rise(m) < delta ? lo = m : hi = m; }
  const r = { a: (lo + hi) / 2, G };
  if (climbCache.size > 20000) climbCache.clear();
  climbCache.set(key, r); return r;
}
const P0 = { x: 0, y: 0 };
// fills xs/ys (NU+1 points) for leaf i at turn t; k bends the free edge (+: towards the left pile)
function leafProfile(i, t, k, xs, ys, drop = 0, calibrated = true) {
  const a0 = attach(i, P0), x0 = a0.x, y0 = a0.y;
  const cl = climb(hL(i) - drop - y0), cr = climb(hR(i) - drop - y0);
  const ds = W / NU;
  let x = x0, y = y0; xs[0] = x; ys[0] = y;
  for (let j = 1; j <= NU; j++) {
    const s = (j - 0.5) * ds, sn = s / W;
    const wl = Math.max(0, 1 - s / cl.G) ** 2, wr = Math.max(0, 1 - s / cr.G) ** 2;
    const phi = Math.PI * (1 - t) + k * sn * sn - (1 - t) * cl.a * wl + t * cr.a * wr;
    x += Math.cos(phi) * ds; y += Math.sin(phi) * ds;
    xs[j] = x; ys[j] = y;
  }
  if (calibrated) {
    const correction = (1-t)*fanFit[0]*((N-2-i)/(N-3)) + t*fanFit[1]*((i-1)/(N-3));
    for (let j=1;j<=NU;j++) xs[j] += correction*smooth(0,1,j/NU);
  }
}

const fanFit = [0,0];
// At mid-height the exposed stacks occupy these fractions of a leaf width
// in the paired master photographs at 1r, 41r, and 106v.
function fitPiles() {
  const opened = SP.f*TOTAL;
  const cut = Math.max(1,Math.min(N-2,1+(opened-BT)/D));
  const f = (cut-1)/(N-3);
  const sample = (front,middle,later,rear) => f<.38
    ? front+(middle-front)*f/.38 : f<.64 ? middle+(later-middle)*(f-.38)/.26 : later+(rear-later)*(f-.64)/.36;
  for (const t of [0,1]) {
    const bottom = t ? 1 : N-2;
    const share = t ? f : 1-f;
    if (share < .025) { fanFit[t]=0; continue; }
    const i = Math.round(cut);
    leafProfile(bottom,t,0,XS,YS,0,false);
    const edge=XS[NU];
    leafProfile(i,t,0,XS,YS,0,false);
    const width = W*(t ? sample(0,.066,.112,.109) : sample(.064,.078,.052,0));
    fanFit[t]=Math.max(-.04,Math.min(.04,((t ? -width : width)-(XS[NU]-edge))/share));
  }
}

// ---- paper leaves -----------------------------------------------------------------------------------
// Each damaged leaf has one physical mesh for turning, shadow casting and picking.
function makeCutGeometry(cut) {
  const g = new THREE.BufferGeometry(), frontUV = [], backUV = [];
  function addUV(x, y, bx, by) {
    frontUV.push(LTR ? 1 - x / 450 : x / 450, 1 - y / 650);
    backUV.push(EXT && config.backUV === 'photo' ? 1 - bx / 450 : bx / 450, 1 - by / 650);
  }
  if (cut.packed) {
    const v = cut.packed;
    for (let i = 0; i < v.length; i += 4) addUV(v[i]/100, v[i+1]/100, v[i+2]/100, v[i+3]/100);
    g.setIndex(new THREE.BufferAttribute(cut.indices, 1));
  } else {
    for (const [x, y, bx, by] of cut.vertices) addUV(x, y, bx, by);
    g.setIndex(cut.indices);
  }
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(frontUV.length / 2 * 3), 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(frontUV, 2));
  if (cut.coveredUV) {
    const photoUV = cut.coveredFace > 0 ? frontUV.slice() : backUV;
    for (const [v, x, y] of cut.coveredUV) {
      photoUV[2*v] = x / 450;
      photoUV[2*v+1] = 1 - y / 650;
    }
    if (cut.coveredFace > 0) g.setAttribute('uv2', new THREE.Float32BufferAttribute(photoUV, 2));
  }
  g.setAttribute('uv1', new THREE.Float32BufferAttribute(backUV, 2));
  return g;
}
function makeLeafGeometry() {
  const g = new THREE.BufferGeometry();
  const rows = 16, stride = rows+1, uv = [], idx = [];
  const pos = new Float32Array((NU+1)*stride*3);
  for (let i=0; i<=NU; i++) for (let j=0; j<=rows; j++) {
    uv.push(1-i/NU, 1-j/rows);
    if (i<NU && j<rows) {
      const a=i*stride+j, b=a+stride;
      idx.push(a,b,a+1,b,b+1,a+1);
    }
  }
  const perimeter = [];
  for (let i=0; i<=NU; i++) perimeter.push(i*stride);
  for (let j=1; j<=rows; j++) perimeter.push(NU*stride+j);
  for (let i=NU-1; i>=0; i--) perimeter.push(i*stride+rows);
  for (let j=rows-1; j>0; j--) perimeter.push(j);
  g.userData.borders = [perimeter];
  g.setIndex(idx);
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  return g;
}
const pageMat = side => {
  const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.88, side,
    polygonOffset: true, polygonOffsetFactor: 0, polygonOffsetUnits: -1 });
  FINISH?.paperFinish(m);
  return m;
};
const XS = new Float32Array(NU + 1), YS = new Float32Array(NU + 1), XS2 = new Float32Array(NU + 1), YS2 = new Float32Array(NU + 1);
// Each visible sheet has a narrow fore-edge and head/tail, even where the
// simplified pile stops. Join resting rows along the fan, and carry only
// the thickness of the individual sheet when it lifts.
function makeRim(L) {
  const ends = [], headTail = [], uv = [], indices = [];
  const faceUV = L.geo.attributes.uv;
  const loops = L.cut?.borders ?? L.geo.userData.borders;
  const depth = (N-2-L.i)/(N-3);
  for (const loop of loops) for (let k = 0; k < loop.length; k++) {
    const a = loop[k], b = loop[(k+1)%loop.length];
    const alongHead = Math.abs(faceUV.getX(b)-faceUV.getX(a)) > Math.abs(faceUV.getY(b)-faceUV.getY(a));
    const start = ends.length;
    for (const v of [a,b]) {
      const along = alongHead ? .15+.69*(1-faceUV.getX(v)) : faceUV.getY(v);
      ends.push(v, v);
      headTail.push(alongHead);
      uv.push(depth, along, depth+1/(N-2), along);
    }
    indices.push(start,start+1,start+2,start+2,start+1,start+3);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(ends.length*3),3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv,2));
  g.setIndex(indices);
  const mesh = new THREE.Mesh(g, stackMats[0]);
  mesh.receiveShadow = true;
  mesh.userData.ends = ends;
  mesh.userData.headTail = headTail;
  return mesh;
}

const lowerX = new Float32Array(NU+1), lowerY = new Float32Array(NU+1);
function shapeRim(L) {
  const side = L.t < .5 ? 0 : 1;
  L.rim.material = stackMats[side];
  const below = L.i + (side ? -1 : 1);
  const adjacent = leaves[below];
  const join = !moving(L) && !adjacent.board && !moving(adjacent) && adjacent.t === side;
  if (join) leafProfile(below, side, 0, lowerX, lowerY);
  const g = L.rim.geometry, dst = g.attributes.position.array;
  const src = L.geo.attributes.position.array, uv = L.geo.attributes.uv;
  const ends = L.rim.userData.ends;
  for (let k=0; k<ends.length; k+=2) {
    const v=ends[k], column=(1-uv.getX(v))*NU;
    const i=Math.min(NU-1,Math.floor(column)), f=column-i;
    const x=MX*src[3*v], y=src[3*v+1], z=src[3*v+2];
    const dx=XS[i+1]-XS[i], dy=YS[i+1]-YS[i];
    const normal=(side ? D : -D)/Math.hypot(dx,dy);
    dst[k*3]=MX*x; dst[k*3+1]=y; dst[k*3+2]=z;
    // At the free edge the next sheet extends beyond this one. Leave that
    // photographed sliver exposed; only the head and tail follow the fan.
    dst[k*3+3]=MX*(join && L.rim.userData.headTail[k/2]
      ? lowerX[i]+f*(lowerX[i+1]-lowerX[i]) : x+dy*normal);
    dst[k*3+4]=join ? lowerY[i]+f*(lowerY[i+1]-lowerY[i]) : y-dx*normal;
    dst[k*3+5]=z;
  }
  g.attributes.position.needsUpdate=true;
  g.computeVertexNormals(); g.computeBoundingSphere();
}

// Low-frequency cockling is inferred, unlike the traced tears and creases.
function paperUndulation(L) {
  const uv = L.geo.attributes.uv, wave = new Float32Array(uv.count);
  const phase = L.i * 2.39996;
  for (let v=0; v<uv.count; v++) {
    const x=1-uv.getX(v), z=1-uv.getY(v);
    const broad = Math.sin(7.8*z + 2.5*x + phase + .8*Math.sin(3*x-phase));
    const diagonal = Math.sin(5.4*x - 4.3*z + phase*.63);
    const short = Math.sin(15*z + 3*x + phase*1.37);
    wave[v] = x*x*(3-2*x) * (.57*broad + .29*diagonal + .14*short);
  }
  return wave;
}

function shapePaper(L) {
  leafProfile(L.i, L.t, 0.75 * Math.sin(Math.PI * L.t) * L.dir, XS, YS);
  const p = L.geo.attributes.position.array;
  const uv = L.geo.attributes.uv.array;
  const flight = Math.sin(Math.PI * L.t);
  const free = L.exposed ? (moving(L) ? 1 : .045+.955*contact[L.t]) : .045;
  const resting = (1-2*L.t) * free * (1-flight) * .0038;
  const airborne = flight * .010;
  function ripple(v) {
    const x = 1-uv[2*v];
    return resting * (x*x*(3-2*x) + L.wave[v]) + airborne * L.wave[v];
  }
  // In the air a leaf does not turn as a stiff cylinder: one corner leads. A second profile a little further on is
  // blended in towards the tail, so the sheet twists as it goes over and the leading corner curls first.
  const lead = flight > .01 ? .11 * flight * (L.dir || 1) : 0;
  if (lead) leafProfile(L.i, Math.max(0, Math.min(1, L.t + lead)), 0.75 * Math.sin(Math.PI * L.t) * L.dir * 1.35, XS2, YS2);
  for (let v = 0; v < uv.length / 2; v++) {
    const column = (1 - uv[2*v]) * NU;
    const i = Math.min(NU - 1, Math.floor(column)), f = column - i;
    const dx=XS[i+1]-XS[i], dy=YS[i+1]-YS[i];
    const height=ripple(v)/Math.hypot(dx,dy);
    let x = XS[i] + f*dx + height*dy, y = YS[i] + f*dy - height*dx;
    if (lead) {
      const ex=XS2[i+1]-XS2[i], ey=YS2[i+1]-YS2[i], h2=ripple(v)/Math.hypot(ex,ey);
      const w = (1 - uv[2*v+1]) ** 1.6 * (1 - uv[2*v]) ** .5;   // the corner nearest the reader leads, as a hand turns it; the spine follows
      x += (XS2[i] + f*ex + h2*ey - x) * w; y += (YS2[i] + f*ey - h2*ex - y) * w;
    }
    p[3*v] = x;
    p[3*v+1] = y;
    p[3*v+2] = (.5 - uv[2*v+1]) * H;
  }
  const upward = L.t < .5 ? 1 : -1;
  // The pile presses buried relief flat. On the exposed face a ridge
  // can stand proud; the opposite face shows the corresponding hollow.
  function freedom(sign) {
    const resting = sign === upward ? free : .055;
    return resting + (1 - resting) * flight;
  }
  function place(v, column, z, height) {
    const i = Math.min(NU - 1, Math.floor(column)), f = column - i;
    const dx = XS[i+1] - XS[i], dy = YS[i+1] - YS[i];
    const normalScale = (height + ripple(v)) / Math.hypot(dx, dy);
    p[3*v] = XS[i] + f * dx + dy * normalScale;
    p[3*v+1] = YS[i] + f * dy - dx * normalScale;
    p[3*v+2] = z;
  }
  if (L.cut?.creases) {
    for (const [v, height] of L.cut.creases) {
      place(v, (1 - uv[2*v]) * NU, p[3*v+2], height * H / 650 * freedom(Math.sign(height)));
    }
  }
  if (L.cut?.flap) {
    const [nx, ny] = L.cut.foldDirection;
    for (const [v, signedDistance] of L.cut.flap) {
      const sign = Math.sign(signedDistance), distance = Math.abs(signedDistance);
      // Bend the first five scan pixels around the hinge, then rotate the
      // rest as one flap. Arc length stays constant as the corner rises.
      const angle = (.30 + .48 * flight) * freedom(sign);
      const shoulder = Math.min(distance, 5), tail = distance - shoulder;
      const turn = angle * shoulder / 5, radius = 5 / angle;
      const shift = radius * Math.sin(turn) + tail * Math.cos(turn) - distance;
      const height = radius * (1 - Math.cos(turn)) + tail * Math.sin(turn);
      const u = uv[2*v] + nx * shift / 450;
      const z = p[3*v+2] + ny * shift * H / 650;
      place(v, Math.max(0, Math.min(NU, (1-u)*NU)), z, sign * height * H / 650);
    }
  }
  if (LTR) for (let v = 0; v < uv.length / 2; v++) p[3*v] = -p[3*v];
  L.geo.attributes.position.needsUpdate = true;
  L.geo.computeVertexNormals(); L.geo.computeBoundingSphere();
  shapeRim(L);
  if (L.fx) shapeFold(L);
}


// ---- foldouts (MS 408) ------------------------------------------------------------------------------
// Several leaves of MS 408 are sheets folded one or more times. Yale photographed them unfolded. The leaf
// itself carries the panel that is sewn in (as in every other leaf); the other panels are flat sheets of their
// own width, hinged on the sewn panel's fore-edge or head, or on each other (voynich/README.md lists the
// structure and what is guessed). Folded, they lie under the leaf, out of sight; unfolded, they swing down
// around the edge and lie on the table. The edges of the photographed sheets are cut out with a mask.
const foldTextures = new Map();
function foldTexture(file, linear = false) {
  if (!foldTextures.has(file)) {
    const t = loader.load(BASE + file, () => { redraw = true; });
    t.anisotropy = maxAniso;
    if (!linear) t.colorSpace = THREE.SRGBColorSpace;
    foldTextures.set(file, t);
  }
  return foldTextures.get(file);
}
const foldSide = L => (L.t < .5 ? 0 : 1);
const foldRect = (p, side) => side ? p.back : p.front;
const hingedPanels = (L, side) => L.fold.panels.filter(p => p.hingeTo !== 'leaf' && foldRect(p, side));
const canUnfold = L => !!(L.fx && hingedPanels(L, foldSide(L)).length);
function makeFold(L) {
  L.fx = { side: -1, u: 0, target: 0, nodes: [], root: new THREE.Group(), depth: 0, extent: 1 };
  L.fx.root.visible = false;
  L.group.add(L.fx.root);
}
// (re)build the panels for the side the leaf is lying on: 0 = front face up, 1 = back face up
function buildFold(L, side) {
  const F = L.fx, panels = L.fold.panels;
  for (const g of F.root.children.slice()) { F.root.remove(g); g.traverse(o => o.geometry?.dispose()); }
  F.nodes = []; F.side = side; F.depth = 0; F.extent = 1;
  const wide = p => p.widthLeaf * W, tall = p => p.heightLeaf * H;
  const groups = new Map();                       // panel index -> its hinge group
  const anchoredLeft = new Set();
  const leafIdx = panels.find(p => p.hingeTo === 'leaf')?.index ?? 0;   // the panel that is the leaf itself
  const depth = new Map([[leafIdx, 0]]), reach = new Map([[leafIdx, 1]]);
  for (const p of panels) {
    if (p.hingeTo === 'leaf' || !foldRect(p, side)) continue;
    const parent = panels[p.hingeTo], toLeaf = p.hingeTo === leafIdx;
    if (!depth.has(p.hingeTo)) continue;                     // its parent has no picture on this side
    const r = foldRect(p, side), mask = r.mask ? foldTexture(r.mask, true) : null;
    const g = new THREE.PlaneGeometry(wide(p), tall(p));
    const uv = g.attributes.uv, pos = g.attributes.position;
    const headHinge = p.hingeEdge === 'head' || p.hingeEdge === 'tail';
    for (let i = 0; i < pos.count; i++) {
      const gx = pos.getX(i) / wide(p) + .5, gy = pos.getY(i) / tall(p) + .5;
      uv.setXY(i, side ? r.u1 - gx * (r.u1 - r.u0) : r.u0 + gx * (r.u1 - r.u0), 1 - r.v1 + gy * (r.v1 - r.v0));
      // lies in x'-z', hinged at x' = 0 (a head hinge: along z' = 0, extending towards -z'); the top of the
      // picture is towards -z'
      const x = gx * wide(p) - (headHinge && toLeaf ? wide(p) : 0);
      const z = headHinge ? -gy * tall(p) : -pos.getY(i);
      pos.setXYZ(i, x, 0, z);
    }
    g.computeVertexNormals();
    const mat = new THREE.MeshStandardMaterial({ map: foldTexture(r.file), side: THREE.DoubleSide, roughness: .9,
      alphaMap: mask, alphaTest: mask ? .5 : 0 });
    const m = new THREE.Mesh(g, mat); m.castShadow = m.receiveShadow = true;
    const grp = new THREE.Group(); grp.add(m);
    const holder = toLeaf ? F.root : groups.get(p.hingeTo);
    // hinge position in the parent's frame
    if (headHinge) grp.position.set(0, 0, (p.hingeEdge === 'head' ? -1 : 1) * (toLeaf ? H : tall(parent)) / 2);
    else grp.position.set(toLeaf || anchoredLeft.has(p.hingeTo) ? 0 : wide(parent), 0, 0);   // a head panel is cut back from the free edge, so its far edge is at 0
    holder.add(grp);
    groups.set(p.index, grp);
    if (headHinge && toLeaf) anchoredLeft.add(p.index);
    const d = (depth.get(p.hingeTo) ?? 0) + 1;
    depth.set(p.index, d);
    reach.set(p.index, (reach.get(p.hingeTo) ?? 1) + (headHinge ? 0 : p.widthLeaf));
    F.nodes.push({ grp, p, depth: d, headHinge });
    F.depth = Math.max(F.depth, d);
    F.extent = Math.max(F.extent, reach.get(p.index));
  }
}
function shapeFold(L) {
  const F = L.fx;
  if (F.u < .002 && F.target === 0) { F.root.visible = false; return; }
  const side = foldSide(L);
  if (F.side !== side) buildFold(L, side);
  F.root.visible = true;
  const x1 = XS[NU], y1 = YS[NU];
  const phi = Math.atan2(y1 - YS[NU - 1], x1 - XS[NU - 1]);
  const phiM = LTR ? Math.PI - phi : phi;            // direction of the free edge in the drawn (mirrored) frame
  const cs = Math.cos(phiM) >= 0 ? 1 : -1;            // +1 while the edge points to the right on the screen
  F.root.position.set(MX * x1, y1, 0);
  F.root.rotation.z = phiM;
  const D = Math.max(1, F.depth), drop = Math.asin(Math.min(.95, Math.max(0, (y1 - .0006) / W)));
  for (const n of F.nodes) {
    // the panels open one tier after another, nearest the sewn leaf first
    const e = ease(Math.min(1, Math.max(0, F.u * D - (n.depth - 1))));
    // folded: lying back under what it is hinged on (pi); unfolded: 0, the first tier sloping to the table
    if (n.headHinge) {
      n.grp.rotation.x = (n.p.hingeEdge === 'head' ? -1 : 1) * cs * (Math.PI * (1 - e) + (n.depth === 1 ? drop * e * .6 : 0));
    } else {
      const slope = n.depth === 1 ? drop : n.depth === 2 ? -drop : 0;
      n.grp.rotation.z = -cs * (Math.PI * (1 - e) + slope * e);
    }
    n.grp.position.y = -.0004 * n.depth * (1 - e);
  }
}

// ---- boards: rigid, hinged on the ends of the spine ---------------------------------------------------
// Local frame: hinge at the origin, board towards -x, its "front" image on y = 0, "back" on y = -BT.
// The front board's origin is its outer face (the cover); the back board's is its inner face.
function makeBoard(L) {
  const g = new THREE.Group(), bh = BOARD_H;
  const box = new THREE.Mesh(new THREE.BoxGeometry(WB, BT * 0.96, bh), boardEdgeMat);
  box.position.set(-MX * WB / 2, -BT / 2, 0); box.castShadow = box.receiveShadow = true;
  const topG = new THREE.PlaneGeometry(WB, bh); topG.rotateX(-Math.PI / 2);
  const botG = new THREE.PlaneGeometry(WB, bh); botG.rotateZ(Math.PI); botG.rotateX(Math.PI / 2);
  L.frontMat = new THREE.MeshStandardMaterial({ roughness: 0.8 });
  L.backMat = new THREE.MeshStandardMaterial({ roughness: 0.85 });
  // the cover is leather (its photograph or drawing gives the colour); the inside of the board is paper
  FINISH?.leatherFinish(L.frontMat, { half: [WB / 2, 1, bh / 2], face: 1, scale: 150, wear: .45 });
  const top = new THREE.Mesh(topG, L.frontMat), bot = new THREE.Mesh(botG, L.backMat);
  top.position.set(-MX * WB / 2, 0.0004, 0); bot.position.set(-MX * WB / 2, -BT - 0.0004, 0);
  top.receiveShadow = bot.receiveShadow = true;
  g.add(box, top, bot);
  L.pick = [box, top, bot];
  for (const m of L.pick) m.userData.leaf = L;
  return g;
}
const asinC = v => Math.asin(Math.max(-1, Math.min(1, v)));
function shapeBoard(L) {
  const front = L.i === 0;
  const end = spinePoint(front ? 0 : 1, { x: 0, y: 0 });           // outer face at the spine end
  // outer face height when resting on each side
  const yLeft = front ? TOTAL : 0, yRight = front ? 0 : TOTAL;
  const phiL = Math.PI - asinC((yLeft - end.y) / WB), phiR = asinC((yRight - end.y) / WB);
  const phi = phiL + (phiR - phiL) * L.t, r = phi - Math.PI;
  if (front) L.group.position.set(MX * end.x, end.y, 0);
  else L.group.position.set(MX * (end.x - BT * Math.sin(r)), end.y + BT * Math.cos(r), 0);
  L.group.rotation.z = MX * r;
}

for (let i = 0; i < N; i++) {
  const L = leaves[i];
  Object.assign(L, { i, t: 0, dir: 1, anim: null, board: isBoard(i) });
  if (L.board) {
    L.group = makeBoard(L);
    queueTexture(`${BASE}pages/${L.front.id}.jpg`, L.frontMat, { leaf: L, fallback: boardMap, mirror: FLIP_BOARD_FRONT });
    queueTexture(`${BASE}pages/${L.back.id}.jpg`, L.backMat, { leaf: L, fallback: boardMap, mirror: FLIP_BOARD_BACK });
    L.shape = () => shapeBoard(L);
  } else {
    L.cut = cutMeshes[L.front.id];
    L.group = new THREE.Group(); L.group.visible = false;
    if (L.fold) makeFold(L);
    L.shape = () => shapePaper(L);
  }
  book.add(L.group);
}
function dress(L) {
  if (L.dressed) return;
  // Hidden leaves need only their position in the binding. Create their
  // surfaces the first time they enter the texture preload window.
  if (!L.geo) {
    L.geo = L.cut ? makeCutGeometry(L.cut) : makeLeafGeometry();
    L.frontMat = pageMat(THREE.FrontSide); L.frontMat.shadowSide = THREE.DoubleSide;
    L.backMat = pageMat(THREE.BackSide);
    const f = new THREE.Mesh(L.geo, L.frontMat), b = new THREE.Mesh(L.geo, L.backMat);
    f.castShadow = true; f.receiveShadow = b.receiveShadow = true;
    f.userData.leaf = b.userData.leaf = L; L.pick = [f, b];
    L.wave = paperUndulation(L);
    L.rim = makeRim(L);
    L.group.add(f, b, L.rim);
  }
  queueTexture(`${BASE}pages/${L.front.id}.jpg`, L.frontMat, { leaf: L, channel: L.cut?.coveredFace > 0 ? 2 : 0, mirror: FLIP_FRONT });
  queueTexture(`${BASE}pages/${L.back.id}.jpg`, L.backMat, {
    leaf: L, channel: L.cut ? 1 : 0, mirror: FLIP_BACK,
    wrap: L.cut ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping,
  });
  L.dressed = true;
}
function undress(L) {
  if (!L.dressed || L.board) return;
  dropTexture(L.frontMat); dropTexture(L.backMat);
  L.dressed = false;
}

// ---- the two piles of resting leaves, as solids shaped like the fan of leaves ---------------------
// Built from the leaves themselves: rows are sampled leaves, each following its own curve, so
// the lines on the head, tail and fore-edge bend with the pages. v counts leaves (one line each).
const plainMat = new THREE.MeshStandardMaterial({ color: EXT ? 0xb3a07f : 0x807668, roughness: 0.95, side: THREE.DoubleSide });
const ROWS = 20;
const RX = Array.from({ length: ROWS + 1 }, () => new Float32Array(NU + 1));
const RY = Array.from({ length: ROWS + 1 }, () => new Float32Array(NU + 1));
const RV = new Float32Array(ROWS + 1);
const pileIndices = new Map();
function sizePileGeometry(g, rows) {
  const counts = [2 * NU * rows, 2 * rows, 2 * NU];
  const quads = counts[0] + counts[1] + counts[2];
  if (!pileIndices.has(rows)) {
    const index = new Uint16Array(quads * 6);
    for (let q = 0; q < quads; q++) {
      const v = q * 4, i = q * 6;
      index[i] = v; index[i+1] = v+1; index[i+2] = v+2;
      index[i+3] = v+1; index[i+4] = v+3; index[i+5] = v+2;
    }
    pileIndices.set(rows, index);
  }
  g.setIndex(new THREE.BufferAttribute(pileIndices.get(rows), 1));
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(quads * 12), 3).setUsage(THREE.DynamicDrawUsage));
  g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(quads * 8), 2).setUsage(THREE.DynamicDrawUsage));
  g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(quads * 12), 3).setUsage(THREE.DynamicDrawUsage));
  let start = 0;
  for (const [material, count] of counts.entries()) {
    g.addGroup(start, count * 6, material);
    start += count * 6;
  }
}
function makePile(side) {
  const m = new THREE.Mesh(new THREE.BufferGeometry(), [stackMats[side], stackMats[side], plainMat]);
  m.castShadow = m.receiveShadow = true; book.add(m); return m;
}
const pileL = makePile(0), pileR = makePile(1);
function setPile(m, top, bottom, t) {
  if (top === null || (t === 0 ? top > bottom : top < bottom)) { m.visible = false; return; }
  m.visible = true;
  const n = Math.abs(bottom - top), rows = Math.max(1, Math.min(ROWS, n));
  // row 0 = bottom leaf, row `rows` = top leaf (lowered so the drawn top leaf lies on it)
  for (let r = 0; r <= rows; r++) {
    const k = Math.round(n * r / rows), i = bottom + (top < bottom ? -k : k);
    leafProfile(i, t, 0, RX[r], RY[r], D * 0.6 + (r === 0 ? D * 0.4 : 0));
    // Anchor the texture to the physical leaves as the exposed pile shrinks.
    RV[r] = (N - 2 - i) / (N - 3);
  }
  if (m.userData.rows !== rows) {
    m.geometry.dispose();
    m.geometry = new THREE.BufferGeometry();
    sizePileGeometry(m.geometry, rows);
    m.userData.rows = rows;
  }
  const g = m.geometry;
  const pos = g.attributes.position.array, uv = g.attributes.uv.array;
  const z0 = -(H - 0.006) / 2, z1 = -z0;
  let p = 0, u = 0;
  const vertex = (r, j, z, v, edge = true) => {
    pos[p++] = MX * RX[r][j]; pos[p++] = RY[r][j]; pos[p++] = z;
    uv[u++] = edge ? RV[r] : 0; uv[u++] = v;
  };
  for (let r = 0; r < rows; r++) for (let j = 0; j < NU; j++) for (const z of [z0, z1]) {
    // head and tail: lines along each leaf
    const v0 = .15 + .69*j/NU, v1 = .15 + .69*(j+1)/NU;
    vertex(r, j, z, v0); vertex(r, j+1, z, v1);
    vertex(r+1, j, z, v0); vertex(r+1, j+1, z, v1);
  }
  for (let r = 0; r < rows; r++) for (const j of [0, NU]) {
    // fore-edge (j = NU) and the sewn edge (j = 0)
    vertex(r, j, z0, 1); vertex(r+1, j, z0, 1);
    vertex(r, j, z1, 0); vertex(r+1, j, z1, 0);
  }
  for (const r of [0, rows]) for (let j = 0; j < NU; j++) {
    vertex(r, j, z0, 0, false); vertex(r, j+1, z0, 0, false);
    vertex(r, j, z1, 0, false); vertex(r, j+1, z1, 0, false);
  }
  g.attributes.position.needsUpdate = true;
  g.attributes.uv.needsUpdate = true;
  g.computeVertexNormals();
  g.computeBoundingSphere();
}

// ---- spine strip -----------------------------------------------------------------------------------
const NS = 32;
const spineGeo = (() => {
  const g = new THREE.BufferGeometry();
  const pos = new Float32Array((NS + 1) * 2 * 3), uv = new Float32Array((NS + 1) * 2 * 2), idx = [];
  for (let i = 0; i <= NS; i++) for (let j = 0; j < 2; j++) { const v = i*2 + j; uv[v*2] = i / NS; uv[v*2+1] = j === 0 ? 1 : 0; }
  for (let i = 0; i < NS; i++) { const a = i*2, b = a + 2, c = a + 1, d = a + 3; idx.push(a, c, b, b, c, d); }
  g.setIndex(idx);
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  return g;
})();
const spineMat = new THREE.MeshStandardMaterial({ roughness: 0.75, side: THREE.DoubleSide });
FINISH?.leatherFinish(spineMat, { half: [1, 1, BOARD_H / 2], face: 0, scale: 150, wear: .35 });
queueTexture(`${BASE}pages/${spineImg.id}.jpg`, spineMat, { fallback: boardMap });
const spine = new THREE.Mesh(spineGeo, spineMat);
spine.castShadow = true; spine.receiveShadow = true; book.add(spine);
function shapeSpine() {
  const p = spineGeo.attributes.position.array, z = BOARD_H / 2, q = { x: 0, y: 0 };
  for (let i = 0; i <= NS; i++) {
    spinePoint(i / NS, q);
    for (let j = 0; j < 2; j++) { const v = (i*2 + j) * 3; p[v] = MX * q.x; p[v+1] = Math.max(q.y, 0.0003); p[v+2] = j === 0 ? -z : z; }
  }
  spineGeo.attributes.position.needsUpdate = true;
  spineGeo.computeVertexNormals(); spineGeo.computeBoundingSphere();
}

// ---- the letter (letter.js): the book's pages, laid out as folded sheets ------------------------------------
let letter = null;
if (LETTER) {
  // the pages a reader of the letter sees: every face of the paper leaves except the made book's title leaf and blanks
  const content = leaves.filter(L => !L.board).flatMap(L => [L.front, L.back])
    .filter(f => f && !/^title leaf|^blank|\(blank\)/i.test(f.label || ''));
  const letterTex = (path, mat) => {
    const t = loader.load(path, () => {
      mat.map = t; mat.needsUpdate = true; redraw = true; renderer.shadowMap.needsUpdate = true;
      if (loading) { const overlay = loading; overlay.style.opacity = 0; setTimeout(() => overlay.remove(), 600); loading = null; }
      if (!window.__libraryTableReady) { window.__libraryTableReady = true; document.dispatchEvent(new Event('library-table-ready')); }
    }, undefined, () => {});
    t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = maxAniso;
    return t;
  };
  letter = letterMod.makeLetter({ THREE, W, H, anisotropy: maxAniso, docket: formEntry?.docket || config.title, date: config.date,
    pages: content.map(f => ({ id: f.id, label: f.label })),
    load: (page, mat) => letterTex(`${BASE}pages/${page.id}.jpg`, mat) });
  // the faces that are up get the sharper image once the letter has settled
  letter.sharpen = () => {
    const up = new Set(letter.visible().filter(pg => pg && pg.id).map(pg => pg.id));
    for (const mat of letter.materials()) {
      const pg = mat.userData.page;
      if (!pg || !up.has(pg.id) || mat.userData.sharp) continue;
      mat.userData.sharp = true;
      letterTex(`${BASE}detail/${pg.id}.jpg`, mat);
    }
  };
  book.visible = false;
  root.add(letter.group);
}

// ---- state -----------------------------------------------------------------------------------------
const goal = L => L.anim ? L.anim.to : L.t;
const moving = L => !!L.dragging || !!L.anim;
const turnedCount = () => leaves.reduce((n, L) => n + (goal(L) > 0.5 ? 1 : 0), 0);
let current = 0, lTop = null, rTop = null;
let turnDirection = 0, refreshPending = false, jumpTimer = null;

function refresh() {
  current = turnedCount();
  for (const L of leaves) if (!L.board) {
    L.group.visible = moving(L);
    L.exposed = moving(L);
  }
  // Keep the real leaves closest to the surface so their tears stay visible.
  // The solid pile represents the deeper leaves, even in long runs of tears.
  function reveal(t, start, step) {
    let exposed = t === 0 ? goal(leaves[0]) === 1 : goal(leaves[N-1]) === 0;
    let visible = 0;
    for (let i = start; i > 0 && i < N-1; i += step) {
      const L = leaves[i];
      if (moving(L) || L.t !== t) continue;
      L.group.visible = true;
      L.exposed = exposed;
      exposed = false;
      if (!L.cut || ++visible === 4) return i;
    }
    return null;
  }
  lTop = reveal(0, 1, 1);
  rTop = reveal(1, N-2, -1);
  for (const L of leaves) {
    if (L.board) continue;
    const distance = L.i - current;
    const ahead = distance * turnDirection > 0;
    const preload = bookFirst && !turnDirection ? 2 : ahead ? 8 : 5;
    if (Math.abs(distance) <= preload || L.group.visible) dress(L);
    else if (Math.abs(distance) > 8) undress(L);
  }
  updateUI();
}
// A pile stays compressed while another leaf is still in contact with it.
// Release its relief progressively rather than instantly on pointer-down.
const contact = [1,1];
function updateContact() {
  contact.fill(1);
  for (const L of leaves) if (moving(L)) {
    for (const t of [0,1]) contact[t]=Math.min(contact[t],smooth(.008,.12,Math.abs(L.t-t)));
  }
}
// everything that depends on the spine is reshaped together
function reshapeAll() {
  updateSpineState();
  fitPiles();
  updateContact();
  for (const L of leaves) if (L.board || L.group.visible) L.shape();
  setPile(pileL, lTop, N - 2, 0);
  setPile(pileR, rTop, 1, 1);
  shapeSpine();
}

const ease = x => x < 0.5 ? 4*x*x*x : 1 - Math.pow(-2*x + 2, 3) / 2;
function turn(L, to) {
  const wasClosed = turnedCount() === 0;
  soundMod?.sound.page(L.board ? .55 : 1);
  foldAll();
  L.dir = to > L.t ? 1 : -1;
  turnDirection = L.dir;
  const duration = L.board ? 1150 : 950;
  L.anim = { from: L.t, to, start: performance.now(), dur: duration * Math.max(0.25, Math.abs(to - L.t)) };
  refreshPending = true;
  // the first time the book is opened from the room, the reader comes to the table and looks down on the open spread
  if (!openedOnce && to > L.anim.from && wasClosed) {
    openedOnce = true;
    if (wide && !referenceView) { if (introPending) readAfterIntro = true; else glideToReading(); }
  }
}
let openedOnce = false, readAfterIntro = false;
function turnAdjacent(to) {
  if (drag) return;
  const L = to === 1 ? leaves.find(L => goal(L) === 0) : leaves.findLast(L => goal(L) === 1);
  if (L) turn(L, to);
}
function letterGo(n, animate = true) { if (animate) soundMod?.sound.page(.7); letter.setStep(n, animate); updateUI(); redraw = true; }
function forward() { if (letter) return letterGo(letter.step + 1); clearInterval(jumpTimer); turnAdjacent(1); }
function backward() { if (letter) return letterGo(letter.step - 1); clearInterval(jumpTimer); turnAdjacent(0); }
function setOpening(c) {
  if (letter && letterReady) return letterGo(c, false);
  clearInterval(jumpTimer);
  for (const L of leaves) { L.anim = null; L.t = L.i < c ? 1 : 0; }
  refresh();
  refreshPending = false;
  dirty = true;
}
function goTo(target) {
  if (letter) return letterGo(target);
  clearInterval(jumpTimer);
  const diff = target - turnedCount();
  if (Math.abs(diff) > 10) {
    turnDirection = Math.sign(diff);
    setOpening(target - turnDirection * 2);
  }
  jumpTimer = setInterval(() => {
    const c = turnedCount();
    if (c === target) return clearInterval(jumpTimer);
    turnAdjacent(c < target ? 1 : 0);
  }, 110);
}

// ---- UI ------------------------------------------------------------------------------------------------
const $ = id => document.getElementById(id);
const label = (id, text) => { const b = $(id); if (!b) return; const sp = b.querySelector('span'); if (sp) sp.textContent = text; else b.textContent = text; };
const foldLeaves = leaves.filter(L => L.fold);
// the foldouts on the open spread: the leaf on the left page (back face up) and the one on the right (front up)
const foldsOnSpread = () => [leaves[current], leaves[current - 1]].filter(L => L?.fx && !moving(L) && L.group.visible && canUnfold(L));
let foldView = null;
function foldCamera(open) {
  const fo = foldsOnSpread().filter(L => L.fx.target);
  if (open && fo.length && !foldView) {
    const L = fo[0], K = Math.max(1, L.fx.extent - 1 + (L.fold.rows > 1 ? 1 : 0));
    const sx = L.t < .5 ? -1 : 1;
    const from = controls.target.clone();
    const out = book.localToWorld(new THREE.Vector3(MX * sx * (W + K * W / 2), 0, 0));
    foldView = { from, offset: camera.position.clone().sub(from), target: from.clone().lerp(out, .55), k: 1 + .5 * K };
  } else if (!open && foldView) {
    foldView.back = true;
  }
}
const slider = $('slider'); slider.max = letter ? letter.steps : N;
let letterReady = false;
const ROOM_LINKS = [['roomZahiriyya', ''], ['roomMogila', 'mogila'], ['roomSultanHasan', 'sultanhasan']];
const HERE_ROOM = SULTANHASAN ? 'sultanhasan' : MOGILA ? 'mogila' : '';
function roomLinks(c) {
  for (const [id, r] of ROOM_LINKS) {
    const a = $(id); if (!a) continue;
    const u = new URL('index.html', location.href);
    if (r) u.searchParams.set('room', r);
    if (EXT) u.searchParams.set('book', BOOK);
    if (c) u.searchParams.set('open', c);
    a.href = u.href;
    if (r === HERE_ROOM) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
  }
}
let reportedOpening;
function updateUI() {
  if (letter && letterReady) return letterUI();
  const c = current;
  roomLinks(c);
  const reportKey = `${c}|${document.title}`;
  if ((DESK || MOGILA) && window.parent !== window && reportedOpening !== reportKey) {
    reportedOpening = reportKey;
    window.parent.postMessage({ type: 'ljs51-opening', opening: c, book: BOOK, title: document.title.split(' · The Library')[0] }, location.origin);
  }
  const nextPage = c < N ? leaves[c].front.label : '', prevPage = c > 0 ? leaves[c-1].back.label : '';
  // LJS 51 is read right to left, so the page still to read is on the left; MS 408 is the other way round
  $('lblL').textContent = LTR ? (prevPage && `left: ${prevPage}`) : (nextPage && `left: ${nextPage}`);
  $('lblR').textContent = LTR ? (nextPage && `right: ${nextPage}`) : (prevPage && `right: ${prevPage}`);
  $('lblMid').textContent = c === 0 ? 'Closed · front cover' : c === N ? 'Closed · back cover' : `opening ${c} of ${N - 1}`;
  if (document.activeElement !== slider) slider.value = c;
  $('fwd').disabled = c >= N; $('back').disabled = c <= 0;
  dispatchEvent(new CustomEvent('book-opening', { detail: c }));   // tools.js follows the opening
  const unfold = $('unfold');
  if (unfold) {
    const fo = foldsOnSpread();
    unfold.hidden = !fo.length;
    label('unfold', fo.some(L => L.fx.target) ? 'Fold up' : 'Unfold');
  }
}
function letterUI() {
  const st = letter.step, [l, r] = letter.visible();
  const name = pg => pg === 'outside' ? 'outside, with the docket' : pg ? pg.label : '';
  $('lblL').textContent = l ? `left: ${name(l)}` : '';
  $('lblR').textContent = r ? `right: ${name(r)}` : '';
  $('lblMid').textContent = st === 0 ? `Folded letter · ${letter.sheets} sheet${letter.sheets > 1 ? 's' : ''} · ${matchMedia('(pointer:coarse)').matches ? 'tap' : 'click'} it to open` : `Letter, open · ${st} of ${letter.steps}`;
  if (document.activeElement !== slider) slider.value = st;
  $('fwd').disabled = st >= letter.steps; $('back').disabled = st <= 0;
  const unfold = $('unfold');
  if (unfold) { unfold.hidden = false; label('unfold', st === 0 ? 'Open letter' : 'Fold up'); unfold.title = st === 0 ? 'Turn the packet over, break the seal and unfold the letter (U)' : 'Fold the letter back into its packet (U)'; }
  dispatchEvent(new CustomEvent('book-opening', { detail: st }));
}
if ($('unfold')) $('unfold').onclick = () => {
  if (letter) return letterGo(letter.step === 0 ? 1 : 0);
  const fo = foldsOnSpread(), open = !fo.some(L => L.fx.target);
  for (const L of fo) L.fx.target = open ? 1 : 0;
  foldCamera(open); updateUI(); dirty = true;
};
function foldAll() {
  let any = false;
  for (const L of foldLeaves) if (L.fx.target) { L.fx.target = 0; any = true; }
  if (any) { foldCamera(false); }
}
$('fwd').onclick = forward; $('back').onclick = backward;
// ---- which book: the chooser in the header, and the book's own title and credit ----------------------
// the room, and a guided tour in progress (tour.js), travel with every change of book
let tourOpen = null;
const keepParams = u => {
  for (const k of ['room', 'embed', 'desk', 'tour', 'stop', 'play']) if (params.has(k)) u.searchParams.set(k, params.get(k));
  if (bookFirst) u.searchParams.set('view', 'book');
  if (tourOpen !== null) u.searchParams.set('open', tourOpen);
  return u;
};
// in a room's frame the book is swapped in place, so the room page keeps one history entry per book (rooms.js pushes it)
const goBook = href => { const go = () => EMBED ? location.replace(href) : location.assign(href); stage ? stage.leave(go) : go(); };
const bookURL = id => keepParams(new URL(id === 'ljs51' ? 'index.html' : `index.html?book=${id}`, location.href)).href;
{
  const here = $(VOY ? 'pickVoynich' : BOOK === 'ljs51' ? 'pickLjs51' : '');
  here?.setAttribute('aria-current', 'true');
  for (const id of ['pickLjs51', 'pickVoynich']) {   // keep the room and the opening when switching manuscript
    const a = $(id); if (a) a.href = bookURL(id === 'pickVoynich' ? 'voynich' : 'ljs51');
  }
}
shelfList.then(list => {   // every book on the shelf, as a plain list for keyboards and small screens
  const nav = $('manuscripts');
  if (!nav || !list.length) return;
  const select = document.createElement('select');
  select.id = 'bookChoice'; select.setAttribute('aria-label', 'Choose a book from the shelf');
  for (const [kind, label] of [['solved', 'Deciphered'], ['unsolved', 'Not yet deciphered']]) {
    const group = document.createElement('optgroup'); group.label = label;
    for (const b of list.filter(b => (b.kind || 'solved') === kind)) {
      const o = document.createElement('option');
      o.value = b.id; o.textContent = b.date ? `${b.shortTitle || b.title} (${b.date})` : (b.shortTitle || b.title);
      o.selected = b.id === BOOK;
      group.append(o);
    }
    if (group.children.length) select.append(group);
  }
  if (!list.some(b => b.id === BOOK) && config) {   // a book from the stacks: name it in the list too
    const o = document.createElement('option'); o.value = BOOK; o.selected = true;
    o.textContent = config.date ? `${config.shortTitle || config.title} (${config.date})` : (config.shortTitle || config.title);
    const group = document.createElement('optgroup'); group.label = 'From the stacks'; group.append(o); select.append(group);
  }
  select.onchange = () => window.__shelf && wide && !referenceView ? window.__shelf.take(select.value) : goBook(bookURL(select.value));
  nav.replaceChildren('Read: ', select);
});
if (EXT && !VOY) {
  document.title = `${config.title} · The Library · Cyphersolver`;
  $('bookTitle').textContent = config.title;
  const credit = $('bookCredit'); credit.textContent = '';
  credit.append(`${config.kind === 'unsolved' ? 'Not solved' : (config.outcome || 'From the Cyphersolver write-up')} · images: ${config.credit}`);
  if (config.slug || config.kind === 'unsolved') {
    const a = document.createElement('a');
    a.href = config.slug ? `../${config.slug}.html` : '../catalogue.html';
    a.textContent = config.slug ? 'Read the write-up' : 'See the catalogue';
    credit.append(' · ', a);
  }
  const note = $('placedNote'); if (note) note.textContent = `${config.shortTitle || config.title} is placed here for reading.`;
  if (letter) {
    const a = document.createElement('a'); a.href = (() => { const u = new URL(location.href); u.searchParams.set('form', 'book'); return u.href; })();
    a.textContent = 'See it bound'; credit.append(' · ', a);
  }
}
if (VOY) {
  document.title = 'The Voynich Manuscript (Beinecke MS 408) · The Library · Cyphersolver';
  $('keyHelp').textContent = 'Keys: → forward, ← back. Foldouts: the Unfold button.';
  $('bookTitle').textContent = 'The Voynich Manuscript (Beinecke MS 408)';
  $('bookCredit').innerHTML = `Undeciphered, written left to right · photographs: <a href="https://collections.library.yale.edu/catalog/2002046" target="_blank" rel="noopener">Beinecke Rare Book &amp; Manuscript Library, Yale University</a> (public domain)`;
  const note = $('placedNote'); if (note) note.textContent = 'MS 408 is placed here for reading.';
}
if (!EXT) document.title = 'Ibn al-Durayhim’s Cipher Casebook (Penn LJS 51) · The Library · Cyphersolver';
if (EXT) $('translation-toggle').hidden = true;      // the English overlay exists only for LJS 51
if (LTR) {   // the button on the left goes back, the one on the right goes forward
  if (!VOY) $('keyHelp').textContent = 'Keys: → forward, ← back.';
  $('fwd').textContent = 'Forward →'; $('fwd').title = 'Turn the right page (→ key)';
  $('back').textContent = '← Back'; $('back').title = 'Turn the left page back (← key)';
  $('slider').before($('back')); $('slider').after($('fwd'));
  $('slider').removeAttribute('dir');
}
slider.oninput = () => goTo(+slider.value);
addEventListener('keydown', e => {
  if (e.defaultPrevented || e.target.closest?.('input, textarea, select, [contenteditable]')) return;
  if (e.key === (LTR ? 'ArrowRight' : 'ArrowLeft')) { forward(); e.preventDefault(); }
  else if (e.key === (LTR ? 'ArrowLeft' : 'ArrowRight')) { backward(); e.preventDefault(); }
  else if (e.key === 'Home') { goTo(0); e.preventDefault(); }
  else if (e.key === 'End') { goTo(N); e.preventDefault(); }
});

// ---- pointer: drag a page to turn it, drag elsewhere to orbit -------------------------------------------
const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
const plane = new THREE.Plane(new THREE.Vector3(0, 1, 0), -0.05 * S);
let drag = null, dirty = true, fly = null;
function setRay(e) {
  const r = renderer.domElement.getBoundingClientRect();
  ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(ndc, camera);
}
const worldX = e => { setRay(e); const p = ray.ray.intersectPlane(plane, new THREE.Vector3()); return p ? MX * book.worldToLocal(p).x : null; };
const el = renderer.domElement;
let letterPress = null;
el.addEventListener('pointerdown', e => {
  if (letter) {   // the letter: act on the click when the pointer comes up without having dragged (a drag orbits)
    if (fly?.active || e.button !== 0) return;
    setRay(e);
    const hit = ray.intersectObjects(letter.pickables, false)[0];
    letterPress = hit ? { x: e.clientX, y: e.clientY, side: letter.sideOf(hit.object) } : null;
    return;
  }
  if (fly?.active || drag || e.button !== 0) return;
  setRay(e);
  const meshes = leaves.filter(L => L.group.visible && !L.anim).flatMap(L => L.pick);
  const hit = ray.intersectObjects(meshes, false)[0];
  if (!hit) return;
  if (window.bookViewer?.onPick) {   // tools.js: a click on a marked passage opens it instead of turning the page
    const at = pageAt(hit);
    if (at && window.bookViewer.onPick(at, e)) { e.stopImmediatePropagation(); return; }
  }
  const L = hit.object.userData.leaf, x0 = worldX(e);
  if (x0 === null) return;
  const top = L.t === 0 ? leaves.find(l => goal(l) === 0) : [...leaves].reverse().find(l => goal(l) === 1);
  if (top !== L) return;                                   // only the top leaf of a pile can be lifted
  clearInterval(jumpTimer);
  drag = { L, x0, t0: L.t, sx: e.clientX, sy: e.clientY, moved: false, id: e.pointerId };
  foldAll(); L.dragging = true; refresh(); dirty = true;
  el.setPointerCapture(e.pointerId);
  e.stopImmediatePropagation();
}, true);
el.addEventListener('pointermove', e => {
  if (!drag || e.pointerId !== drag.id) return;
  if (Math.hypot(e.clientX - drag.sx, e.clientY - drag.sy) > 5) drag.moved = true;
  const x = worldX(e); if (x === null) return;
  const span = 2 * Math.max(Math.abs(drag.x0), 0.25);
  const t = Math.min(1, Math.max(0, drag.t0 + (x - drag.x0) / span));
  drag.L.dir = t >= drag.L.t ? 1 : -1; drag.L.t = t; dirty = true;
  e.stopImmediatePropagation();
}, true);
function endDrag(e) {
  if (!drag || e.pointerId !== drag.id) return;
  const L = drag.L, to = drag.moved ? (L.t > 0.5 ? 1 : 0) : (drag.t0 > 0.5 ? 0 : 1);
  if (!drag.moved) L.dir = to > L.t ? 1 : -1;
  drag = null; L.dragging = false;
  L.anim = { from: L.t, to, start: performance.now(), dur: 950 * Math.max(0.25, Math.abs(to - L.t)) };
  refresh(); dirty = true;
  e.stopImmediatePropagation();
}
el.addEventListener('pointerup', endDrag, true);
el.addEventListener('pointerup', e => {
  if (!letter || !letterPress) return;
  const pr = letterPress; letterPress = null;
  if (Math.hypot(e.clientX - pr.x, e.clientY - pr.y) > 6) return;
  if (pr.side === 'packet') letterGo(1);
  else if (pr.side === 'left') backward();
  else forward();
});
el.addEventListener('pointercancel', endDrag, true);

const controls = new OrbitControls(camera, el);
controls.addEventListener('change', () => { redraw = true; });
controls.enableDamping = true; controls.dampingFactor = 0.08;
controls.minDistance = 0.5; controls.maxDistance = 5.5;
controls.maxPolarAngle = Math.PI * 0.49;
if (EMBED && !MOGILA) controls.enableZoom = false;   // inside a page the wheel scrolls the page; zoom with the buttons
// Positions, directions and fields of view follow the three archival benchmark cameras.
const archivePoses = {
  saxon: {position:[31.585063,4.284184,-6.316863],forward:[-.167979,.104201,-.980268],up:[.027198,.994509,.101054],fov:50.035291},
  figure21b: {position:[16.689785,5.129003,13.569407],forward:[-.102351,.113019,-.988307],up:[.044022,.993066,.109004],fov:46.173834}
};
let referenceView = !EMBED && !MOGILA && ['figure5','saxon','figure21b'].includes(params.get('view')) ? params.get('view') : null;
let wide = (!EMBED || DESK || MOGILA) && params.get('view') !== 'book';
let translationEnabled = false;
function fitEnglishSpread() {
  const halfFov = Math.tan(camera.fov * Math.PI / 360);
  const distance = Math.max(WB * 1.10 / (halfFov * camera.aspect), H * 1.46 / (2 * halfFov));
  const tilt = 25 * Math.PI / 180;
  controls.maxDistance = Math.max(controls.maxDistance, distance);
  camera.position.set(0, Math.cos(tilt) * distance, Math.sin(tilt) * distance).add(controls.target);
}
// Reading: almost straight down on the open spread, close enough that it nearly fills the picture.
function readingPosition() {
  const halfFov = Math.tan(32 * Math.PI / 360);
  const distance = Math.max(WB * 1.10 / (halfFov * camera.aspect), H * 1.26 / (2 * halfFov)) * S;
  const tilt = 9 * Math.PI / 180;
  controls.maxDistance = Math.max(controls.maxDistance, distance * 1.6);
  return new THREE.Vector3(0, Math.cos(tilt) * distance, Math.sin(tilt) * distance).add(HOME_TARGET);
}
// From anywhere in the room to the reading view, in one move.
function glideToReading() {
  const p0 = camera.position.clone(), f0 = camera.fov, ahead = camera.getWorldDirection(new THREE.Vector3());
  wide = false; referenceView = null; resetView();
  const p1 = camera.position.clone(), q1 = controls.target.clone(), f1 = camera.fov;
  const q0 = p0.clone().addScaledVector(ahead, p0.distanceTo(q1));   // start looking where the reader was looking
  camera.position.copy(p0); controls.target.copy(q0); camera.fov = f0; camera.updateProjectionMatrix(); camera.lookAt(q0);
  camGlide = { t0: performance.now(), p0, q0, p1, q1, f0, f1 };
}
function resetView() {
  fly?.stop();
  const reference=wide && referenceView;
  camera.up.set(reference ? -.00196 : 0, 1, 0).normalize();
  if(reference==='figure5'){const {w,h}=size();camera.setViewOffset(w,h,-w*.63/1046,-h*37.17/756,w,h);}
  else applyPanelShift();
  camera.fov = reference ? THREE.MathUtils.radToDeg(2*Math.atan(378/860)) : wide ? (MOGILA ? 67 : 63) : 32;
  controls.maxDistance = reference ? 26 : wide ? 9.1 : 5.5;
  controls.maxPolarAngle = Math.PI * (wide ? .52 : .49);
  camera.updateProjectionMatrix();
  if(archivePoses[reference]){
    const pose=archivePoses[reference];
    camera.up.fromArray(pose.up).normalize();
    camera.position.fromArray(pose.position).add(roomOffset);
    controls.maxDistance=26;controls.maxPolarAngle=Math.PI;
    controls.target.fromArray(pose.forward).multiplyScalar(12).add(camera.position);
    camera.fov=pose.fov;camera.updateProjectionMatrix();
  } else if(reference){
    camera.position.set(7.1,3.75,3.2).add(roomOffset);controls.target.set(7.1,3.75,-20.4).add(roomOffset);
  } else if (wide && MOGILA) {
    controls.maxDistance = 24;
    camera.position.set(2.6, 5.6, 16.5);
    controls.target.set(0, 4.6, -1.8);
  } else if (wide && DESK) {
    const distance = Math.max(1, .88 / camera.aspect);
    controls.maxDistance = Math.max(controls.maxDistance, 6 * distance * S);
    camera.position.set(2.1, 2.5, 2.8).multiplyScalar(distance * S);
    controls.target.set(0, -.4, 0);
  } else if (wide) {
    camera.position.set(1.3,2.8,6.9);
    controls.target.set(0,.85,0);
  } else {
    controls.target.copy(HOME_TARGET);
    if (letter) camera.position.copy(HOME.pos).multiplyScalar(S);   // a letter is unfolded on the table: the wider view
    else camera.position.copy(readingPosition());
    if (translationEnabled) fitEnglishSpread();
  }
  controls.update();
  if(wide && !reference && !MOGILA && DESKTOP)fly?.start();   // a touch screen has no keys to fly with
  $('setting').hidden=!wide;
  label('libraryView', wide && EMBED ? (letter ? 'Read letter' : 'Read book') : DESK && !wide ? 'Table view' : 'Library view');
  label('focusBook', letter ? 'Focus on letter' : 'Focus on book');
  $('libraryView').setAttribute('aria-pressed', String(!!wide && !DESK));
}
for(const button of document.querySelectorAll('[data-angle]')){
  button.onclick=()=>{
    referenceView=button.dataset.angle;wide=true;
    resetView();
  };
}
$('libraryView').onclick = () => { if (wide && !referenceView) glideToReading(); else { wide = !wide; referenceView=false; resetView(); } };
// Focus on the book: from anywhere, glide down to the close view from above.
if ($('focusBook')) $('focusBook').onclick = () => { fly?.stop(); glideToReading(); };
if((!EMBED || MOGILA) && $('fly')){
  fly=createFlyControls({camera,element:el,controls,button:$('fly'),hints:$('flyHints'),
    onEnter:()=>{
      if(!wide){wide=true;referenceView=false;resetView();}
      referenceView=false;camera.clearViewOffset();camera.fov=63;camera.updateProjectionMatrix();
      if (EMBED) label('libraryView', letter ? 'Read letter' : 'Read book');
    }});
}
if ($('reset')) $('reset').onclick = resetView;
if ($('zin')) $('zin').onclick = () => { if(fly?.active)fly.advance(1);else camera.position.lerp(controls.target, 0.2); };
if ($('zout')) $('zout').onclick = () => { if(fly?.active)fly.advance(-1);else camera.position.sub(controls.target).multiplyScalar(1.25).add(controls.target); };

// While a side panel covers the right of a wide screen, the picture is shifted left by half its width, so the
// table stays in the middle of what can be seen.
let panelShift = 0;
function applyPanelShift() {
  const { w, h } = size();
  if (panelShift && w > 760 && !(wide && referenceView)) camera.setViewOffset(w, h, panelShift / 2, 0, w, h);
  else camera.clearViewOffset();
  camera.updateProjectionMatrix(); redraw = true;
}
function resize() {
  const { w, h } = size();
  camera.aspect = w / h; renderer.setSize(w, h, false); if (!(wide && referenceView === 'figure5')) applyPanelShift(); camera.updateProjectionMatrix();
  if (roomBuffer) roomBuffer.setSize(renderer.domElement.width, renderer.domElement.height);
  atmos?.resize(renderer.domElement.width, renderer.domElement.height, renderScale);
  renderer.domElement.style.width = '100%'; renderer.domElement.style.height = '100%';
  if (w / h < 1) HOME.pos.set(0, 3.4, 2.3); else HOME.pos.set(0, 2.5, 1.75);
  if (MOGILA && camera.aspect < .67) HOME.pos.multiplyScalar(.67 / camera.aspect);
  redraw = true;
}
new ResizeObserver(resize).observe(host === document.body ? document.documentElement : host);
resize(); resetView();
window.__b = { THREE, scene, camera, get atmos() { return atmos; }, controls, roomReady, get letter() { return letter; }, roomOffset, goTo, setOpening, leaves, refresh, markDirty: () => { dirty = true; }, redraw: () => { redraw = true; } };   // for inspection from the console

// ---- English overlay -------------------------------------------------------------------------
const translationToggle = $('translation-toggle');
const translationNotice = $('translation-notice');
const translationStatus = $('translation-status');
const translationText = $('translation-text');
const translationTextures = new Map();
const inkMaterials = new Map();
const TRANSLATION_LIMIT = 12;
let translationPromise, translationData, translationFailed = false;
let translatedSpread = -1;

translationToggle.onclick = () => {
  translationEnabled = !translationEnabled;
  translationToggle.setAttribute('aria-pressed', String(translationEnabled));
  translationNotice.hidden = translationText.hidden = !translationEnabled;
  translationStatus.hidden = true;
  redraw = true;
  if (!translationEnabled) {
    for (const uniforms of inkMaterials.values()) {
      uniforms.show.value = false;
      uniforms.map.value = null;
    }
    inkMaterials.clear();
    return;
  }
  if (wide) {
    wide = false;
    referenceView = null;
    resetView();
  } else if (camera.position.distanceToSquared(letter ? HOME.pos.clone().multiplyScalar(S) : readingPosition()) < 1e-6 * S) {
    fitEnglishSpread();
  }
  if (!translationPromise) {
    translationFailed = false;
    const url = new URL('translations.json', import.meta.url);
    url.search = new URL(import.meta.url).search;
    translationPromise = fetch(url).then(response => {
      if (!response.ok) throw new Error('Unable to load translations');
      return response.json();
    }).then(data => {
      translationData = data;
      redraw = true;
    }).catch(() => {
      translationPromise = null;
      translationFailed = true;
      redraw = true;
    });
  }
};

function wrapTranslation(ctx, text, width) {
  const lines = [];
  for (const paragraph of text.split(/\n\s*\n|\s+\/\s+|\n(?=\s*(?:[-]\s|\d+[.]\s))/)) {
    let line = '';
    for (const word of paragraph.trim().split(/\s+/)) {
      const next = line ? `${line} ${word}` : word;
      if (line && ctx.measureText(next).width > width) {
        lines.push(line);
        line = word;
      } else line = next;
    }
    if (line) lines.push(line);
  }
  return lines;
}

function paintTranslation(entries) {
  const canvas = document.createElement('canvas');
  canvas.width = 900;
  canvas.height = 1300;
  const ctx = canvas.getContext('2d');
  ctx.textBaseline = 'top';
  for (const { text, status, regions } of entries) for (const { box, paper } of regions) {
    const x = box[0] * canvas.width, y = box[1] * canvas.height;
    const width = (box[2] - box[0]) * canvas.width, height = (box[3] - box[1]) * canvas.height;
    if (width < 12 || height < 10) continue;
    const padding = Math.min(13, height * .12, width * .055);
    const start = Math.max(x + padding, canvas.width * .055);
    const available = Math.min(x + width - padding, canvas.width * .945) - start;
    if (available <= 0) continue;
    const words = status ? `[${status}] ${text}` : text;
    const leading = 1.12;
    let minSize = 4, maxSize = 60;
    while (minSize < maxSize) {
      const size = Math.ceil((minSize + maxSize) / 2);
      ctx.font = `${size}px Georgia, serif`;
      const fits = wrapTranslation(ctx, words, available).length * size * leading <= height - padding * 2;
      if (fits) minSize = size;
      else maxSize = size - 1;
    }
    const fontSize = minSize;
    ctx.font = `${fontSize}px Georgia, serif`;
    const lines = wrapTranslation(ctx, words, available);
    ctx.save();
    const tone = paper.map(channel => Math.round(channel + (255 - channel) * .13)).join(', ');
    ctx.fillStyle = `rgba(${tone}, .97)`;
    ctx.shadowColor = `rgba(${tone}, .85)`;
    ctx.shadowBlur = 8;
    ctx.fillRect(x, y, width, height);
    ctx.shadowBlur = 0;
    ctx.beginPath();
    ctx.rect(x, y, width, height);
    ctx.clip();
    ctx.fillStyle = ctx.strokeStyle = '#21150f';
    ctx.lineWidth = fontSize * .045;
    ctx.lineJoin = 'round';
    lines.forEach((line, index) => {
      const baseline = y + padding + index * fontSize * leading;
      ctx.strokeText(line, start, baseline, available);
      ctx.fillText(line, start, baseline, available);
    });
    ctx.restore();
  }
  const map = new THREE.CanvasTexture(canvas);
  map.colorSpace = THREE.SRGBColorSpace;
  return map;
}

// Sample English ink in the same transformed photo UVs as the manuscript scan.
function translationShader(shader) {
  const ink = this.userData.translationInk, note = this.userData.annotationInk;
  shader.uniforms.translationInkMap = ink.map;
  shader.uniforms.showTranslationInk = ink.show;
  shader.uniforms.annotationMap = note.map;
  shader.uniforms.showAnnotation = note.show;
  shader.fragmentShader = shader.fragmentShader.replace('#include <map_pars_fragment>', `
    #include <map_pars_fragment>
    uniform sampler2D translationInkMap;
    uniform bool showTranslationInk;
    uniform sampler2D annotationMap;
    uniform bool showAnnotation;
  `).replace('#include <map_fragment>', `
    #include <map_fragment>
    #ifdef USE_MAP
      if (showTranslationInk) {
        vec4 ink = texture2D(translationInkMap, vMapUv);
        // Keep some photographed grain in the paper, without lifting the dark English type.
        float paper = smoothstep(0.10, 0.42, dot(ink.rgb, vec3(0.2126, 0.7152, 0.0722)));
        vec3 surface = ink.rgb + paper * clamp(diffuseColor.rgb - ink.rgb, -0.027, 0.027);
        diffuseColor.rgb = mix(diffuseColor.rgb, surface, ink.a);
      }
      if (showAnnotation) {   // tools.js: chain boxes and deciphered letters drawn on the page
        vec4 note = texture2D(annotationMap, vMapUv);
        diffuseColor.rgb = mix(diffuseColor.rgb, note.rgb, note.a);
      }
    #endif
  `);
}
function inkUniforms(mat) {
  if (!mat.userData.translationInk) {
    mat.userData.translationInk = { map: { value: null }, show: { value: false } };
    mat.userData.annotationInk = { map: { value: null }, show: { value: false } };
    const finish = mat.onBeforeCompile, finishKey = mat.customProgramCacheKey?.() || '';
    mat.onBeforeCompile = function (shader, r) { finish?.call(this, shader, r); translationShader.call(this, shader); };
    mat.customProgramCacheKey = () => finishKey + '|ink';
    mat.needsUpdate = true;
  }
}

function bindTranslation(mat, map) {
  inkUniforms(mat);
  const ink = mat.userData.translationInk;
  if (ink.show.value && ink.map.value === map) return;
  ink.map.value = map;
  ink.show.value = true;
  inkMaterials.set(mat, ink);
  redraw = true;
}

function updateTranslations() {
  const spread = [[leaves[current], false], [leaves[current - 1], true]];
  const visible = [...spread];
  for (let i = leaves.length - 1; i >= 0; i--) if (moving(leaves[i])) {
    visible.push([leaves[i], false], [leaves[i], true]);
  }
  const needed = new Set();
  const onPaper = new Set();
  let uploads = 0;
  for (const [leaf, back] of visible) {
    if (!leaf || leaf.board || !leaf.group.visible || !translationData) continue;
    const id = (back ? leaf.back : leaf.front).id;
    const mat = back ? leaf.backMat : leaf.frontMat;
    const entries = translationData[id];
    if (!entries?.some(entry => entry.regions.length) || !mat.map ||
        needed.has(id) || needed.size >= TRANSLATION_LIMIT) continue;
    needed.add(id);
    if (!translationTextures.has(id) && uploads < 2) {
      translationTextures.set(id, paintTranslation(entries));
      uploads++;
    }
    const map = translationTextures.get(id);
    if (!map) continue;
    translationTextures.delete(id);
    translationTextures.set(id, map);
    bindTranslation(mat, map);
    onPaper.add(mat);
  }
  for (const [mat, ink] of inkMaterials) {
    if (onPaper.has(mat)) continue;
    ink.show.value = false;
    ink.map.value = null;
    inkMaterials.delete(mat);
    redraw = true;
  }
  for (const [id, map] of translationTextures) {
    if (translationTextures.size <= TRANSLATION_LIMIT) break;
    if (needed.has(id)) continue;
    map.dispose();
    translationTextures.delete(id);
  }
  if (translationData && translatedSpread !== current) {
    translatedSpread = current;
    translationText.textContent = spread.flatMap(([leaf, back]) => {
      const page = leaf && (back ? leaf.back : leaf.front);
      return (translationData[page?.id] || []).map(({lines, status, text}) =>
        [lines, status, text].filter(Boolean).join('. '));
    }).join('\n\n');
  }
  let status = '';
  if (translationFailed) status = 'English translations could not load.';
  else if (!translationData) status = 'Loading English translations…';
  else if (visible.length === 2 && !translationText.textContent) status = 'No English translation available for this spread.';
  else if (visible.length === 2 && onPaper.size === 0 && needed.size === 0) status = 'No translation placement available for this spread.';
  if (translationStatus.textContent !== status) translationStatus.textContent = status;
  translationStatus.hidden = !status;
}

// ---- annotations painted by tools.js ------------------------------------------------------------------
// tools.js hands a painter (page id -> canvas in page-image coordinates, or null); the visible pages get it as
// a second ink layer. bookViewer.annotate(null) removes it, bookViewer.repaint() redraws after a change.
let annotator = null, annotationVersion = 0;
const annotationTextures = new Map(), annotated = new Set();
function updateAnnotations() {
  const want = new Set();
  const faces = [[leaves[current], false], [leaves[current - 1], true]];
  for (const L of leaves) if (moving(L)) faces.push([L, false], [L, true]);
  for (const [L, back] of faces) {
    if (!annotator || !L || L.board || !L.group.visible) continue;
    const mat = back ? L.backMat : L.frontMat;
    if (!mat?.map) continue;
    const id = (back ? L.back : L.front).id, key = id + '@' + annotationVersion;
    if (!annotationTextures.has(key)) {
      const canvas = annotator(id);
      annotationTextures.set(key, canvas ? Object.assign(new THREE.CanvasTexture(canvas), { colorSpace: THREE.SRGBColorSpace }) : null);
    }
    const map = annotationTextures.get(key);
    if (!map) continue;
    inkUniforms(mat);
    const note = mat.userData.annotationInk;
    if (note.map.value !== map || !note.show.value) { note.map.value = map; note.show.value = true; redraw = true; }
    want.add(mat);
  }
  for (const mat of annotated) if (!want.has(mat)) { mat.userData.annotationInk.show.value = false; mat.userData.annotationInk.map.value = null; redraw = true; }
  annotated.clear(); for (const m of want) annotated.add(m);
  for (const [key, map] of annotationTextures) if (!key.endsWith('@' + annotationVersion) || annotationTextures.size > 24) {
    if ([...annotated].some(m => m.userData.annotationInk.map.value === map)) continue;
    map?.dispose(); annotationTextures.delete(key);
  }
}
// The page and the point (fractions of the page image) under a pointer hit, for tools.js.
const triA = new THREE.Vector3(), triB = new THREE.Vector3(), triC = new THREE.Vector3(), localHit = new THREE.Vector3();
function pageAt(hit) {
  const L = hit.object.userData.leaf, mat = hit.object.material;
  if (!L || L.board || !hit.face) return null;
  const front = mat === L.frontMat;
  if (!front && mat !== L.backMat) return null;
  const entry = texCache.get(mat), g = hit.object.geometry;
  const attr = g.attributes[['uv', 'uv1', 'uv2'][entry?.channel || 0]] || g.attributes.uv;
  if (!attr) return null;
  const pos = g.attributes.position, { a, b, c } = hit.face;
  hit.object.worldToLocal(localHit.copy(hit.point));
  const uv = THREE.Triangle.getInterpolation(localHit, triA.fromBufferAttribute(pos, a), triB.fromBufferAttribute(pos, b), triC.fromBufferAttribute(pos, c),
    new THREE.Vector2().fromBufferAttribute(attr, a), new THREE.Vector2().fromBufferAttribute(attr, b), new THREE.Vector2().fromBufferAttribute(attr, c), new THREE.Vector2());
  return { id: (front ? L.front : L.back).id, u: entry?.mirror ? 1 - uv.x : uv.x, v: 1 - uv.y };
}

// ---- the shelf of books beside the table (the full library view only) ------------------------------
let shelf = null, camGlide = null;
// A book opened by its address (the front door, the catalogue, a link) is first seen from the room, and the reader
// comes down to it once the table is ready.
if (!bookFirst && !wide && !EMBED && !letter && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const from = MOGILA ? { p: [2.6, 5.6, 16.5], q: [0, 4.6, -1.8], fov: 67 } : { p: [1.3, 2.8, 6.9], q: [0, .85, 0], fov: 63 };
  const glide = camGlide = { t0: Infinity, p0: new THREE.Vector3().fromArray(from.p), q0: new THREE.Vector3().fromArray(from.q),
    p1: camera.position.clone(), q1: controls.target.clone(), f0: from.fov, f1: camera.fov };
  const go = () => { if (camGlide === glide && glide.t0 === Infinity) glide.t0 = performance.now() + 350; };
  if (window.__libraryTableReady) go(); else document.addEventListener('library-table-ready', go, { once: true });
  setTimeout(go, 6000);
}
// The site's name board, only in the Mogiła library: the Ẓāhirīya and the Sultan Hasan iwan are places of burial
// and prayer, and carry no sign of ours.
if (MOGILA && !SULTANHASAN && !DESK) Promise.resolve(roomReady).then(() => Promise.all([import('./wordmark-sign.js'), import('./mogila/scene.js')]))
  .then(([{ addWordmarkSign }, { SIGN }]) => addWordmarkSign(scene, { ...SIGN, camera, anisotropy: maxAniso }))
  .then(sign => { tickers.push(now => sign.update(now)); window.__sign = sign; redraw = true; })
  .catch(error => console.warn('The name board could not be placed.', error));
// A room that lights itself for the hour (sultanhasan/scene.js: scene.userData.daylight) turns the table book's
// lights the same way, so the book is shaded as the room is: its sun from the same side, as warm, as strong.
Promise.resolve(roomReady).then(() => {
  const d = scene.userData.daylight; if (!d) return;
  const reach = sun.position.length();
  sun.position.copy(d.dir).multiplyScalar(reach);
  if (sun.position.y < .6 * reach) sun.position.setY(.6 * reach);   // keep the book's shadow on the table
  sun.color.copy(d.sunColor); sun.intensity = 2.2 * Math.max(.08, d.sunIntensity / 1.35);
  sky.color.copy(d.sky); sky.groundColor.copy(d.ground); sky.intensity = .55 + .35 * d.day;
  fill.intensity = .35 * (.4 + .6 * d.day);
  if (d.lamp > .5) { sun.color.set(0xffc27a); sun.intensity = 1.1 * d.lamp; }   // at night the lamplight shades the book
  renderer.shadowMap.needsUpdate = true; redraw = true;
}).catch(() => {});
// The Ẓāhirīya's daylight (atmosphere.js): the sun stands high over Damascus and comes in through the south
// windows, a little from the east; its shafts cross the air to the floor, and the glazing looks out on the sky and
// the street. The book's own sun is turned to come from the same side, so its shadow falls the same way.
if (useStage && !MOGILA) Promise.resolve(roomReady).then(async () => {
  if (!atmos) return;
  const { dressWindows } = await import('./atmosphere.js');
  const south = new THREE.Vector3(-.85, 0, .52), east = new THREE.Vector3(-.52, 0, -.85);
  const dir = south.multiplyScalar(.75).addScaledVector(east, .25).add(new THREE.Vector3(0, -.62, 0)).normalize();
  atmos.setWindows(atmos.findWindows(scene, new THREE.Vector3(0, 5, 0)));
  atmos.setSun(dir, new THREE.Color(1, .9, .74), 1);
  dressWindows(scene, { sunDir: dir });
  const reach = sun.position.length();
  sun.position.copy(dir).multiplyScalar(-reach);
  renderer.shadowMap.needsUpdate = true; redraw = true;
}).catch(error => console.warn('daylight', error));
// footsteps while the visitor walks (fly mode, the flight in); softer over the rugs near the table
if (soundMod) { const w = soundMod.walker(camera); tickers.push(now => (fly?.active || document.body.classList.contains('intro')) ? w(now) : false); }
// Each room lit as its place: Kraków's grey northern daylight (the candle on the table does the rest); Damascus's
// high hard sun is set with its windows above; Cairo lights itself for the hour.
if (stage && MOGILA && !SULTANHASAN) {
  sun.color.set(0xdfe6ef); sun.intensity = 1.35; sky.color.set(0xd6dde6); sky.groundColor.set(0x2b2520); sky.intensity = .95; fill.intensity = .45;
  atmos?.set('vignette', .26);
}
// The reader's things beside the book and the light it is read by (props.js); a candle in Kraków.
if (stage) Promise.resolve(roomReady).then(async () => {
  const { addProps, addReadingLight, addRelief } = await import('./props.js');
  if (!MOGILA) setTimeout(() => { addRelief(scene, { skip: new Set([root]) }); redraw = true; }, 1500);   // the room's surfaces catch the light
  const room = SULTANHASAN ? 'sultanhasan' : MOGILA ? 'mogila' : 'zahiriyya';
  const night = (scene.userData.daylight?.lamp || 0) > .5;
  addReadingLight(scene, { strength: (room === 'mogila' ? .7 : room === 'sultanhasan' ? .8 : .55) * (night ? 1.8 : 1), scale: Math.max(1, S) });
  if (!LETTER) {
    const p = addProps({ scene, room, bookHalfWidth: WB * S, finish: FINISH, rtl: !LTR });
    if (p.flicker) tickers.push(p.flicker);
  }
  renderer.shadowMap.needsUpdate = true; redraw = true;
}).catch(error => console.warn('props', error));
// the Sultan Hasan model has no bookcase (nothing documents the complex's library): its lent books lie flat on a
// second reading table (sultanhasan/scene.js), with no label or sign
const shelfReady = (!EMBED || MOGILA) && Promise.resolve(roomReady).then(() => Promise.all([import('./shelf.js'),
  SULTANHASAN ? import('./sultanhasan/scene.js') : MOGILA ? import('./mogila/scene.js') : null])).then(([{ addShelf }, room]) => addShelf({
  layout: room?.sultanHasanShelfLayout ?? room?.mogilaShelfLayout ?? null, look: SULTANHASAN ? 'table' : MOGILA ? 'scan' : 'room',
  world: scene, camera, element: el, current: BOOK, tableBook: root, anisotropy: maxAniso,
  active: () => wide && !referenceView,
  onTake: id => { const u = new URL(bookURL(id)); u.searchParams.set('view', 'book'); goBook(u.href); },
  onReadCurrent: () => glideToReading(),
  onStart: () => {   // follow the book from the shelf to the table
    fly?.stop();
    camGlide = { t0: performance.now(), p0: camera.position.clone(), q0: controls.target.clone(),
      p1: new THREE.Vector3(1.2, 3.9, 4.4), q1: new THREE.Vector3(0, 0, -.4) };
  },
})).then(s => {
  shelf = s; window.__shelf = s; redraw = true;
  if (!s) return;
  $('shelfView').hidden = false;
  if (params.get('view') === 'shelf') goToShelf();
}).catch(error => console.error(error));
// Stand in front of the shelf (the library view, looking at the bookcase).
function goToShelf(bay = 0) {
  if (!shelf) return;
  if (!wide || referenceView) { wide = true; referenceView = null; resetView(); }
  const v = shelf.viewpoint(bay), flying = fly?.active || (!MOGILA && !!fly);
  fly?.stop();
  camera.clearViewOffset(); camera.fov = 60; camera.updateProjectionMatrix();
  camera.position.copy(v.position); controls.target.copy(v.target);
  controls.maxDistance = Math.max(controls.maxDistance, 26);
  controls.update();
  if (flying) fly.start();
  redraw = true;
}
$('shelfView').onclick = () => goToShelf();
if (bookFirst) {
  $('shelfView').hidden = false;
  const roomButtons = document.querySelectorAll('#libraryView, #fly, #shelfView, [data-angle]');
  async function loadRoom(event) {
    event.stopImmediatePropagation();
    const button = event.currentTarget;
    for (const b of roomButtons) b.disabled = true;
    const status = document.createElement('div');
    status.setAttribute('role', 'status');
    status.className = 'glass';
    status.style.cssText = 'position:fixed;top:45%;left:50%;transform:translateX(-50%);padding:1em;z-index:40';
    status.textContent = 'Loading the room…';
    document.body.append(status);
    try {
      requestRoom();
      await roomReady;
      if (button === $('shelfView')) await shelfReady;
      for (const b of roomButtons) b.removeEventListener('click', loadRoom, true);
      status.remove();
    } catch (error) {
      console.error(error);
      status.textContent = 'Room unavailable. Reload to try again.';
      setTimeout(() => status.remove(), 4000);
      return;
    } finally {
      for (const b of roomButtons) b.disabled = false;
    }
    button.click();
  }
  for (const b of roomButtons) b.addEventListener('click', loadRoom, true);
}
// From the catalogue: go to the bay where the book stands, then take it down.
function fetchFromShelf(id) {
  const m = shelf?.books.find(b => b.userData.entry.id === id && b.visible);
  if (!m) { goBook(bookURL(id)); return; }
  goToShelf(m.userData.bay);
  setTimeout(() => shelf.take(id), 900);
}
// The catalogue (catalogue.js): every book, with the shelf's books fetched from the shelf and the rest opened.
shelfList.then(async list => {
  if (!bookFirst) await Promise.resolve(roomReady).catch(() => null);
  const button = $('catalogueBtn');
  if (!list.length || !button) return;
  await new Promise(r => setTimeout(r, 0));
  const [{ addCatalogue }, { loadStacks }] = await Promise.all([import('./catalogue.js'), import('./genbook.js')]);
  list = [...list, ...await loadStacks()];   // the open shelf's books and the closed stacks
  addCatalogue({ list, button, current: BOOK, quiet: !MOGILA || SULTANHASAN,
    onShelf: id => !!shelf?.books.some(b => b.userData.entry.id === id && b.visible),
    fetchFromShelf, open: id => { const u = new URL(bookURL(id)); u.searchParams.set('view', 'book'); goBook(u.href); } });
  // guided tours: a stop opens its book at its first figure, from the shelf if it stands there
  const { addTours } = await import('./tour.js');
  addTours({ button: $('toursBtn'), list, params, current: BOOK, go: (id, tour, stop) => {
    params.set('tour', tour); params.set('stop', String(stop));
    tourOpen = id === 'ljs51' || id === 'voynich' ? null : 2;
    if (shelf?.books.some(b => b.userData.entry.id === id && b.visible) && id !== BOOK) fetchFromShelf(id);
    else { const u = new URL(bookURL(id)); u.searchParams.set('view', 'book'); goBook(u.href); }
  } });
}).catch(error => console.error(error));

// opening to start at (?open=N: N leaves already turned)
const OPEN = openingFor(N);
setOpening(letter ? 0 : OPEN);
// a letter arrives folded; a tour or a link to an opening (?open=N, N leaves of the bound form) opens it at its first page
if (letter) { letterReady = true; letterGo(OPEN ? Math.min(letter.steps, Math.max(1, OPEN - 1)) : 0, false); }
// The reader, page grid, text, search, compare and leaf tools (tools.js) drive the book through this.
window.bookViewer = {
  N, BASE, rtl: !LTR, book: BOOK, aspect: W,
  pages: leaves.map((L, i) => ({ front: L.front, back: L.back, board: isBoard(i) })),
  get current() { return current; },
  goTo, forward, backward,
  jump(c) { setOpening(Math.max(0, Math.min(N, c))); },
  annotate(painter) { annotator = painter; annotationVersion++; redraw = true; },
  repaint() { annotationVersion++; redraw = true; },
  onPick: null,
};
// ⓘ opens the title card's details; on phones, More opens the dock's other buttons (and the book tools) as a sheet
for (const [btn, box] of [['infoBtn', document.querySelector('header')], ['moreBtn', $('dock')]]) {
  const b = $(btn); if (!b || !box) continue;
  b.onclick = () => { const open = box.classList.toggle('open'); b.setAttribute('aria-expanded', String(open)); if (btn === 'moreBtn') label('moreBtn', open ? 'Less' : 'More'); };
}
{
  const phone = matchMedia('(max-width:760px), (pointer:coarse) and (max-width:1024px)');
  const dock = $('dock'), more = $('dockMore');
  const home = dock ? [...dock.children] : [];          // the dock's own order, restored on a wide screen
  const place = () => {
    if (!dock || !more) return;
    const tools = $('toolrow');                          // the book tools (tools.js) join the sheet on a phone
    if (phone.matches) { for (const b of home) { if (b.classList?.contains('sec')) more.append(b); } if (tools) more.append(tools); }
    else { for (const b of home) dock.insertBefore(b, more); if (tools) $('bar').insertBefore(tools, $('room-load-status')); dock.classList.remove('open'); $('moreBtn')?.setAttribute('aria-expanded', 'false'); }
  };
  place(); phone.addEventListener('change', place);
  addEventListener('load', place); setTimeout(place, 1500);
  // a choice in the sheet closes it
  more?.addEventListener('click', e => { if (e.target.closest('.dk') && dock.classList.contains('open')) $('moreBtn').click(); });
}
// Help: how to use the room, and its keys
{
  const help = $('helpBtn'), sheet = $('helpSheet');
  if (help && sheet) {
    help.onclick = () => { sheet.hidden = !sheet.hidden; help.setAttribute('aria-expanded', String(!sheet.hidden)); help.setAttribute('aria-pressed', String(!sheet.hidden)); };
    addEventListener('pointerdown', e => { if (!sheet.hidden && !sheet.contains(e.target) && !help.contains(e.target)) help.click(); });
  }
}
// Keys for the room (the book tools in tools.js have their own: R, O, /, G, C, L, F, B, ?, T, S, D, M)
addEventListener('keydown', e => {
  if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey || e.target.closest?.('input, textarea, select, [contenteditable]')) return;
  if (fly?.active && e.key.toLowerCase() !== 'v') return;   // V still sits the reader down at the book
  const press = id => { const b = $(id); if (b && !b.hidden && b.offsetParent !== null || b && !b.hidden && b.closest('#dockMore')) { b.click(); e.preventDefault(); } };
  const k = e.key.toLowerCase();
  if (k === 'h') press('shelfView');
  else if (k === 'k') press('catalogueBtn');
  else if (k === 'x') press('readingBtn');
  else if (k === 'j') press('toursBtn');
  else if (k === 'u') press('unfold');
  else if (k === 'v') press(wide && !EMBED ? 'focusBook' : 'libraryView');
  else if (k === 'e' && !EXT) press('translation-toggle');
  else if (k === '0') press('reset');
  else if (e.key === 'Escape' && !$('helpSheet')?.hidden) $('helpBtn').click();
});
dispatchEvent(new Event('book-ready'));
// Deciphering at the table (reading.js): the write-up's texts beside the book, its key, and a key sheet on the table
{
  const slug = config?.slug || (BOOK === 'ljs51' ? 'qaysarani1350' : null);
  if (slug) import('./reading.js').then(({ addReading }) => addReading({ slug, button: $('readingBtn'), THREE, scene, camera, element: renderer.domElement,
    onPanel: px => { panelShift = px; applyPanelShift(); document.documentElement.style.setProperty('--sidew', `${px}px`); },
    S, redraw: () => { redraw = true; }, embedded: EMBED && !MOGILA && !DESK })).catch(error => console.error(error));
}
book.position.x = MX * (OPEN === 0 ? W / 2 : OPEN === N ? -W / 2 : 0);

// ---- loop ---------------------------------------------------------------------------------------------
let onScreen = true;
new IntersectionObserver(es => {
  onScreen = es[0].isIntersecting;
  if (onScreen) redraw = true;
}).observe(el);
el.addEventListener('webglcontextrestored', () => { dirty = true; });
let lastFrame = 0, slowFrames = 0, drewLast = false;
// while the front door (frontdoor.js) covers the room, the room goes on loading but is not drawn again after a few
// frames: the sheet over it stays quick to use, and a click on it is answered at once
let doorEl = null, underDoor = 0;
const doorOpen = () => { if (!doorEl?.isConnected) doorEl = document.getElementById('frontdoor'); return !!doorEl && !doorEl.hidden; };
function frame(now) {
  requestAnimationFrame(frame);
  if (!onScreen) return;
  const raw = now - lastFrame, dt = Math.min(.1, raw / 1000); lastFrame = now;
  // Step the supersampling down while consecutive drawn frames take longer than about 30 fps.
  if (drewLast && renderScale > 1 && QUALITY !== 'high') {
    slowFrames = raw > 34 ? slowFrames + 1 : Math.max(0, slowFrames - 2);
    if (slowFrames > 45) { renderScale = Math.max(1, renderScale - .2); slowFrames = 0; renderer.setPixelRatio(pixelRatio()); resize(); }
  }
  // at the screen's own resolution and still slow: the air and lens step down too (atmosphere.js goLite)
  else if (drewLast && atmos && !atmos.lite && QUALITY !== 'high' && !EMBED) {
    slowFrames = raw > 40 ? slowFrames + 1 : Math.max(0, slowFrames - 2);
    if (slowFrames > 90) { atmos.goLite(); slowFrames = 0; }
  }
  for (const L of foldLeaves) {
    const F = L.fx;
    if (F.u !== F.target) { F.u += Math.sign(F.target - F.u) * Math.min(Math.abs(F.target - F.u), dt / (.9 + .45 * F.depth)); dirty = true; if (F.u === F.target) refreshPending = true; }
  }
  if (foldView) {   // ease the camera out to take in the unfolded sheet, and back
    const goal = foldView.back ? foldView.from : foldView.target;
    const dist = foldView.back ? 1 : foldView.k;
    controls.target.lerp(goal, .07);
    const want = foldView.offset.clone().multiplyScalar(dist);
    const cur = camera.position.clone().sub(controls.target);
    cur.lerp(want, .07); camera.position.copy(controls.target).add(cur);
    controls.maxDistance = Math.max(controls.maxDistance, want.length() * 1.3);
    redraw = true;
    if (foldView.back && controls.target.distanceTo(goal) < .002) foldView = null;
  }
  let settled = false;
  for (const L of leaves) {
    if (!L.anim || L.dragging) continue;
    const a = L.anim, x = Math.max(0, Math.min(1, (now - a.start) / a.dur));
    L.t = a.from + (a.to - a.from) * ease(x);
    if (x >= 1) { L.t = a.to; L.anim = null; settled = true; }
    dirty = true;
  }
  if (settled || refreshPending) {
    refresh();
    refreshPending = false;
    dirty = true;
  }
  const c = drag ? turnedCount() : current;
  const goalX = MX * (c === 0 ? W / 2 : c === N ? -W / 2 : 0);
  const shift = goalX - book.position.x;
  if (dirty || shift) {
    if (dirty) reshapeAll();
    book.position.x = Math.abs(shift) < .0001 ? goalX : book.position.x + shift * .08;
    renderer.shadowMap.needsUpdate = true;
    redraw = true;
    dirty = false;
  }
  if(fly?.active){fly.update(now);redraw=true;}else controls.update();   // fly mode moves the camera without OrbitControls' change event; the embedded loop only draws on redraw
  if (shelf?.update(now)) redraw = true;
  if (letter) {
    if (letter.update(now, dt)) { renderer.shadowMap.needsUpdate = true; redraw = true; letter.settledAt = now; }
    else if (letter.settledAt && now - letter.settledAt > 250) { letter.settledAt = 0; letter.sharpen(); }
  }
  for (const tick of tickers) if (tick(now)) redraw = true;   // the name board's decipherment
  if (camGlide) {
    const k = Math.max(0, Math.min(1, (now - camGlide.t0) / 1700)), e = ease(k);
    camera.position.lerpVectors(camGlide.p0, camGlide.p1, e);
    if (camGlide.f1) { camera.fov = camGlide.f0 + (camGlide.f1 - camGlide.f0) * e; camera.updateProjectionMatrix(); }
    controls.target.lerpVectors(camGlide.q0, camGlide.q1, e);
    camera.lookAt(controls.target);
    redraw = true;
    if (k === 1) camGlide = null;
  }
  serviceTextures();
  updateDetails(now);
  if (translationEnabled) updateTranslations();
  if (annotator || annotated.size) updateAnnotations();
  if (!shadersReady || roomBuilding) { redraw = true; return; }   // hold the last frame during room construction
  if (doorOpen()) { if (++underDoor > 3) { drewLast = false; lastFrame = now; return; } } else underDoor = 0;
  drewLast = redraw || (!EMBED && !deskOnly);
  if (!drewLast) return;
  redraw = false;
  if (atmos) {
    atmos.setFocus(camera.position.distanceTo(controls.target), wide || fly?.active ? 0 : 1);   // reading: the room behind softens
    atmos.render(); return;
  }
  renderer.setRenderTarget(roomBuffer || null);
  renderer.render(scene, camera);
  if (roomBuffer) {
    renderer.setRenderTarget(null);
    renderer.render(displayScene, displayCamera);
  }
}
// Compile every shader the first view needs before drawing it, off the main thread where the browser allows
// (KHR_parallel_shader_compile): a first synchronous draw of the room used to block the page for seconds.
var shadersReady = false;
setTimeout(() => { pageShown = true; liftVeil(); }, 15000);   // a page picture that failed to load must not keep the veil up
const shadersDone = () => { if (shadersReady) return; shadersReady = true; redraw = true; liftVeil(); };
if (bookFirst && !LETTER) serviceTextures();
{
  const previousTarget = renderer.getRenderTarget();
  renderer.setRenderTarget(atmos?.target || roomBuffer || null);   // the target the frames draw into decides the shader variants
  renderer.compileAsync(scene, camera).then(shadersDone, shadersDone);
  renderer.setRenderTarget(previousTarget);
}
setTimeout(shadersDone, 12000);   // never hold the page longer than this
// The room's own model arrives later (a glb, or the captured reflections): hold the last frame while its shaders
// compile in the same way, instead of drawing it with a blocking compile.
const compiledOnce = new Promise(done => { const t = setInterval(() => { if (shadersReady) { clearInterval(t); done(); } }, 50); });
Promise.all([Promise.resolve(roomReady), compiledOnce]).then(() => {
  shadersReady = false;
  const resume = () => { if (shadersReady) return; shadersReady = true; redraw = true; renderer.shadowMap.needsUpdate = true; liftVeil(); };
  setTimeout(resume, 8000);
  const previousTarget = renderer.getRenderTarget();
  try {
    renderer.setRenderTarget(atmos?.target || roomBuffer || null);
    renderer.compileAsync(scene, camera).then(resume, resume);
  } catch (error) { console.warn('room shaders: compiled on first draw', error); resume(); }
  finally { renderer.setRenderTarget(previousTarget); }
}).catch(() => {});
requestAnimationFrame(frame);
// the flight in, once the room is drawn, the first page has its picture and the front door (if any) is closed
if (introPlan) (async () => {
  await Promise.resolve(roomReady).catch(() => {});
  if (!window.__libraryTableReady) await new Promise(r => document.addEventListener('library-table-ready', r, { once: true }));
  await new Promise(r => setTimeout(r, 300));
  const door = document.getElementById('frontdoor');
  if (door && !door.hidden) await new Promise(r => { const mo = new MutationObserver(() => { if (door.hidden || !door.isConnected) { mo.disconnect(); r(); } }); mo.observe(door, { attributes: true }); mo.observe(document.body, { childList: true }); });
  const ray = new THREE.Raycaster();
  const raycast = (o, d) => { ray.set(o, d); ray.far = 60; const hit = ray.intersectObjects(scene.children.filter(c => c !== root && !c.isLight), true).find(h => h.object.visible && !h.object.isPoints);
    return hit ? hit.distance : 60; };
  stage.playIntro(introPlan, { THREE, camera, controls, raycast, tickers, redraw: () => { redraw = true; },
    onEnd: () => { introPending = false; if (readAfterIntro && wide && !referenceView) glideToReading(); } });
})();
