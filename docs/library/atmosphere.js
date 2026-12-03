// The room's air and lens (docs/library/): what the scene is drawn through before it reaches the screen.
// book.js draws the room into a half-float buffer with its depth; this module then adds, in one chain of passes:
//  - shade where surfaces meet (ambient occlusion from the depth buffer: corners, joints, the book on the table);
//  - sunlight through the room's real windows: shafts in the air, marched through the depth buffer so they stop at
//    the floor and the furniture, and the patches they leave on what they fall on (a window is any mesh whose
//    material carries userData.window, or the room's own list);
//  - glow round what is brighter than white (window glass, sunlit marble);
//  - depth of field while reading: the book sharp, the room behind it soft;
//  - tone mapping, a faint vignette and film grain.
// Units are the book's (one unit = 18 cm), which every room shares. ?post=off draws the room plainly.
import * as THREE from 'three';

const TRI = (() => {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3));
  return g;
})();
const VERT = `varying vec2 vUv; void main(){ vUv = position.xy * .5 + .5; gl_Position = vec4(position.xy, 0., 1.); }`;
const MAX_SHAFTS = 6;

function pass(fragmentShader, uniforms, extra = {}) {
  const m = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader, uniforms, depthTest: false, depthWrite: false, ...extra });
  const mesh = new THREE.Mesh(TRI, m); mesh.frustumCulled = false;
  const scene = new THREE.Scene(); scene.add(mesh);
  return { m, scene, u: m.uniforms };
}
const target = (w, h, extra = {}) => new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter,
  magFilter: THREE.LinearFilter, depthBuffer: false, ...extra });

// view-space position from the depth buffer
const VIEWPOS = `
  uniform sampler2D tDepth; uniform mat4 projInv;
  vec3 viewPos(vec2 uv){ float d = texture2D(tDepth, uv).x; vec4 p = projInv * vec4(uv * 2. - 1., d * 2. - 1., 1.); return p.xyz / p.w; }`;

