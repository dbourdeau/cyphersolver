// Surface finishes for the books of the Ẓāhirīya room (Damascus): procedural, so nothing is fetched and any number
// of volumes can share one material.
//  - leatherFinish: a grain that catches the light (a bump from noise in room space, faded with distance so it
//    never shimmers), roughness that varies with it, and corners and edges rubbed paler and rougher;
//  - edgeFinish: the page block of a volume, its leaves drawn as fine lines and shaded where it meets the boards;
//  - paperFinish: the fibre of the paper of the book on the table.
// Each patch chains onto whatever onBeforeCompile the material already has (library.js stacks several).
const NOISE = `
  float lfHash(vec3 p){ p=fract(p*vec3(.1031,.11369,.13787)); p+=dot(p,p.yxz+19.19); return fract((p.x+p.y)*p.z); }
  float lfNoise(vec3 p){
    vec3 c=floor(p), f=fract(p); f=f*f*(3.-2.*f); vec2 j=vec2(0.,1.);
    return mix(mix(mix(lfHash(c+j.xxx),lfHash(c+j.yxx),f.x), mix(lfHash(c+j.xyx),lfHash(c+j.yyx),f.x),f.y),
               mix(mix(lfHash(c+j.xxy),lfHash(c+j.yxy),f.x), mix(lfHash(c+j.xyy),lfHash(c+j.yyy),f.x),f.y),f.z);
  }
  // a bump from a height field, in view space (as three's perturbNormalArb)
  vec3 lfBumped(vec3 n, float h, float k){
    vec3 vp=-vViewPosition, dpdx=dFdx(vp), dpdy=dFdy(vp);
    float dhx=dFdx(h)*k, dhy=dFdy(h)*k;
    vec3 r1=cross(dpdy,n), r2=cross(n,dpdx); float det=dot(dpdx,r1);
    return normalize(abs(det)*n - sign(det)*(dhx*r1+dhy*r2));
  }`;

function chain(material, key, patch) {
  const prev = material.onBeforeCompile;
  const prevKey = material.customProgramCacheKey?.() || '';
  material.onBeforeCompile = function (shader, renderer) {
    prev?.call(this, shader, renderer);
    patch(shader, this);
  };
  material.customProgramCacheKey = () => prevKey + '|' + key;
  material.needsUpdate = true;
}
function varyings(shader, material) {
  shader.uniforms.lfHalf = { value: material.userData.lfHalf || [.5, .5, .5] };
  shader.uniforms.lfFace = { value: material.userData.lfFace ?? -1 };
  if (shader.vertexShader.includes('lfLocal')) return;
  shader.vertexShader = 'varying vec3 lfLocal; varying vec3 lfWorld;\n' + shader.vertexShader.replace('#include <project_vertex>', `
    lfLocal = position;
    vec4 lfw = vec4(transformed, 1.);
    #ifdef USE_INSTANCING
      lfw = instanceMatrix * lfw;
    #endif
    lfWorld = (modelMatrix * lfw).xyz;
    #include <project_vertex>`);
  // the helpers go after three's own declarations (they use vViewPosition)
  shader.fragmentShader = 'varying vec3 lfLocal; varying vec3 lfWorld; uniform vec3 lfHalf; uniform float lfFace;\n' +
    shader.fragmentShader.replace('#include <clipping_planes_pars_fragment>', '#include <clipping_planes_pars_fragment>\n' + NOISE);
}

