import * as THREE from 'three';
import { OrbitControls } from 'three/addons/OrbitControls.js';
import { createFlyControls } from '../fly-controls.js';
import { createBookRoom } from './book-room.js';

export function showAlexandria(host, flyButton, resetButton, hints) {
  const { scene, colliders } = createBookRoom();
  const camera = new THREE.PerspectiveCamera(65, 1, .07, 80);
  const renderer = new THREE.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 1.75));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  const canvas = renderer.domElement;
  host.prepend(canvas);
  const controls = new OrbitControls(camera, canvas);
  controls.enablePan = false;
  controls.enableDamping = true;
  controls.minDistance = .4;
  controls.maxDistance = 2.5;

  const fly = createFlyControls({ camera, element: canvas, controls, button: flyButton, hints, onEnter() {} });
  const safePosition = new THREE.Vector3();
  const lower = new THREE.Vector3(-34.45, .35, -12.4);
  const upper = new THREE.Vector3(-21.55, 5.8, 12.4);
  function reset() {
    fly.stop();
    camera.position.set(-23.6, 2.35, 3.9);
    controls.target.set(-25.5, 2.12, 3.1);
    controls.update();
    safePosition.copy(camera.position);
  }
  function resize() {
    camera.aspect = host.clientWidth / Math.max(host.clientHeight, 1);
    camera.updateProjectionMatrix();
    renderer.setSize(host.clientWidth, host.clientHeight);
  }

  resetButton.onclick = reset;
  reset();
  new ResizeObserver(resize).observe(host);
  resize();
  renderer.render(scene, camera);
  flyButton.disabled = resetButton.disabled = false;
  renderer.setAnimationLoop(now => {
    if (fly.active) {
      fly.update(now);
      camera.position.clamp(lower, upper);
      const { x, y, z } = camera.position;
      if (colliders.some(box => y < box.height + .18 &&
          x > box.minX - .18 && x < box.maxX + .18 && z > box.minZ - .18 && z < box.maxZ + .18)) {
        camera.position.copy(safePosition);
      }
    } else {
      controls.update();
    }
    safePosition.copy(camera.position);
    renderer.render(scene, camera);
  });
}