// ---- shade and sunlight, at reduced size: R = how open the point is (1 = unshaded), G = light in the air,
// B = how much direct sun the surface there gets
const AO_FRAG = `
  varying vec2 vUv; ${VIEWPOS}
  uniform vec2 res; uniform mat4 proj; uniform float time; uniform mat4 viewInv;
  uniform int nShaft; uniform vec3 sC[${MAX_SHAFTS}]; uniform vec3 sU[${MAX_SHAFTS}]; uniform vec3 sV[${MAX_SHAFTS}]; uniform vec3 sN[${MAX_SHAFTS}];
  uniform vec3 sunDir; uniform float shaftLen; uniform float airK; uniform vec3 camPos;
  float hash(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
  float noise3(vec3 p){ vec3 i = floor(p), f = fract(p); f = f*f*(3.-2.*f);
    float n = dot(i, vec3(1., 57., 113.));
    vec4 a = fract(sin(vec4(n, n+1., n+57., n+58.)) * 43758.5453), b = fract(sin(vec4(n+113., n+114., n+170., n+171.)) * 43758.5453);
    vec4 m = mix(a, b, f.z); vec2 k = mix(m.xy, m.zw, f.y); return mix(k.x, k.y, f.x); }
  // how far inside a sunlit shaft a world point is (0 outside), and its distance from the window
  float shaft(vec3 p, out float along){
    float best = 0.; along = 0.;
    for (int i = 0; i < ${MAX_SHAFTS}; i++) {
      if (i >= nShaft) break;
      float d = dot(p - sC[i], sN[i]); if (d <= 0.) continue;
      float t = d / max(dot(sunDir, sN[i]), .05);
      if (t > shaftLen) continue;
      vec3 q = p - sunDir * t - sC[i];
      float a = abs(dot(q, normalize(sU[i]))) / length(sU[i]), b = abs(dot(q, normalize(sV[i]))) / length(sV[i]);
      float edge = .04 + .05 * min(t / 12., 1.);                 // the shaft's edge softens as it goes
      float k = (1. - smoothstep(1. - edge, 1. + edge, a)) * (1. - smoothstep(1. - edge, 1. + edge, b));
      // the glazing bars throw their shadows down the shaft: every 2 units across, 1.5 up, softening with distance
      vec2 g = vec2(dot(q, normalize(sU[i])) / 2., dot(q, normalize(sV[i])) / 1.48);
      vec2 f = abs(fract(g) - .5) * 2.;
      float soft = .06 + .25 * min(t / 30., 1.);
      k *= mix(.3, 1., 1. - smoothstep(.9 - soft, .9 + soft, f.x));
      k *= mix(.4, 1., 1. - smoothstep(.92 - soft, .92 + soft, f.y));
      k *= 1. - smoothstep(shaftLen * .55, shaftLen, t);
      if (k > best) { best = k; along = t; }
    }
    return best;
  }
  void main(){
    if (texture2D(tDepth, vUv).x >= .99999) { gl_FragColor = vec4(1., 0., 0., 1.); return; }   // nothing drawn there: sky
    vec3 P = viewPos(vUv);
    float depth = -P.z;
    vec2 px = 1. / res;
    // the surface normal from the nearer neighbours (no halo at silhouettes)
    vec3 pr = viewPos(vUv + vec2(px.x, 0.)), pl = viewPos(vUv - vec2(px.x, 0.));
    vec3 pu = viewPos(vUv + vec2(0., px.y)), pd = viewPos(vUv - vec2(0., px.y));
    vec3 dx = abs(pr.z - P.z) < abs(pl.z - P.z) ? pr - P : P - pl;
    vec3 dy = abs(pu.z - P.z) < abs(pd.z - P.z) ? pu - P : P - pd;
    vec3 N = normalize(cross(dx, dy));
    // shade: a spiral of samples whose reach grows with distance, so a page's edge and a vault's corner both show
    float radius = clamp(depth * .07, .07, 3.2);
    float pr0 = radius * proj[1][1] / depth * .5;                // the reach in screen units
    float ao = 0.; float ang = hash(gl_FragCoord.xy) * 6.2832;
    for (int i = 0; i < 12; i++) {
      float f = (float(i) + .5) / 12.;
      float a = ang + float(i) * 2.39996;
      vec2 o = vec2(cos(a), sin(a)) * pr0 * f;
      vec3 S = viewPos(vUv + o) - P;
      float l = length(S);
      ao += max(0., dot(N, S / max(l, 1e-4)) - .1) * (1. - smoothstep(radius * .5, radius, l));
    }
    ao = clamp(1. - ao / 12. * 3.2, 0., 1.); ao = ao * ao * (3. - 2. * ao);
    // sunlight: march the air from the eye to the surface
    vec3 W = (viewInv * vec4(P, 1.)).xyz;
    float air = 0.;
    #ifndef LITE
    if (nShaft > 0) {
      vec3 ray = W - camPos; float L = min(length(ray), 120.); ray = normalize(ray);
      float jit = hash(gl_FragCoord.xy + fract(time) * 31.);
      const int STEPS = 28;
      float dt = L / float(STEPS);
      for (int i = 0; i < STEPS; i++) {
        vec3 p = camPos + ray * dt * (float(i) + jit);
        float al; float k = shaft(p, al);
        if (k > 0.) air += k * (.55 + .9 * noise3(p * .35 + vec3(0., time * .05, time * .03))) * exp(-al / 26.);
      }
      air *= dt * airK;
    }
    #endif
    float al; float sun = shaft(W + vec3(0., .02, 0.), al);
    vec3 Nw = normalize((viewInv * vec4(N, 0.)).xyz);
    sun *= max(0., dot(Nw, -sunDir)) * exp(-al / 40.);
    gl_FragColor = vec4(ao, air, sun, 1.);
  }`;