const halfOf = half => Array.isArray(half) ? half.map(Number) : [half, half, half];
// half: the half-size of the geometry in its own units (a unit box: .5); face: for a flat plane, the axis it lies
// across (its whole surface is a face); scale: grain frequency in room units
export function leatherFinish(material, { half = .5, face = -1, scale = 140, wear = .55, bump = .9, fade = 7 } = {}) {
  material.userData.lfHalf = halfOf(half); material.userData.lfFace = face;
  chain(material, `leather-${scale}-${wear}-${bump}-${fade}`, (shader, m) => {
    varyings(shader, m);
    shader.fragmentShader = shader.fragmentShader
      .replace('#include <color_fragment>', `#include <color_fragment>
        vec3 lfq = clamp(abs(lfLocal) / max(lfHalf, vec3(1e-5)), 0., 1.);
        if (lfFace == 0.) lfq.x = 1.; else if (lfFace == 1.) lfq.y = 1.; else if (lfFace == 2.) lfq.z = 1.;
        float lfMax = max(lfq.x, max(lfq.y, lfq.z)), lfMin = min(lfq.x, min(lfq.y, lfq.z));
        float lfEdge = smoothstep(.84, .995, lfq.x + lfq.y + lfq.z - lfMax - lfMin);   // the second largest: on an edge
        float lfG = lfNoise(lfWorld * ${scale.toFixed(1)});
        float lfMottle = lfNoise(lfWorld * ${(scale / 9).toFixed(2)});
        diffuseColor.rgb *= .9 + .14 * lfG + .12 * (lfMottle - .5);
        diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * 1.45 + .035, lfEdge * ${wear.toFixed(2)});`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
        roughnessFactor = clamp(roughnessFactor * (.78 + .34 * lfG) + lfEdge * .18 * ${wear.toFixed(2)}, .08, 1.);`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        {
          float lfFar = 1. - smoothstep(${(fade * .4).toFixed(2)}, ${fade.toFixed(2)}, length(vViewPosition));
          float lfH = .6 * lfNoise(lfWorld * ${(scale * 1.7).toFixed(1)}) + .4 * lfNoise(lfWorld * ${(scale * 4.1).toFixed(1)});
          if (lfFar > 0.) normal = lfBumped(normal, lfH, ${(bump * .004).toFixed(5)} * lfFar);
        }`);
  });
}

// the page block: lines along the leaves (local axis `axis`), darker towards the boards (the ends of that axis)
export function edgeFinish(material, { half = .5, axis = 1, lines = 900, ao = .38 } = {}) {
  material.userData.lfHalf = halfOf(half);
  const c = 'xyz'[axis];
  chain(material, `edge-${axis}-${lines}-${ao}`, (shader, m) => {
    varyings(shader, m);
    shader.fragmentShader = shader.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
      {
        float lfT = lfLocal.${c} / max(lfHalf.${c}, 1e-5);
        float lfFar = 1. - smoothstep(2.5, 7., length(vViewPosition));
        float lfLine = .5 + .5 * sin(lfLocal.${c} * ${lines.toFixed(1)} + 3. * lfNoise(lfWorld * 40.));
        diffuseColor.rgb *= 1. - .07 * lfLine * lfFar;
        diffuseColor.rgb *= mix(1. - ${ao.toFixed(2)}, 1., smoothstep(1., .62, abs(lfT)));
      }`);
  });
}

// paper: a faint fibre in the surface and a little variation in its sheen
export function paperFinish(material, { scale = 260, bump = .35 } = {}) {
  chain(material, `paper2-${scale}-${bump}`, (shader, m) => {
    varyings(shader, m);
    shader.fragmentShader = shader.fragmentShader
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
        float lfP = lfNoise(lfWorld * ${scale.toFixed(1)} * vec3(1., 1., 3.2));
        roughnessFactor = clamp(roughnessFactor * (.9 + .16 * lfP), .3, 1.);`)
      .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
        // thin paper lets light through: a face turned away from the sun glows faintly with it (a lifted leaf)
        #if NUM_DIR_LIGHTS > 0
          reflectedLight.directDiffuse += diffuseColor.rgb * directionalLights[0].color * max(0., -dot(normal, directionalLights[0].direction)) * .16;
        #endif`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        {
          float lfFar = 1. - smoothstep(1.2, 3.5, length(vViewPosition));
          float lfH = .7 * lfNoise(lfWorld * ${(scale * 1.3).toFixed(1)} * vec3(1., 1., 3.)) + .3 * lfNoise(lfWorld * ${(scale * 3.7).toFixed(1)});
          if (lfFar > 0.) normal = lfBumped(normal, lfH, ${(bump * .004).toFixed(5)} * lfFar);
        }`);
  });
}
