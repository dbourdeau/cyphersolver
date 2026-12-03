// Drop-in room for the reading room (docs/library/), written in the same pattern as mogila/scene.js:
//   put this file and room.glb (a copy of model/sultanhasan.glb) in docs/library/sultanhasan/
//   and call: const { furnishSultanHasan } = await import('./sultanhasan/scene.js'); await furnishSultanHasan(scene, maxAniso);
// The codex is 18 cm high (one viewer unit). The .glb is in metres, y up, origin at the centre of the sahn.
// The reading table stands in the middle of the qibla iwan (the great vaulted hall in front of the mausoleum door),
// 0.74 m above the iwan floor, which Coste's plates put 1.9 m above the model's slab base.
import * as THREE from 'three';
import { GLTFLoader } from '../vendor/loaders/GLTFLoader.js';
import { addReadingTable } from '../reading-table.js';

const metresToBookUnits = 1 / .18;
const floorY = 1.9, tableHeight = .74;
export const tableTop = new THREE.Vector3(30, floorY + tableHeight, -.2);   // model metres: qibla iwan, x 16..43, z -10..10
// The lent books: nothing documents the complex's library or its cases, so no bookcase is invented. The books are
// set out flat, in low piles, on a second copy of the reading table, to the reader's left in the iwan (viewer units,
// the reading table's top at the origin; the iwan is about 20 m wide, so it stands well clear of the walls). No
// label, slip or sign of ours is added: the iwan is a place of prayer beside the founder's tomb.
export const LEND = { x: -15, z: 0, width: 4.4, depth: 7.6 };
const hash = s => { let h = 2166136261; for (const c of String(s)) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return (h >>> 0) / 4294967296; };
export function sultanHasanShelfLayout(entries) {
  const up = new THREE.Vector3(0, 1, 0), outward = new THREE.Vector3(1, 0, 0);        // towards the reading table
  const along = new THREE.Vector3().crossVectors(up, outward).normalize();
  const basis = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(along, up, outward));
  const centre = new THREE.Vector3(LEND.x, 0, LEND.z);
  const COLS = [-2.8, -1.4, 0, 1.4, 2.8], ROWS = [1.42, 0, -1.42], PER = 5;          // five piles along, three deep
  const slots = [];
  let k = 0;
  for (const row of ROWS) for (const col of COLS) {
    let y = 0;
    for (let n = 0; n < PER && k < entries.length; n++, k++) {
      const e = entries[k];
      const h = .055 + .0022 * Math.min(26, e.leaves || 12), w = .86 + .1 * hash(e.id + 'w'), d = 1.14 + .1 * hash(e.id + 'd');
      const yaw = new THREE.Quaternion().setFromAxisAngle(up, (hash(e.id + 'yaw') - .5) * .16);
      const p = centre.clone().addScaledVector(along, col + (hash(e.id + 'a') - .5) * .08)
        .addScaledVector(outward, row + (hash(e.id + 'o') - .5) * .06).setY(y + h / 2 + .002);
      slots.push({ id: e.id, w, h, d, upright: false, spineSide: 1, bay: 0,
        matrix: new THREE.Matrix4().compose(p, yaw.multiply(basis.clone()), new THREE.Vector3(1, 1, 1)) });
      y += h + .003;
    }
  }
  return { slots, along, outward, centre: centre.clone().setY(.4), stand: centre.clone().addScaledVector(outward, 9).setY(3) };
}

