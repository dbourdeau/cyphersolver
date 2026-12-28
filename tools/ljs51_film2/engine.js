// Engine of the LJS 51 film: pages with highlights, sign cut-outs, trees, the book, the wall of signs, and the 2D layer.
import * as THREE from '/docs/library/vendor/three.module.min.js';
export { THREE };
export const W = 1920, H = 1080, PW = 1.8, PH = 2.6;
export const GOLD = [1.0, .74, .32], RED = [.95, .30, .20], INK = [.13, .09, .07], CREAM = [1, .95, .84];
export const css = (c, a = 1) => `rgba(${c.map(v => Math.round(v * 255)).join(',')},${a})`;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
export const lerp = (a, b, u) => a + (b - a) * u;
export const mixc = (a, b, u) => a.map((v, i) => lerp(v, b[i], u));
export const back = u => { u = clamp(u); const c = 1.4; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2; };
export const out = u => 1 - (1 - clamp(u)) ** 3;
export const rnd = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

export const cv = document.getElementById('c'); cv.width = W; cv.height = H;
export const g = cv.getContext('2d', { willReadFrequently: false });
export const R = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(W, H, false); R.setClearColor(0, 0);
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
R.toneMapping = THREE.NoToneMapping;
export const scene = new THREE.Scene();
export const cam = new THREE.PerspectiveCamera(32, W / H, .02, 80);
export const key = new THREE.SpotLight(0xffe3b8, 40, 0, .7, .7, 2);
key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -.0004; key.shadow.normalBias = .004; key.shadow.radius = 5;
key.shadow.camera.near = .5; key.shadow.camera.far = 20;
export const amb = new THREE.HemisphereLight(0xfff0dc, 0x3a2a1c, 1.1);
export const rim = new THREE.DirectionalLight(0x8fb0ff, .25); rim.position.set(-3, 2, 2);
scene.add(key, key.target, amb, rim);
export function light(pos, tgt, i = 40, a = 1.1) { key.position.set(...pos); key.target.position.set(...tgt); key.target.updateMatrixWorld(); key.intensity = i; amb.intensity = a; }
export function look(pos, tgt, fov = 32, up = [0, 1, 0], roll = 0) {
  cam.position.set(...pos); cam.up.set(...up); cam.fov = fov; cam.lookAt(...tgt); if (roll) cam.rotateZ(roll);
  cam.updateProjectionMatrix(); cam.updateMatrixWorld();
}
const _v = new THREE.Vector3();
export function proj(p) { _v.set(p[0], p[1], p[2]).project(cam); return [(_v.x * .5 + .5) * W, (.5 - _v.y * .5) * H, _v.z]; }

const TL = new THREE.TextureLoader();
export const texs = {};
export async function tex(url, srgb = true) {
  if (texs[url]) return texs[url];
  const t = await TL.loadAsync(url); t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = 16; t.generateMipmaps = true;
  t.minFilter = THREE.LinearMipmapLinearFilter; R.initTexture(t); return texs[url] = t;
}

