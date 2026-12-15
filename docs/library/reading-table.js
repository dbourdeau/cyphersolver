import * as THREE from 'three';

// Match the book viewer's contact plane at y = 0.
export function addReadingTable(scene, material, { width = 3.5, depth = 2.2, floor = -1.52,
    thickness = .16, leg = .16 } = {}) {
  const table = new THREE.Group();
  table.name = 'Reading table';
  const addPart = (x, y, z, w, h, d) => {
    const part = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), material);
    part.position.set(x, y, z);
    part.receiveShadow = true;
    table.add(part);
  };
  addPart(0, -thickness / 2, 0, width, thickness, depth);
  const legHeight = -floor - thickness;
  for (const x of [-1, 1]) for (const z of [-1, 1]) {
    addPart(x * (width / 2 - .22), floor + legHeight / 2, z * (depth / 2 - .22),
      leg, legHeight, leg);
  }
  scene.add(table);
  return table;
}
