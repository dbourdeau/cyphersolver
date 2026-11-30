import * as THREE from 'three';
import { GLTFLoader } from '../vendor/loaders/GLTFLoader.js';
import { MeshoptDecoder } from '../vendor/libs/meshopt_decoder.module.js';
import { addReadingTable } from '../reading-table.js';

// The codex is 18 cm high (one viewer unit). The OBJ is in metres, with Z up.
// Use the scanned floor beside the furniture to place a 74 cm reading table.
const metresToBookUnits = 1 / .18;
const tableTop = new THREE.Vector3(-1.35, 1.8, -.78);

export async function furnishMogila(scene, anisotropy) {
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
  const { scene: scan } = await loader.loadAsync(new URL('./library.glb', import.meta.url).href);
  scan.name = 'Mogila Abbey library scan';
  scan.getObjectByName('Cone')?.removeFromParent();
  scan.getObjectByName('skan_meble')?.removeFromParent();
  scan.scale.setScalar(metresToBookUnits);
  scan.rotation.x = -Math.PI / 2;
  scan.position.copy(tableTop).multiplyScalar(-metresToBookUnits).applyEuler(scan.rotation);

  // Photogrammetry textures already contain the room's illumination.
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
  scene.add(scan);
}