// ---------------------------------------------------------------- page
const allPages = [];
export function pageMaterial(t, side = THREE.FrontSide) {
  const m = new THREE.MeshStandardMaterial({ map: t, bumpMap: t, bumpScale: 1.6, roughness: .93, side, transparent: true });
  m.u = { uDim: { value: 1 }, uHL: { value: [0, 1, 2, 3, 4, 5].map(() => new THREE.Vector4()) }, uHA: { value: [0, 0, 0, 0, 0, 0] }, uClip: { value: new THREE.Vector4(-1, -1, 2, 2) }, uOp: { value: 1 }, uBlack: { value: 0 } };
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, m.u);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
      uniform float uDim,uOp,uBlack; uniform vec4 uHL[6]; uniform float uHA[6]; uniform vec4 uClip;`)
      .replace('#include <dithering_fragment>', `#include <dithering_fragment>
      vec2 q=vec2(vMapUv.x,1.-vMapUv.y); float hl=0.;
      for(int i=0;i<6;i++){vec4 b=uHL[i]; vec2 e=smoothstep(b.xy-vec2(.012,.010),b.xy+vec2(.008,.006),q)*(1.-smoothstep(b.zw-vec2(.008,.006),b.zw+vec2(.012,.010),q)); hl=max(hl,e.x*e.y*uHA[i]);}
      float jag=.004*sin(q.x*61.)+.003*sin(q.x*143.+1.)+.002*sin(q.x*317.);
      float cl=smoothstep(uClip.y,uClip.y+.004,q.y+jag)*(1.-smoothstep(uClip.w-.004,uClip.w,q.y+jag));
      vec3 col=gl_FragColor.rgb; float mx=max(col.r,max(col.g,col.b)); if(mx>.62) col*=(.62+.27*(1.-exp(-(mx-.62)/.27)))/mx; col*=vec3(1.,.985,.95); col=mix(col*uDim,min(col*1.06,vec3(1.)),hl);
      gl_FragColor=vec4(col*(1.-uBlack),gl_FragColor.a*uOp*cl);`);
  };
  return m;
}
const curl = (x, y) => .035 * Math.sin(x * 3 + 1) * Math.cos(y * 2.2) + .012 * Math.sin(y * 7 + x * 4);
export function makePage(t) {
  const geo = new THREE.PlaneGeometry(PW, PH, 40, 56), p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i) / PW, y = p.getY(i) / PH; p.setZ(i, curl(x, y)); }
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, pageMaterial(t)); m.receiveShadow = true; m.castShadow = true; m.visible = false; scene.add(m);
  const u = m.material.u; allPages.push(m.material);
  m.dim = v => { u.uDim.value = v; return m; }; m.op = v => { u.uOp.value = v; m.visible = v > .002; return m; };
  m.hl = (...a) => { for (let i = 0; i < 6; i++) { const h = a[i]; u.uHA.value[i] = h ? h[1] : 0; if (h) u.uHL.value[i].set(...h[0]); } return m; };
  m.clip = (a = -1, b = 2) => { u.uClip.value.set(-1, a, 2, b); return m; };
  m.at = (x, y, z = 0, rx = 0, ry = 0, rz = 0, s = 1) => { m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.scale.setScalar(s); m.updateMatrixWorld(); return m; };
  m.pt = (px, py, z = .03) => { _v.set((px - .5) * PW, (.5 - py) * PH, z + curl(px - .5, .5 - py)).applyMatrix4(m.matrixWorld); return [_v.x, _v.y, _v.z]; };
  return m;
}

// ---------------------------------------------------------------- sign cut-outs of a page
const quad = new THREE.PlaneGeometry(1, 1);
export function signSet(page, t, signs, thr = .56) {
  const n = signs.length, geo = new THREE.InstancedBufferGeometry(); geo.index = quad.index; geo.setAttribute('position', quad.attributes.position); geo.setAttribute('uv', quad.attributes.uv);
  const uvb = new Float32Array(n * 4), col = new Float32Array(n * 4); signs.forEach((s, i) => uvb.set(s.b, i * 4));
  geo.setAttribute('aB', new THREE.InstancedBufferAttribute(uvb, 4)); const cA = new THREE.InstancedBufferAttribute(col, 4); geo.setAttribute('aC', cA);
  const mat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { map: { value: t }, thr: { value: thr } },
    vertexShader: `attribute vec4 aB,aC; varying vec2 q; varying vec4 c; varying vec2 l; void main(){ l=uv; q=vec2(mix(aB.x,aB.z,uv.x),1.-mix(aB.w,aB.y,uv.y)); c=aC; gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,
    fragmentShader: `uniform sampler2D map; uniform float thr; varying vec2 q,l; varying vec4 c; void main(){ vec3 t=pow(texture2D(map,q).rgb,vec3(1./2.2)); float L=dot(t,vec3(.3,.59,.11)); float a=smoothstep(thr,thr-.2,L); vec2 e=smoothstep(vec2(0.),vec2(.05),l)*smoothstep(vec2(0.),vec2(.05),1.-l); a*=e.x*e.y*c.a; if(a<.01)discard; gl_FragColor=vec4(c.rgb,a);}`
  });
  const m = new THREE.InstancedMesh(geo, mat, n); m.frustumCulled = false; m.visible = false; m.renderOrder = 5; scene.add(m);
  const items = signs.map((s, i) => ({ ...s, i, u: (s.b[0] + s.b[2]) / 2, v: (s.b[1] + s.b[3]) / 2, w: (s.b[2] - s.b[0]) * PW, h: (s.b[3] - s.b[1]) * PH, pos: [0, 0, 0], sc: 1, rot: 0, col: GOLD, a: 0 }));
  const o = new THREE.Object3D(), qn = new THREE.Quaternion();
  const S = {
    mesh: m, items,
    home(it, z = .05) { return page.pt(it.u, it.v, z); },
    rest(a = 0, colr = INK) { for (const it of items) { it.pos = S.home(it); it.sc = page.scale.x; it.rot = 0; it.a = a; it.col = colr; } return S; },
    flush(quat) {
      m.visible = true; for (const it of items) {
        o.position.set(...it.pos); o.quaternion.copy(quat || page.quaternion); if (it.rot) o.rotateZ(it.rot); o.scale.set(it.w * it.sc, it.h * it.sc, 1); o.updateMatrix(); m.setMatrixAt(it.i, o.matrix);
        col.set([...it.col, it.a], it.i * 4);
      } m.instanceMatrix.needsUpdate = true; cA.needsUpdate = true;
    }
  };
  return S;
}
export const camQuat = () => cam.quaternion;

