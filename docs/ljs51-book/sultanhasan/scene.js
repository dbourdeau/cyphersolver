// Drop-in room for the reading room (docs/ljs51-book/), written in the same pattern as mogila/scene.js:
//   put this file and room.glb (a copy of model/sultanhasan.glb) in docs/ljs51-book/sultanhasan/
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

export async function furnishSultanHasan(scene, anisotropy) {
  const wood = new THREE.MeshStandardMaterial({ color: 0x5a3d26, roughness: .84 });
  addReadingTable(scene, wood, {
    width: 8.6, depth: 4.6, floor: -tableHeight * metresToBookUnits, thickness: .24, leg: .27,
  });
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

  // The model has no baked light: a sky/ground fill plus a low sun through the iwan opening.
  const fill = new THREE.HemisphereLight(0xfff4e0, 0x8a8470, 0.8); fill.name = 'Sultan Hasan fill';
  const sun = new THREE.DirectionalLight(0xfff2dc, 1.25); sun.name = 'Sultan Hasan sun';
  sun.position.set(-40, 90, 50); scene.add(fill, sun);
  return room;
}
