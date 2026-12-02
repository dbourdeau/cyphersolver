// How the reading room is entered and left (docs/library/):
//  - arriving: the first time a room is opened in a visit, the screen rises out of darkness while the camera comes
//    in through the room to the table, with nothing on the screen but the room; the panels return when it ends, and
//    any key, click, touch or wheel ends it at once (the camera then settles on the table quickly);
//  - while reading: once the pointer has been still for a while the panels step back (the description folds away,
//    the tools fade), and come back on the first movement or keypress;
//  - leaving: the screen goes down into darkness before the next book or room loads.
// The intro is skipped for a reduced-motion preference, in the reading desk, and when the address opens a view or
// a tour. ?intro=1 plays it again.
const params = new URLSearchParams(location.search);
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

const style = document.createElement('style');
style.textContent = `
  #stageVeil { position:fixed; inset:0; background:#0b0907; z-index:39; pointer-events:none; opacity:0; transition:opacity .55s ease; }
  #stageVeil.on { opacity:1; }
  #loading { z-index:40; }
  #stageVeil.slow { transition:opacity 2.2s ease; }
  #stageVeil.leaving { z-index:60; pointer-events:auto; cursor:progress; display:grid; place-items:center; }
  #stageVeil span { color:#a99a7c; font:15px/1.4 Georgia, serif; letter-spacing:.04em; opacity:0; transition:opacity .4s ease .5s; }
  #stageVeil.leaving span { opacity:1; }
  body.intro header, body.intro #dock, body.intro #bar, body.intro #flyHints, body.intro #placedNote,
  body.intro #translation-notice { opacity:0 !important; pointer-events:none !important; }
  header, #dock, #bar { transition:opacity .8s ease; }
  body.ui-quiet #dock, body.ui-quiet #bar { opacity:.42; }
  body.ui-quiet header { opacity:.6; }
  body.ui-quiet header:not(.open) #setting { display:none; }
  #introSkip { position:fixed; right:18px; bottom:calc(18px + env(safe-area-inset-bottom, 0px)); z-index:41; font-size:12.5px; color:#cbbf9f;
    background:rgba(20,16,12,.55); border:1px solid rgba(239,230,212,.18); border-radius:999px; padding:5px 12px; opacity:0;
    transition:opacity .8s ease; }
  body.intro #introSkip { opacity:1; }
`;
document.head.append(style);
const veil = document.createElement('div'); veil.id = 'stageVeil'; document.body.append(veil);

// ---- leaving: down into darkness, then go
const veilText = document.createElement('span'); veilText.textContent = 'Opening…'; veil.append(veilText);
export function leave(go) {
  veil.classList.remove('slow'); veil.classList.add('on', 'leaving');
  setTimeout(go, 380);
}
// a page shown again from the back/forward cache must not stay dark
addEventListener('pageshow', e => { if (e.persisted) veil.classList.remove('on', 'leaving'); });

// ---- the panels step back while the reader is still
export function quietUI({ delay = 6000 } = {}) {
  let timer = 0;
  const panels = () => [...document.querySelectorAll('header, #dock, #bar, dialog[open], #frontdoor:not([hidden])')];
  const busy = () => panels().some(p => p.matches(':hover') || p.contains(document.activeElement)) || document.querySelector('dialog[open]');
  const wake = () => {
    document.body.classList.remove('ui-quiet');
    clearTimeout(timer);
    timer = setTimeout(function rest() { if (busy()) { timer = setTimeout(rest, 1500); return; } document.body.classList.add('ui-quiet'); }, delay);
  };
  for (const ev of ['pointermove', 'pointerdown', 'keydown', 'wheel', 'touchstart', 'focusin']) addEventListener(ev, wake, { passive: true });
  wake();
}