// ---------------------------------------------------------------- trees
// spec: {L,R,h,seed}; state per tree: base, grow, stand (0 on the page, 1 upright along +z), cr, cl (branches lit), glow, yaw
export class Trees {
  constructor(specs) {
    this.t = specs.map((s, i) => {
      const segs = [], r = k => rnd(i * 31.7 + k * 7.3 + 5), fork = s.L === 1 && s.R === 1, m = Math.max(s.L, s.R), top = fork ? .62 : 1;
      const lean = (r(1) - .5) * .05; let px = 0, pz = 0;
      for (let k = 0; k < 5; k++) { const x = lean * (k + 1) / 5 + (r(k + 40) - .5) * .012, z = (r(k + 50) - .5) * .02; segs.push({ a: [px, top * k / 5, pz], b: [x, top * (k + 1) / 5, z], r0: .033 * .8 ** k, t0: k * .1, k: 's' }); px = x; pz = z; }
      for (const side of [1, -1]) {
        const n = side > 0 ? s.R : s.L; for (let j = 0; j < n; j++) {
          const gap = Math.min(.15, .66 / m), y = fork ? .6 : .9 - gap * (n - 1 - j) - (side > 0 ? 0 : gap * .4), len = fork ? .36 : (.21 + .05 * r(j + 60)) * (1.05 - .25 * y);
          const an = fork ? .62 : .82 + (r(j + 70 + side * 9) - .5) * .16, dz = (r(j + 80 + side * 5) - .5) * .13, x0 = lean * y;
          const mid = [x0 + side * len * .55 * Math.sin(an + .12), y + len * .55 * Math.cos(an + .12), dz * .5], end = [x0 + side * len * Math.sin(an - .05), y + len * Math.cos(an - .05), dz];
          segs.push({ a: [x0, y - .01, 0], b: mid, r0: .0175, t0: .5 + j * .05, k: side > 0 ? 'r' : 'l', j }, { a: mid, b: end, r0: .014, t0: .56 + j * .05, k: side > 0 ? 'r' : 'l', j });
        }
      }
      return { ...s, segs, base: [0, 0, 0], grow: 0, stand: 1, cr: 0, cl: 0, glow: 0, yaw: 0, tone: 0 };
    });
    const n = this.t.reduce((a, t) => a + t.segs.length, 0), geo = new THREE.CylinderGeometry(.8, 1, 1, 10, 1); geo.translate(0, .5, 0);
    this.mat = new THREE.MeshStandardMaterial({ roughness: .62, metalness: .05 });
    this.mat.onBeforeCompile = s => {
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float aGl; varying float vGl;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvGl=aGl;');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vGl;').replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=diffuseColor.rgb*vGl;').replace('#include <dithering_fragment>', '#include <dithering_fragment>\nfloat mx=max(gl_FragColor.r,max(gl_FragColor.g,gl_FragColor.b)); if(mx>.7) gl_FragColor.rgb*=(.7+.26*(1.-exp(-(mx-.7)/.3)))/mx;');
    };
    this.gl = new THREE.InstancedBufferAttribute(new Float32Array(n), 1); geo.setAttribute('aGl', this.gl);
    this.mesh = new THREE.InstancedMesh(geo, this.mat, n); this.mesh.castShadow = true; this.mesh.receiveShadow = true; this.mesh.frustumCulled = false; this.mesh.visible = false; this.mesh.setColorAt(0, new THREE.Color()); scene.add(this.mesh);
  }
  flush() {
    const o = new THREE.Object3D(), a = new THREE.Vector3(), b = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), d = new THREE.Vector3(), c = new THREE.Color(); let i = 0;
    for (const t of this.t) {
      const an = t.stand * Math.PI / 2, ca = Math.cos(an), sa = Math.sin(an), cy = Math.cos(t.yaw), sy = Math.sin(t.yaw);
      const tr = (p, v) => { const x = p[0] * cy + p[2] * sy, z = -p[0] * sy + p[2] * cy, y = p[1]; return v.set(t.base[0] + x * t.h, t.base[1] + (y * ca - z * sa) * t.h, t.base[2] + (y * sa + z * ca) * t.h); };
      for (const s of t.segs) {
        const u = clamp((t.grow * 1.35 - s.t0) / .3), e = out(u); tr(s.a, a); tr(s.b, b); d.subVectors(b, a); const L = d.length(); o.position.copy(a); o.quaternion.setFromUnitVectors(up, d.normalize());
        const rr = s.r0 * t.h * (e > 0 ? .4 + .6 * e : 0); o.scale.set(rr, Math.max(1e-6, L * e), rr); o.updateMatrix(); this.mesh.setMatrixAt(i, o.matrix);
        const lit = s.k === 'r' ? clamp(t.cr - s.j) : s.k === 'l' ? clamp(t.cl - s.j) : 0, base = mixc([.045, .03, .022], [.60, .36, .13], t.tone);
        const col = mixc(base, s.k === 'r' ? [1, .50, .07] : [.95, .11, .05], lit); c.setRGB(...col); this.mesh.setColorAt(i, c); this.gl.array[i] = t.glow * t.tone * .7 + lit * .45; i++;
      }
    }
    this.mesh.instanceMatrix.needsUpdate = true; this.mesh.instanceColor.needsUpdate = true; this.gl.needsUpdate = true; this.mesh.visible = true;
  }
}