// blur that keeps to its own surface (a depth weight), in one direction at a time
const BLUR_FRAG = `
  varying vec2 vUv; ${VIEWPOS}
  uniform sampler2D tSrc; uniform vec2 dir;
  void main(){
    float z0 = viewPos(vUv).z; vec4 sum = vec4(0.); float wsum = 0.;
    for (int i = -4; i <= 4; i++) {
      vec2 uv = vUv + dir * float(i);
      float w = exp(-float(i*i) / 10.) * exp(-abs(viewPos(uv).z - z0) / max(.02 * abs(z0), .04));
      vec4 s = texture2D(tSrc, uv);
      sum += vec4(s.r * w, s.g * exp(-float(i*i) / 10.), s.b * w, 0.); wsum += w;
    }
    float gw = 0.; for (int i = -4; i <= 4; i++) gw += exp(-float(i*i) / 10.);
    gl_FragColor = vec4(sum.r / wsum, sum.g / gw, sum.b / wsum, 1.);
  }`;

// the glow chain: a 13-tap downsample and a tent upsample (as in the usual physically based bloom)
const DOWN_FRAG = `
  varying vec2 vUv; uniform sampler2D tSrc; uniform vec2 texel; uniform float first; uniform float fireflies;
  vec3 s(vec2 o){ return texture2D(tSrc, vUv + o * texel).rgb; }
  void main(){
    vec3 a = s(vec2(-2,2)), b = s(vec2(0,2)), c = s(vec2(2,2)), d = s(vec2(-2,0)), e = s(vec2(0,0)), f = s(vec2(2,0));
    vec3 g = s(vec2(-2,-2)), h = s(vec2(0,-2)), i = s(vec2(2,-2)), j = s(vec2(-1,1)), k = s(vec2(1,1)), l = s(vec2(-1,-1)), m = s(vec2(1,-1));
    vec3 o = e * .125 + (a + c + g + i) * .03125 + (b + d + f + h) * .0625 + (j + k + l + m) * .125;
    if (first > .5) o = min(o, vec3(fireflies));            // a single blazing pixel must not flare
    gl_FragColor = vec4(o, 1.);
  }`;
const UP_FRAG = `
  varying vec2 vUv; uniform sampler2D tSrc; uniform vec2 texel;
  vec3 s(vec2 o){ return texture2D(tSrc, vUv + o * texel).rgb; }
  void main(){
    vec3 o = (s(vec2(-1,1)) + s(vec2(1,1)) + s(vec2(-1,-1)) + s(vec2(1,-1))) * .0625
           + (s(vec2(0,1)) + s(vec2(0,-1)) + s(vec2(-1,0)) + s(vec2(1,0))) * .125 + s(vec2(0,0)) * .25;
    gl_FragColor = vec4(o, 1.);
  }`;

const COMPOSITE_FRAG = `
  varying vec2 vUv; ${VIEWPOS}
  uniform sampler2D tColor, tAO, tBloom, tSoft, tSofter;
  uniform float debugView; uniform float aoK, sunK, airK2, bloomK, bloomT, vignette, grain, time, focus, dof, bakedTone;
  uniform vec3 sunColor; uniform vec2 res;
  float hash(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
  void main(){
    vec4 C = texture2D(tColor, vUv);
    vec3 c = C.rgb;
    vec3 A = texture2D(tAO, vUv).rgb;
    float depth = -viewPos(vUv).z;
    // depth of field: in front of and behind the page soften towards the blurred copies
    if (dof > 0.) {
      float coc = clamp(abs(depth - focus) / (focus * .9), 0., 1.) * dof;
      vec3 blur = mix(texture2D(tSoft, vUv).rgb, texture2D(tSofter, vUv).rgb, smoothstep(.3, 1., coc));
      c = mix(c, blur, smoothstep(0., .8, coc));
    }
    c *= mix(1., A.r, aoK);
    c *= 1. + A.b * sunK;                                   // where the sun falls
    c += sunColor * A.g * airK2;                            // the light in the air
    vec3 B = texture2D(tBloom, vUv).rgb;
    float bl = max(max(B.r, B.g), B.b);
    c += B * (max(bl - bloomT, 0.) / max(bl, 1e-4)) * bloomK;
    vec2 q = vUv - .5; q.x *= res.x / res.y;
    c *= 1. - vignette * smoothstep(.25, 1.05, dot(q, q) * 1.6);
    // a scanned room carries its light baked in: alpha below 1 marks it, and it keeps its own tone
    vec3 lin = c;
    gl_FragColor = vec4(c, 1.);
    #include <tonemapping_fragment>
    float baked = bakedTone * (1. - smoothstep(.55, .95, C.a));
    gl_FragColor.rgb = mix(gl_FragColor.rgb, clamp(lin, 0., 1.), baked);
    #include <colorspace_fragment>
    if (debugView > .5) gl_FragColor = vec4(vec3(debugView < 1.5 ? A.r : debugView < 2.5 ? A.g * 4. : A.b), 1.);
    gl_FragColor.rgb += (hash(vUv * res + fract(time * 7.13) * 91.) - .5) * grain;
  }`;