// ---- arriving
// camera, controls: the scene's; end: the pose the room opens on; room: a key for "already seen in this visit";
// raycast(origin, dir) -> distance to the room's nearest surface (or Infinity); ready: a promise for the room drawn.
export function planIntro({ room, embedded = false }) {
  const key = 'library-intro:' + room;
  let seen = false; try { seen = sessionStorage.getItem(key) === '1'; } catch {}
  const asked = params.get('intro') === '1';
  const skip = !asked && (seen || reduced || params.has('view') || params.has('tour') || params.has('desk') || location.hash.length > 1);
  if (skip) return null;
  try { sessionStorage.setItem(key, '1'); } catch {}
  veil.classList.add('on');                       // dark until the flight begins
  document.body.classList.add('intro');
  return { embedded, key };
}

export function playIntro(plan, { THREE, camera, controls, raycast, tickers, redraw, onEnd }) {
  const endP = camera.position.clone(), endQ = controls.target.clone();
  // the way in: from well back in the room, on the far side of the table from where the reader sits, swinging round
  const back = endP.clone().sub(endQ).setY(0).normalize();
  const side = new THREE.Vector3(-back.z, 0, back.x);
  const swing = back.clone().multiplyScalar(Math.cos(.75)).addScaledVector(side, Math.sin(.75)).normalize();
  const eye = endQ.clone().setY(endQ.y + 5);
  const reach = Math.min(30, Math.max(8, raycast(eye, swing) - 3));
  const start = eye.clone().addScaledVector(swing, reach).setY(endQ.y + 9);
  const midDir = back.clone().addScaledVector(side, .35).normalize();
  const midReach = Math.min(14, Math.max(5, raycast(eye, midDir) - 2));
  const mid = endQ.clone().addScaledVector(midDir, midReach).setY(endQ.y + 5.5);
  const path = new THREE.CatmullRomCurve3([start, mid, endP], false, 'centripetal');
  const look0 = endQ.clone().setY(endQ.y + 2.5).addScaledVector(swing, -6);
  const DUR = 7600, t0 = performance.now() + 250;
  const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  camera.position.copy(start); controls.target.copy(look0); camera.lookAt(look0);
  let done = false, finishing = null;
  const end = () => {
    if (done) return; done = true;
    document.body.classList.remove('intro'); veil.classList.remove('on', 'slow');
    skipBtn.remove();
    for (const ev of ['pointerdown', 'keydown', 'wheel', 'touchstart']) removeEventListener(ev, cut, true);
    onEnd?.();
  };
  const cut = () => {                              // the reader takes over: settle on the table quickly
    if (finishing || done) return;
    finishing = { t0: performance.now(), p0: camera.position.clone(), q0: controls.target.clone() };
    document.body.classList.remove('intro'); veil.classList.remove('on', 'slow');
  };
  for (const ev of ['pointerdown', 'keydown', 'wheel', 'touchstart']) addEventListener(ev, cut, { capture: true, passive: true });
  const skipBtn = document.createElement('button'); skipBtn.id = 'introSkip'; skipBtn.type = 'button'; skipBtn.textContent = 'Skip';
  document.body.append(skipBtn);
  requestAnimationFrame(() => { veil.classList.add('slow'); veil.classList.remove('on'); });
  const q = new THREE.Vector3();
  tickers.push(now => {
    if (done) return false;
    if (finishing) {
      const k = Math.min(1, (now - finishing.t0) / 900), e = ease(k);
      camera.position.lerpVectors(finishing.p0, endP, e); controls.target.lerpVectors(finishing.q0, endQ, e);
      camera.lookAt(controls.target);
      if (k >= 1) end();
      return true;
    }
    const k = Math.max(0, Math.min(1, (now - t0) / DUR)), e = ease(k);
    camera.position.copy(path.getPointAt(e));
    q.lerpVectors(look0, endQ, ease(Math.min(1, k * 1.15)));
    controls.target.copy(q); camera.lookAt(q);
    if (k >= 1) end();
    redraw?.();
    return true;
  });
}

// links within the library leave through the dark too
export function fadeLinks() {
  document.addEventListener('click', e => {
    const a = e.target.closest?.('a[href]');
    if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (a.target && a.target !== '_self') return;
    const u = new URL(a.href, location.href);
    if (u.origin !== location.origin || !/\/library\/[^/]*\.html$/.test(u.pathname) || (u.pathname === location.pathname && u.search === location.search)) return;
    e.preventDefault();
    leave(() => location.assign(u.href));
  });
}