// ---------------------------------------------------------------- the book (right-to-left codex)
export class Book {
  constructor(tx) {
    this.g = new THREE.Group(); scene.add(this.g); this.g.visible = false; this.tx = tx; this.leaves = [];
    const paper = new THREE.MeshStandardMaterial({ color: 0xcbb995, roughness: 1 }), board = new THREE.MeshStandardMaterial({ color: 0x4a2c1a, roughness: .55 });
    const bx = (w, h, d, x, z, m) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, 0, z); b.castShadow = b.receiveShadow = true; this.g.add(b); return b; };
    this.black = [paper, board];
    for (const s of [1, -1]) { bx(PW + .06, PH + .1, .05, s * (PW / 2 + .05), -.245, board); for (let k = 0; k < 9; k++) bx(PW - .02 - .006 * k, PH - .01 - .008 * (k % 3), .02, s * (PW / 2 + .008 * (k % 2)), -.208 + k * .021, paper); }
    bx(.16, PH + .1, .05, 0, -.26, board);
    for (let i = 0; i < 4; i++) {
      const geo = new THREE.PlaneGeometry(PW, PH, 36, 2), f = pageMaterial(tx[0]), b = pageMaterial(tx[0], THREE.BackSide); allPages.push(f, b);
      b.onBeforeCompile = (o => s => { o(s); s.vertexShader = s.vertexShader.replace('#include <uv_vertex>', '#include <uv_vertex>\nvMapUv.x=1.-vMapUv.x; vBumpMapUv.x=1.-vBumpMapUv.x;'); })(b.onBeforeCompile);
      const mf = new THREE.Mesh(geo, f), mb = new THREE.Mesh(geo, b); mf.castShadow = mf.receiveShadow = mb.receiveShadow = true; mf.frustumCulled = mb.frustumCulled = false; this.g.add(mf, mb); this.leaves.push({ geo, f, b, mf, mb });
    }
  }
  bend(l, th, lift) { // th: 0 lies on the right, PI on the left
    const p = l.geo.attributes.position, uv = l.geo.attributes.uv, N = 37; let x = 0, z = 0; const xs = [0], zs = [0], ds = PW / 36, flat = Math.abs(Math.cos(th));
    for (let i = 1; i < N; i++) { const s = i / 36, gut = .95 * Math.exp(-s * 9) * flat * (th < Math.PI / 2 ? 1 : -1), a = th + gut + lift * Math.sin(Math.PI * s) * .9 - lift * .35; x += Math.cos(a) * ds; z += Math.sin(a) * ds; xs.push(x); zs.push(z); }
    for (let i = 0; i < p.count; i++) { const k = i % N; p.setX(i, xs[k]); p.setZ(i, zs[k] - .1 * flat); } p.needsUpdate = true; l.geo.computeVertexNormals();
  }
  // pos: opening number (float). Opening k shows verso tx[2k] on the right and recto tx[2k+1] on the left.
  set(pos) {
    this.g.visible = true; const k = Math.floor(pos), u = pos - k, e = ss(0, 1, u), L = this.leaves, T = this.tx, n = T.length;
    const put = (l, th, lift, front, bk) => { this.bend(l, th, lift); const show = (m, i) => { if (i === null) { m.visible = false; return; } m.visible = true; m.material.map = m.material.bumpMap = T[clamp(i, 0, n - 1)]; }; show(l.mf, front); show(l.mb, bk); };
    put(L[0], 0, 0, 2 * k, null);                                // right page: verso k, faces up
    put(L[1], Math.PI, 0, null, u > 0 ? 2 * k + 3 : 2 * k + 1);  // left page under the turning leaf: next recto
    if (u > 0) put(L[2], Math.PI * (1 - e) + .02 * e, Math.sin(Math.PI * u) * .55 * -1, 2 * k + 2, 2 * k + 1); else { L[2].mf.visible = L[2].mb.visible = false; }
    L[3].mf.visible = L[3].mb.visible = false;
  }
}