// Light for the hour of the visit (the visitor's own clock, or ?hour=0-24): the sun where it stands over Cairo
// (30.05 N) at that hour on today's date, by the usual declination and hour-angle formulas, in local solar time.
// The qibla iwan is taken to open north-west onto the sahn, with the qibla wall to the south-east: that bearing is
// approximate (to some ten degrees), which is enough for light. Low sun is warm, high sun white; in twilight the
// sky cools, and at night only a dim sky and warm lamplight from above remain (no lamp is drawn).
export function cairoDaylight(hour, date = new Date()) {
  const rad = Math.PI / 180, lat = 30.05 * rad;
  const day = Math.floor((date - new Date(date.getFullYear(), 0, 0)) / 864e5);
  const dec = 23.44 * rad * Math.sin(2 * Math.PI * (284 + day) / 365);
  const H = (hour - 12) * 15 * rad;
  const sinEl = Math.sin(lat) * Math.sin(dec) + Math.cos(lat) * Math.cos(dec) * Math.cos(H);
  const el = Math.asin(Math.max(-1, Math.min(1, sinEl)));
  const az = Math.atan2(Math.sin(H), Math.cos(H) * Math.sin(lat) - Math.tan(dec) * Math.cos(lat)) + Math.PI;   // from north, clockwise
  // world axes: the camera looks down the iwan (-z) to the north-west, so north-east is +x
  const N = new THREE.Vector3(Math.SQRT1_2, 0, -Math.SQRT1_2), E = new THREE.Vector3(Math.SQRT1_2, 0, Math.SQRT1_2);
  const dir = N.multiplyScalar(Math.cos(az)).addScaledVector(E, Math.sin(az)).multiplyScalar(Math.cos(el)).setY(Math.sin(el)).normalize();
  const elDeg = el / rad;
  const day01 = THREE.MathUtils.smoothstep(elDeg, -6, 6);              // 0 at night, 1 in daylight
  const low = 1 - THREE.MathUtils.smoothstep(elDeg, 2, 32);            // how low (warm) the sun is
  const sunColor = new THREE.Color(0xfff2dc).lerp(new THREE.Color(0xffa25a), low * .85);
  return {
    hour, elevation: elDeg, dir, day: day01,
    sunColor, sunIntensity: 1.35 * THREE.MathUtils.smoothstep(elDeg, -1, 10) * (1 - .35 * low),
    sky: new THREE.Color(0x2a3350).lerp(new THREE.Color(0xfff4e0), day01).lerp(new THREE.Color(0xffd6a8), low * day01 * .5),
    ground: new THREE.Color(0x3a2814).lerp(new THREE.Color(0x8a8470), day01),   // at night, lamplight off the floor
    fill: .4 + .4 * day01,
    lamp: 1 - day01,                                                    // lamplight at night
  };
}
const visitHour = () => {
  const q = parseFloat(new URLSearchParams(location.search).get('hour'));
  if (Number.isFinite(q) && q >= 0 && q <= 24) return q;
  const d = new Date(); return d.getHours() + d.getMinutes() / 60;
};

export async function furnishSultanHasan(scene, anisotropy) {
  const wood = new THREE.MeshStandardMaterial({ color: 0x5a3d26, roughness: .84 });
  addReadingTable(scene, wood, {
    width: 8.6, depth: 4.6, floor: -tableHeight * metresToBookUnits, thickness: .24, leg: .27,
  });
  const lending = addReadingTable(scene, wood, {
    width: LEND.width, depth: LEND.depth, floor: -tableHeight * metresToBookUnits, thickness: .24, leg: .27,
  });
  lending.name = 'Second reading table (the lent books)';
  lending.position.set(LEND.x, 0, LEND.z);
  new THREE.TextureLoader().load(new URL('../zahiriyya/walnut.jpg', import.meta.url).href, texture => {
    texture.colorSpace = THREE.SRGBColorSpace;
    texture.anisotropy = anisotropy;
    wood.map = texture;
    wood.color.set(0xa38567);
    wood.needsUpdate = true;
  });

  const { scene: room } = await new GLTFLoader().loadAsync(new URL('./room.glb', import.meta.url).href);
  room.name = 'Sultan Hasan complex (Coste plates, 1818-26)';
  room.scale.setScalar(metresToBookUnits);
  // Turn the model a quarter-turn so the viewer's default camera (behind the table, looking along -z) looks down the iwan axis,
  // out through the great pointed arch to the sahn and the fountain, instead of at a side wall. Model -x (towards the sahn) becomes world -z.
  room.rotation.y = -Math.PI / 2;
  room.position.copy(tableTop).multiplyScalar(-metresToBookUnits).applyEuler(room.rotation);       // the table top sits at the origin
  room.traverse(object => { if (object.isMesh) { object.castShadow = object.receiveShadow = false;
    if (object.material.map) object.material.map.anisotropy = anisotropy; } });
  scene.add(room);

  // The model has no baked light: a sky/ground fill and the sun for the hour of the visit (cairoDaylight).
  const light = cairoDaylight(visitHour());
  const fill = new THREE.HemisphereLight(light.sky, light.ground, light.fill); fill.name = 'Sultan Hasan fill';
  const sun = new THREE.DirectionalLight(light.sunColor, light.sunIntensity); sun.name = 'Sultan Hasan sun';
  sun.position.copy(light.dir).multiplyScalar(120); scene.add(fill, sun);
  if (light.lamp > 0) {   // at night the iwan's hanging lamps (modelled in room.glb) give the light, from above
    for (const z of [-6, -34]) {
      const lamp = new THREE.PointLight(0xffc27a, 520 * light.lamp, 0, 2); lamp.name = 'Sultan Hasan lamplight';
      lamp.position.set(0, 17, z); scene.add(lamp);
    }
  }
  scene.userData.daylight = light;   // book.js turns the table book's own lights to match
  return room;
}