export function createAtmosphere({ renderer, scene, camera, samples = 4, room = 'zahiriyya' }) {
  const params = new URLSearchParams(location.search);
  if (params.get('post') === 'off' || !renderer.extensions.has('EXT_color_buffer_float')) return null;
  const gl = renderer.getContext();
  const maxSamples = Array.from(gl.getInternalformatParameter(gl.RENDERBUFFER, gl.RGBA16F, gl.SAMPLES) || []);
  const depthTexture = new THREE.DepthTexture(1, 1); depthTexture.type = THREE.UnsignedIntType;
  const main = new THREE.WebGLRenderTarget(1, 1, { type: THREE.HalfFloatType, depthTexture,
    samples: maxSamples.filter(n => n <= samples)[0] || 0, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter });
  const aoA = target(1, 1), aoB = target(1, 1);
  const LEVELS = 6, down = [], up = [];
  for (let i = 0; i < LEVELS; i++) { down.push(target(1, 1)); up.push(target(1, 1)); }

  const common = () => ({ tDepth: { value: depthTexture }, projInv: { value: new THREE.Matrix4() } });
  const shafts = { C: [], U: [], V: [], N: [] };
  for (let i = 0; i < MAX_SHAFTS; i++) for (const k of 'CUVN') shafts[k].push(new THREE.Vector3());
  const aoPass = pass(AO_FRAG, { ...common(), res: { value: new THREE.Vector2() }, proj: { value: new THREE.Matrix4() },
    viewInv: { value: new THREE.Matrix4() }, time: { value: 0 }, nShaft: { value: 0 }, sC: { value: shafts.C }, sU: { value: shafts.U },
    sV: { value: shafts.V }, sN: { value: shafts.N }, sunDir: { value: new THREE.Vector3(0, -1, 0) }, shaftLen: { value: 70 },
    airK: { value: .02 }, camPos: { value: new THREE.Vector3() } });
  const blurPass = pass(BLUR_FRAG, { ...common(), tSrc: { value: null }, dir: { value: new THREE.Vector2() } });
  const downPass = pass(DOWN_FRAG, { tSrc: { value: null }, texel: { value: new THREE.Vector2() }, first: { value: 0 }, fireflies: { value: 40 } });
  const upPass = pass(UP_FRAG, { tSrc: { value: null }, texel: { value: new THREE.Vector2() } },
    { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor });
  const comp = pass(COMPOSITE_FRAG, { ...common(), tColor: { value: main.texture }, tAO: { value: aoA.texture }, tBloom: { value: up[0].texture },
    tSoft: { value: down[1].texture }, tSofter: { value: down[3].texture }, aoK: { value: .78 }, sunK: { value: .55 }, airK2: { value: .6 },
    bloomK: { value: .16 }, bloomT: { value: 1.6 }, vignette: { value: .2 }, grain: { value: .012 }, time: { value: 0 },
    focus: { value: 3 }, dof: { value: 0 }, bakedTone: { value: 0 }, sunColor: { value: new THREE.Color(1, .93, .8) },
    res: { value: new THREE.Vector2() }, debugView: { value: +(params.get('postview') || 0) } });
  comp.m.toneMapped = true;
  const settings = { ao: .78, sun: .55, air: .6, bloom: .16, bloomT: 1.6, vignette: .2, grain: .012, dofMax: .85 };

  let W = 1, H = 1, aw = 1, ah = 1;
  function resize(w, h, scale = 1) {
    W = Math.max(1, w); H = Math.max(1, h);
    main.setSize(W, H);
    // shade and air at about half the screen's own size, whatever the supersampling
    aw = Math.max(1, Math.round(W / Math.max(1, scale) / 2)); ah = Math.max(1, Math.round(H / Math.max(1, scale) / 2));
    aoA.setSize(aw, ah); aoB.setSize(aw, ah);
    let lw = Math.max(1, W >> 1), lh = Math.max(1, H >> 1);
    for (let i = 0; i < LEVELS; i++) { down[i].setSize(lw, lh); up[i].setSize(lw, lh); lw = Math.max(1, lw >> 1); lh = Math.max(1, lh >> 1); }
    aoPass.u.res.value.set(aw, ah); comp.u.res.value.set(W, H);
  }

  // the windows the sun comes through: rectangles in the world, and the direction of the sun's light
  let windows = [];
  const sunDir = aoPass.u.sunDir.value;
  function setWindows(list) { windows = list; pickShafts(); }
  function setSun(dir, color, strength = 1) {
    sunDir.copy(dir).normalize(); if (color) comp.u.sunColor.value.copy(color);
    comp.u.airK2.value = settings.air * strength; comp.u.sunK.value = settings.sun * strength;
    pickShafts();
  }
  function pickShafts() {
    let n = 0;
    for (const w of windows) {
      if (n >= MAX_SHAFTS) break;
      if (sunDir.dot(w.normal) < .12) continue;           // a window turned away from the sun lets in no beam
      shafts.C[n].copy(w.center); shafts.U[n].copy(w.u); shafts.V[n].copy(w.v); shafts.N[n].copy(w.normal); n++;
    }
    aoPass.u.nShaft.value = n;
  }
  // find the windows: meshes (or instances) whose material says userData.window; normal = the box's thin axis,
  // turned towards `inside`
  function findWindows(root, inside = new THREE.Vector3()) {
    const out = [], m = new THREE.Matrix4(), im = new THREE.Matrix4();
    root.updateMatrixWorld(true);
    root.traverse(o => {
      if (!o.isMesh || !o.material?.userData?.window) return;
      const one = mw => {
        const c = new THREE.Vector3().setFromMatrixPosition(mw);
        const ax = [0, 1, 2].map(i => new THREE.Vector3().setFromMatrixColumn(mw, i).multiplyScalar(.5));
        ax.sort((a, b) => a.length() - b.length());
        const normal = ax[0].clone().normalize();
        if (normal.dot(inside.clone().sub(c)) < 0) normal.negate();
        const [u, v] = ax[1].length() > ax[2].length() ? [ax[1], ax[2]] : [ax[2], ax[1]];
        out.push({ center: c, u: u.clone(), v: v.clone(), normal, area: 4 * u.length() * v.length() });
      };
      if (o.isInstancedMesh) for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, im); one(m.multiplyMatrices(o.matrixWorld, im)); }
      else one(o.matrixWorld);
    });
    return out.sort((a, b) => b.area - a.area);
  }

  // reading: the book sharp, the room soft; eased so it never jumps
  let dofGoal = 0;
  function setFocus(distance, amount) { comp.u.focus.value += (distance - comp.u.focus.value) * .25; dofGoal = amount; }

  const clock = performance.now();
  function render() {
    const t = (performance.now() - clock) / 1000;
    renderer.setRenderTarget(main);
    renderer.render(scene, camera);
    const projInv = camera.projectionMatrixInverse;
    for (const p of [aoPass, blurPass, comp]) p.u.projInv.value.copy(projInv);
    aoPass.u.proj.value.copy(camera.projectionMatrix);
    aoPass.u.viewInv.value.copy(camera.matrixWorld);
    aoPass.u.camPos.value.setFromMatrixPosition(camera.matrixWorld);
    aoPass.u.time.value = t; comp.u.time.value = t;
    comp.u.dof.value += (dofGoal * settings.dofMax - comp.u.dof.value) * .08;
    const prevAuto = renderer.autoClear;
    renderer.autoClear = false;
    // shade and sun at reduced size, blurred along its surfaces
    renderer.setRenderTarget(aoA); renderer.render(aoPass.scene, camera);
    blurPass.u.tSrc.value = aoA.texture; blurPass.u.dir.value.set(1.5 / aw, 0);
    renderer.setRenderTarget(aoB); renderer.render(blurPass.scene, camera);
    blurPass.u.tSrc.value = aoB.texture; blurPass.u.dir.value.set(0, 1.5 / ah);
    renderer.setRenderTarget(aoA); renderer.render(blurPass.scene, camera);
    // the glow chain
    let src = main.texture, sw = W, sh = H;
    for (let i = 0; i < LEVELS; i++) {
      downPass.u.tSrc.value = src; downPass.u.texel.value.set(1 / sw, 1 / sh); downPass.u.first.value = i === 0 ? 1 : 0;
      renderer.setRenderTarget(down[i]); renderer.render(downPass.scene, camera);
      src = down[i].texture; sw = down[i].width; sh = down[i].height;
    }
    // up: the smallest level's copy, then each larger level adds its own detail and the blur from below
    for (let i = LEVELS - 1; i >= 0; i--) {
      renderer.setRenderTarget(up[i]); renderer.clear();
      if (i < LEVELS - 1) {
        upPass.u.tSrc.value = up[i + 1].texture; upPass.u.texel.value.set(1 / up[i + 1].width, 1 / up[i + 1].height);
        renderer.render(upPass.scene, camera);
      }
      upPass.u.tSrc.value = down[i].texture; upPass.u.texel.value.set(1 / down[i].width, 1 / down[i].height);
      renderer.render(upPass.scene, camera);
    }
    renderer.setRenderTarget(null);
    renderer.render(comp.scene, camera);
    renderer.autoClear = prevAuto;
  }

  // a slow machine: no light in the air (the sun's patches on the floor stay), no depth of field, shade at a third
  let lite = false;
  function goLite() {
    if (lite) return; lite = true; windows = windows.slice(); settings.dofMax = 0; comp.u.airK2.value = 0;
    aoPass.u.airK.value = 0; aoPass.m.defines.LITE = 1; aoPass.m.needsUpdate = true;
    resize(W, H, 1.5 * W / Math.max(1, aw * 2));
  }
  return { target: main, resize, render, goLite, get lite() { return lite; }, setWindows, findWindows, setSun, setFocus, settings,
    set(k, v) { settings[k] = v; const map = { ao: 'aoK', bloom: 'bloomK', bloomT: 'bloomT', vignette: 'vignette', grain: 'grain' };
      if (map[k]) comp.u[map[k]].value = v; if (k === 'bakedTone') comp.u.bakedTone.value = v; if (k === 'airK') aoPass.u.airK.value = v;
      if (k === 'shaftLen') aoPass.u.shaftLen.value = v; if (k === 'sun') comp.u.sunK.value = v; if (k === 'air') comp.u.airK2.value = v; },
    uniforms: { ao: aoPass.u, comp: comp.u } };
}