// ---------------------------------------------------------------- every sign in the book
export class Wall {
  constructor(t, A, flagged) {
    const n = A.n, geo = new THREE.InstancedBufferGeometry(); geo.index = quad.index; geo.setAttribute('position', quad.attributes.position); geo.setAttribute('uv', quad.attributes.uv); geo.instanceCount = n;
    const a = new Float32Array(n * 4), r = new Float32Array(n * 4), sizes = {}; A.group.forEach(q => sizes[q] = (sizes[q] || 0) + 1);
    const col = {}; let c = 0; for (let q = 0; q < A.groups.length; q++) { col[q] = c; c += Math.ceil(sizes[q] / 64) + .35; } const tot = c, seen = {};
    for (let i = 0; i < n; i++) { const q = A.group[i], w = seen[q] = (seen[q] ?? -1) + 1, f = flagged.indexOf(q); a.set([i, (col[q] + Math.floor(w / 64)) / tot, w % 64, f], i * 4); r.set([rnd(i), rnd(i + .37), rnd(i + .71), sizes[q]], i * 4); }
    geo.setAttribute('a', new THREE.InstancedBufferAttribute(a, 4)); geo.setAttribute('r', new THREE.InstancedBufferAttribute(r, 4));
    this.u = { map: { value: t }, G: { value: new THREE.Vector2(A.cols, A.rows) }, T: { value: 0 }, mode: { value: 0 }, op: { value: 1 }, dark: { value: 0 }, gather: { value: 0 }, sweep: { value: 0 }, src: { value: new THREE.Vector3() }, tw: { value: tot } };
    this.mesh = new THREE.Mesh(geo, new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: this.u, vertexShader: `
      attribute vec4 a,r; uniform vec2 G; uniform float T,mode,dark,gather,sweep,op,tw; uniform vec3 src; varying vec2 q; varying vec4 c;
      void main(){ float col=mod(a.x,G.x), row=floor(a.x/G.x); q=vec2((col+uv.x)/G.x,1.-(row+1.-uv.y)/G.y);
        // stream rising from the book
        float life=fract(r.x+T*.10*(.6+r.y)); float an=r.y*6.283+life*3.; vec3 p0=src+vec3((r.x*r.z*7.-1.8*1.0)*.0+cos(an)*(.1+life*2.6)*r.z+(r.y-.5)*2.4,(r.z-.5)*2.+sin(an)*life*.8,life*life*3.4+.02); float s0=.055+.05*r.x; float a0=smoothstep(0.,.08,life)*(1.-smoothstep(.55,1.,life))*step(r.z*r.x,.09+0.*T);
        // wall
        float th=(a.y-.5)*6.283*.92+3.14159; vec3 p1=vec3(sin(th)*8.,4.7-a.z*.147,cos(th)*8.); float bob=sin(T*.9+a.y*40.)*.03; p1.y+=bob;
        float fl=step(-.5,a.w); float m=smoothstep(0.,1.,clamp(mode*1.7-r.y*.7,0.,1.));
        vec3 P=mix(p0,p1,m); P+=vec3(sin(r.x*50.),cos(r.y*50.),sin(r.z*40.))*sin(m*3.14159)*1.1; float S=mix(s0,.15,m);
        // the seven come forward
        float g1=smoothstep(0.,1.,clamp(gather*1.5-r.z*.5,0.,1.))*fl; float ga=r.x*6.283+T*.5, gr=.42*sqrt(r.y); vec3 p2=vec3((3.-a.w)*1.12+cos(ga)*gr,.1+sin(ga)*gr*1.1,-1.2+r.z*.5); P=mix(P,p2,g1); S=mix(S,.12,g1);
        float wave=smoothstep(.12,0.,abs(a.y-sweep)); vec3 gold=vec3(1.,.74,.34); vec3 cc=mix(gold*(.45+.55*r.x),vec3(1.,.93,.75),wave); cc=mix(cc,vec3(.98,.30,.18)*(.8+.4*r.x),fl*dark);
        float al=mix(a0,.35+.65*smoothstep(sweep-.02,sweep-.0,1.-a.y+0.)*1.,m); al=mix(a0,1.,m); al*=mix(1.,mix(.10,1.,fl),dark); c=vec4(cc,al*op);
        vec4 mv=modelViewMatrix*vec4(P,1.); mv.xy+=position.xy*S; if(mode>.5&&g1<.5){ vec3 tx=normalize(vec3(cos(th),0.,-sin(th))); mv=modelViewMatrix*vec4(P-tx*position.x*S+vec3(0.,position.y*S,0.),1.);} gl_Position=projectionMatrix*mv; }`,
      fragmentShader: `uniform sampler2D map; varying vec2 q; varying vec4 c; void main(){ float a=texture2D(map,q).r*c.a; if(a<.01)discard; gl_FragColor=vec4(c.rgb,a);} `
    })); this.mesh.frustumCulled = false; this.mesh.visible = false; this.mesh.renderOrder = 4; scene.add(this.mesh);
  }
  set(o) { for (const k in o) k === 'src' ? this.u.src.value.set(...o.src) : this.u[k].value = o[k]; this.mesh.visible = true; }
}

