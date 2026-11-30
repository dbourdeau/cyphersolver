import * as THREE from 'three';
import { GLTFLoader } from '../vendor/loaders/GLTFLoader.js';
import { MeshoptDecoder } from '../vendor/libs/meshopt_decoder.module.js';
import { KTX2Loader } from '../vendor/loaders/KTX2Loader.js';
import { addReadingTable } from '../reading-table.js';

// The codex is 18 cm high (one viewer unit). The OBJ is in metres, with Z up.
// Use the scanned floor beside the furniture to place a 74 cm reading table.
const metresToBookUnits = 1 / .18;
const tableTop = new THREE.Vector3(-1.35, 1.8, -.78);

// hd: after the room has loaded at web resolution, replace the scan with the one carrying the original
// 4096 px photographs (KTX2, GPU-compressed), when the renderer can transcode them.
export async function furnishMogila(scene, anisotropy, { renderer = null, hd = false, onSharper = null } = {}) {
  const wood = new THREE.MeshStandardMaterial({ color: 0x5a3d26, roughness: .84 });
  addReadingTable(scene, wood, {
    width: 8.6, depth: 4.6, floor: -4.12, thickness: .24, leg: .27,
  });
  const textureLoader = new THREE.TextureLoader();
  textureLoader.load(new URL('../zahiriyya/walnut.jpg', import.meta.url).href, texture => {
    texture.colorSpace = THREE.SRGBColorSpace;
    texture.anisotropy = anisotropy;
    wood.map = texture;
    wood.color.set(0xa38567);
    wood.needsUpdate = true;
  });

  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
  // Photogrammetry textures already contain the room's illumination.
  const place = scan => {
    scan.name = 'Mogila Abbey library scan';
    scan.getObjectByName('Cone')?.removeFromParent();
    scan.getObjectByName('skan_meble')?.removeFromParent();
    // The source also holds the scanned furniture (untextured 'stolik') and a lamp cone ('Material.004'); the
    // reading table replaces them. In the full-resolution build they are primitives of the merged mesh.
    const drop = [];
    scan.traverse(o => { if (o.isMesh && ['stolik', 'Material.004'].includes(o.material?.name)) drop.push(o); });
    for (const o of drop) o.removeFromParent();
    scan.scale.setScalar(metresToBookUnits);
    scan.rotation.x = -Math.PI / 2;
    scan.position.copy(tableTop).multiplyScalar(-metresToBookUnits).applyEuler(scan.rotation);
    const materials = new Map();
    const bakedMaterial = material => {
      if (!materials.has(material)) {
        if (material.map) material.map.anisotropy = anisotropy;
        materials.set(material, new THREE.MeshBasicMaterial({
          map: material.map, color: material.color, side: THREE.DoubleSide, toneMapped: false,
        }));
      }
      return materials.get(material);
    };
    scan.traverse(object => {
      if (object.isMesh) object.material = Array.isArray(object.material)
        ? object.material.map(bakedMaterial) : bakedMaterial(object.material);
    });
    return scan;
  };
  const { scene: scan } = await loader.loadAsync(new URL('./library.glb', import.meta.url).href);
  scene.add(place(scan));
  if (hd && renderer) {
    const ktx2 = new KTX2Loader().setTranscoderPath(new URL('../vendor/libs/basis/', import.meta.url).href).detectSupport(renderer);
    new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).setKTX2Loader(ktx2)
      .loadAsync(new URL('./library-hd.glb', import.meta.url).href).then(({ scene: sharp }) => {
        scene.add(place(sharp));
        scan.removeFromParent();
        scan.traverse(o => { if (o.isMesh) { o.geometry.dispose(); [].concat(o.material).forEach(m => { m.map?.dispose(); m.dispose(); }); } });
        ktx2.dispose();
        onSharper?.();
      }).catch(error => console.warn('The sharper scan could not load; keeping the web-resolution one.', error));
  }
}

// ---- the reading room's books on a scanned shelf -------------------------------------------------------
// The low case to the right of the table, measured by casting rays at the scan: its front runs along ALONG,
// faces OUTWARD towards the table, and the spines of its books stand at OUTWARD·p = -14.76. The two upper
// boards are at y = 2.17 and 0.89 (the case top at 3.7). The lent books stand on those boards just in front
// of the scanned spines: books that are read or explained on the upper shelf, unsolved ones below.
const ALONG = new THREE.Vector3(.593, 0, .805).normalize();
const OUTWARD = new THREE.Vector3(-ALONG.z, 0, ALONG.x);
const SPINES = -14.70, MIDDLE = 1.28;   // the lower shelf's scanned spines stand further forward
// Measured on the scan (raycasts down pixel columns): the upper shelf's books stand on y = 2.17 under the case
// top's lip at 3.70, their spines at OUTWARD·p = -14.80; the lower shelf's board top is at 0.89 (its lip runs
// down to 0.64, behind the spines) and the books there reach 2.09, spines bulging to -14.56.
const ROWS = [{ kind: 'solved', board: 2.17, room: 1.40, spines: -14.80 }, { kind: 'unsolved', board: .895, room: 1.16, spines: -14.555 }];
const hash = s => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return (h >>> 0) / 4294967296; };

export function mogilaShelfLayout(entries) {
  const turn = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(ALONG, new THREE.Vector3(0, 1, 0), OUTWARD));
  const slots = [];
  for (const row of ROWS) {
    const books = entries.filter(e => (e.kind === 'unsolved') === (row.kind === 'unsolved'))
      .map(e => ({ id: e.id, w: Math.min(.5, Math.max(.22, .18 + .0035 * (e.leaves || 40))), h: row.room * (.84 + .14 * hash(e.id)), d: .55 }));
    const total = books.reduce((a, b) => a + b.w + .012, 0);
    let s = MIDDLE - total / 2;
    for (const b of books) {
      const p = ALONG.clone().multiplyScalar(s + b.w / 2).addScaledVector(OUTWARD, row.spines - .01 - b.d / 2).setY(row.board + b.h / 2 + .006);
      // narrow dark gaps between volumes, and the slight settle of books that have stood for a long time
      const lean = new THREE.Quaternion().setFromAxisAngle(OUTWARD, (hash(b.id + 'lean') - .5) * .035);
      slots.push({ ...b, w: b.w - .03, upright: true, spineSide: 1,
        matrix: new THREE.Matrix4().compose(p, lean.multiply(turn.clone()), new THREE.Vector3(1, 1, 1)) });
      s += b.w + .012;
    }
  }
  const centre = ALONG.clone().multiplyScalar(MIDDLE).addScaledVector(OUTWARD, SPINES).setY(1.9);
  return { slots, along: ALONG.clone(), outward: OUTWARD.clone(), centre, stand: centre.clone().addScaledVector(OUTWARD, 8).setY(2.6) };
}