// ---- what a window looks out on --------------------------------------------------------------------------------
// The glazing was a flat unlit white. Here it becomes a view: the sky by the direction one looks (bright at the
// horizon, deeper overhead, the sun's glare on its side), and across the street a sunlit wall with its openings and
// a tree's crown, set back `depth` units behind the glass so it shifts as the visitor moves. Every value is above
// white, so the glass still reads as daylight and glows; the edges of each pane are brighter, as light wraps a frame.
export function windowMaterial({ sunDir = new THREE.Vector3(.4, -.6, -.5), depth = 95, roofline = 10, sky = 1, wall = 1 } = {}) {
  return new THREE.ShaderMaterial({
    uniforms: { sunDir: { value: sunDir }, depth: { value: depth }, roofline: { value: roofline }, skyK: { value: sky }, wallK: { value: wall } },
    vertexShader: `varying vec3 vW; varying vec3 vN; varying vec2 vUv;
      void main(){
        vec4 p = vec4(position, 1.); vec3 n = normal;
        #ifdef USE_INSTANCING
          p = instanceMatrix * p; n = mat3(instanceMatrix) * n;
        #endif
        vec4 w = modelMatrix * p; vW = w.xyz; vN = normalize(mat3(modelMatrix) * n); vUv = uv;
        gl_Position = projectionMatrix * viewMatrix * w;
      }`,
    fragmentShader: `varying vec3 vW; varying vec3 vN; varying vec2 vUv;
      uniform vec3 sunDir; uniform float depth, roofline, skyK, wallK;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f);
        return mix(mix(h(i), h(i + vec2(1,0)), f.x), mix(h(i + vec2(0,1)), h(i + vec2(1,1)), f.x), f.y); }
      float fbm(vec2 p){ float s = 0., a = .5; for (int i = 0; i < 4; i++) { s += a * n2(p); p *= 2.03; a *= .5; } return s; }
      void main(){
        vec3 r = normalize(vW - cameraPosition);
        vec3 nf = normalize(vN); if (dot(nf, r) > 0.) nf = -nf;     // the face towards the viewer
        // the sky, by direction
        float el = r.y;
        vec3 horizon = vec3(1.0, .93, .80), zenith = vec3(.42, .62, 1.0);
        vec3 sky = mix(horizon * 1.9, zenith * 1.15, smoothstep(-.02, .35, el));
        float sunAmt = max(0., dot(r, -normalize(sunDir)));
        sky += vec3(1., .9, .7) * (pow(sunAmt, 24.) * 4. + pow(sunAmt, 4.) * .6);
        sky *= .92 + .16 * fbm(r.xz / max(r.y + .25, .08) * 2.5);    // thin high haze
        // across the street, depth behind the glass
        float t = depth / max(dot(r, -nf), .08);
        vec3 H = vW + r * t;
        vec3 tang = normalize(cross(vec3(0., 1., 0.), nf));
        float a = dot(H, tang);
        float roof = roofline + 1.5 * step(.5, h(vec2(floor(a / 22.), 3.))) + .8 * n2(vec2(a * .08, 0.));
        vec3 col = sky * skyK;
        // a tree's crown before the wall, here and there
        float crown = fbm(vec2(a * .09, H.y * .09)) + .55 - .02 * abs(H.y - roof + 2.);
        crown *= step(.6, n2(vec2(a * .025, 7.)));
        if (H.y < roof) {
          vec2 cell = vec2(a / 7., (H.y + 40.) / 9.);
          vec2 f = fract(cell), id = floor(cell);
          float opening = step(.32, f.x) * step(f.x, .68) * step(.25, f.y) * step(f.y, .78) * step(.45, h(id));
          vec3 stone = mix(vec3(1., .76, .5), vec3(.86, .64, .44), n2(cell * 3.)) * 1.0;
          stone *= .85 + .3 * fbm(vec2(a, H.y) * .2);
          col = mix(stone, vec3(.22, .17, .13), opening * .9) * wallK;
          col = mix(col, horizon * 1.5, .22);                   // the air between
        }
        if (crown > 1.02) col = mix(col, mix(vec3(.24, .30, .19), vec3(.42, .46, .28), n2(vec2(a, H.y) * .6)) * .8, smoothstep(1.02, 1.1, crown));
        // light wrapping the frame
        float e = min(min(vUv.x, 1. - vUv.x), min(vUv.y, 1. - vUv.y));
        col *= 1. + .9 * (1. - smoothstep(0., .05, e));
        gl_FragColor = vec4(col, 1.);
      }`,
  });
}

// Every pane of glazing in the room (material.userData.window) given the view above.
export function dressWindows(root, opts = {}) {
  const mat = windowMaterial(opts); mat.userData.window = true;
  root.traverse(o => { if (o.isMesh && o.material?.userData?.window) o.material = mat; });
  return mat;
}