// dust
const DN = 420, dg = new THREE.BufferGeometry(), dp = new Float32Array(DN * 3); dg.setAttribute('position', new THREE.BufferAttribute(dp, 3));
const dust = new THREE.Points(dg, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { o: { value: .5 } }, vertexShader: 'varying float d; void main(){vec4 m=modelViewMatrix*vec4(position,1.); d=-m.z; gl_PointSize=clamp(9./d,1.,16.); gl_Position=projectionMatrix*m;}', fragmentShader: 'uniform float o; varying float d; void main(){float r=length(gl_PointCoord-.5)*2.; gl_FragColor=vec4(1.,.8,.5,o*.30*smoothstep(1.,.0,r)*smoothstep(.1,.6,d));}' }));
dust.frustumCulled = false; dust.renderOrder = 9; scene.add(dust);
export function setDust(t, c, r = 2.2, o = .6) { for (let i = 0; i < DN; i++) { const f = k => ((rnd(i * 3 + k) + t * (.006 + .012 * rnd(i + k * 9)) * (k ? 1 : -1)) % 1 + 1) % 1; dp[i * 3] = c[0] + (f(0) - .5) * 2 * r; dp[i * 3 + 1] = c[1] + (f(1) - .5) * 2 * r; dp[i * 3 + 2] = c[2] + (f(2) - .5) * 2 * r; } dg.attributes.position.needsUpdate = true; dust.material.uniforms.o.value = o; }

export function hideAll() { for (const o of scene.children) if (o.isMesh || o.isGroup || o.isInstancedMesh) o.visible = false; }

// ---------------------------------------------------------------- compositing
const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const [bc, bx] = mk(480, 270), [bc2, bx2] = mk(480, 270), [tc, tx2] = mk(W, H);
const noise = [0, 1, 2, 3].map(k => { const [c, x] = mk(512, 512), d = x.createImageData(512, 512); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (rnd(i * .013 + k * 17.3) + rnd(i * .031 + k * 5.1) - 1) * 60; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return c; });
let vig; { vig = g.createRadialGradient(W / 2, H * .47, H * .42, W / 2, H * .5, W * .64); vig.addColorStop(0, 'rgba(0,0,0,0)'); vig.addColorStop(1, 'rgba(4,2,0,.72)'); }
let bgG = g.createRadialGradient(W / 2, H * .42, 60, W / 2, H * .5, W * .62); bgG.addColorStop(0, '#2b1d13'); bgG.addColorStop(.55, '#150d08'); bgG.addColorStop(1, '#070403');

export function render3d({ bloom = 1, tilt = null, bg = true } = {}) {
  g.save(); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none';
  if (bg) { g.fillStyle = bgG; g.fillRect(0, 0, W, H); }
  R.render(scene, cam); g.drawImage(R.domElement, 0, 0);
  if (tilt) { // blur away from the plane of focus
    tx2.globalCompositeOperation = 'copy'; tx2.filter = `blur(${tilt.px || 6}px)`; tx2.drawImage(cv, 0, 0); tx2.filter = 'none'; tx2.globalCompositeOperation = 'destination-in';
    const q = tx2.createLinearGradient(0, 0, 0, H); q.addColorStop(0, 'rgba(0,0,0,1)'); q.addColorStop(clamp(tilt.y - tilt.w), 'rgba(0,0,0,0)'); q.addColorStop(clamp(tilt.y + tilt.w), 'rgba(0,0,0,0)'); q.addColorStop(1, 'rgba(0,0,0,1)'); tx2.fillStyle = q; tx2.fillRect(0, 0, W, H); tx2.globalCompositeOperation = 'source-over'; g.drawImage(tc, 0, 0);
  }
  if (bloom > 0) {
    allPages.forEach(m => m.u.uBlack.value = 1); R.shadowMap.autoUpdate = false; const ki = key.intensity, ai = amb.intensity, ri = rim.intensity; key.intensity = amb.intensity = rim.intensity = 0; const dv = dust.visible; dust.visible = false;
    R.render(scene, cam); allPages.forEach(m => m.u.uBlack.value = 0); key.intensity = ki; amb.intensity = ai; rim.intensity = ri; dust.visible = dv; R.shadowMap.autoUpdate = true;
    bx.globalCompositeOperation = 'copy'; bx.drawImage(R.domElement, 0, 0, 480, 270);
    g.globalCompositeOperation = 'screen';
    for (const [b, al] of [[2.5, .55], [9, .55], [26, .5]]) { bx2.globalCompositeOperation = 'copy'; bx2.filter = `blur(${b}px)`; bx2.drawImage(bc, 0, 0); bx2.filter = 'none'; g.globalAlpha = al * bloom; g.drawImage(bc2, 0, 0, W, H); }
  }
  g.restore();
}
export function finish(frame, fade = 0) {
  g.save(); g.fillStyle = vig; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'overlay'; g.globalAlpha = .16; const n = noise[frame % 4], ox = Math.floor(rnd(frame) * 512), oy = Math.floor(rnd(frame + .5) * 512);
  for (let x = -ox; x < W; x += 512) for (let y = -oy; y < H; y += 512) g.drawImage(n, x, y); g.restore(); if (fade > 0) { g.fillStyle = `rgba(3,2,1,${fade})`; g.fillRect(0, 0, W, H); }
}

// ---------------------------------------------------------------- type
export function txt(s, x, y, { f = 'serif', px = 40, w = 400, it = false, c = CREAM, a = 1, al = 'center', glow = 0, gc = null, ls = 0, rtl = false, sh = .7 } = {}) {
  if (a <= .004) return 0; g.save(); g.globalAlpha = clamp(a); g.textAlign = al; g.textBaseline = 'middle'; g.direction = rtl ? 'rtl' : 'ltr'; g.letterSpacing = ls + 'px';
  g.font = `${it ? 'italic ' : ''}${w} ${px}px ${f === 'ar' ? 'Amiri' : f === 'ui' ? 'FilmMono' : 'FilmSerif'}`; g.fillStyle = Array.isArray(c) ? css(c) : c;
  if (glow) { g.shadowColor = css(gc || (Array.isArray(c) ? c : GOLD), .9); g.shadowBlur = glow; g.fillText(s, x, y); } else if (sh) { g.shadowColor = `rgba(0,0,0,${sh})`; g.shadowBlur = 14; }
  g.fillText(s, x, y); const m = g.measureText(s).width; g.restore(); return m;
}
export const ar = (s, x, y, o = {}) => txt(s, x, y, { f: 'ar', rtl: true, ...o });
export function shadeBox(x, y, w, h, a = .6, r = 60) { if (a <= 0) return; g.save(); g.filter = `blur(${r}px)`; g.fillStyle = `rgba(6,3,1,${a})`; g.fillRect(x, y, w, h); g.restore(); }
export function line(x0, y0, x1, y1, c = GOLD, a = 1, w = 2) { g.save(); g.globalAlpha = clamp(a); g.strokeStyle = css(c); g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); g.restore(); }
