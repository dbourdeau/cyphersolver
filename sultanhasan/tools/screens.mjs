// Capture fixed views of the model in headless Chrome (software WebGL) for the likeness comparison.
// usage: node tools/screens.mjs [url] [outdir]      (the viewer must be served at url)
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync, mkdirSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const url = process.argv[2] || 'http://localhost:8801/';
const out = process.argv[3] || 'likeness';
mkdirSync(out, { recursive: true });
const chrome = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const port = 9333 + Math.floor(Math.random() * 500), profile = mkdtempSync(join(tmpdir(), 'screens-'));
const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--no-first-run', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--window-size=1100,800', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets; for (let i = 0; i < 60; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (targets.length) break; } catch {} await sleep(250); }
let id = 0; const pending = new Map(); const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
ws.onmessage = ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails.exception?.description)); return r.result.result.value; };
const shot = async name => { await sleep(900); const r = await send('Page.captureScreenshot', { format: 'png' }); writeFileSync(join(out, name + '.png'), Buffer.from(r.result.data, 'base64')); console.log('wrote', name); };
try {
  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1100, height: 800, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: url + (url.includes('?') ? '&' : '?') + 'q=high&shots=' + Date.now() });
  for (let i = 0; i < 120; i++) { await sleep(250); try { if (await ev('!!window.__built && !!window.__portalAt')) break; } catch {} }
  await ev(`(() => { document.getElementById('ui').style.display = 'none'; document.getElementById('grid').click(); const {controls} = window.__view; controls.maxPolarAngle = Math.PI; })()`);
  const set = (pos, tgt, fov = 45) => ev(`(() => { const {camera, controls} = window.__view; camera.fov = ${fov}; camera.updateProjectionMatrix(); camera.position.set(${pos}); controls.target.set(${tgt}); controls.update(); document.getElementById('ui-toggle').click(); document.getElementById('ui-toggle').click(); })()`);
  const [ox, oz] = await ev('window.__portalAt');
  await set(`${ox + 0.447 * 62}, 22, ${oz - 0.894 * 62}`, `${ox}, 19, ${oz}`); await shot('model_portal_front');
  await set('-150, 85, 150', '15, 20, 0'); await shot('model_overview');
  await ev(`document.getElementById('cut').click()`);
  await set('8, 28, 175', '8, 26, 0', 30); await shot('model_section');
  await ev(`document.getElementById('cut').click()`);
  await set('47.5, 21, 0.4', '68, 21, 0.4', 78); await shot('model_tomb_east_wall');
  await set('-30, 60, 40', '0, 12, 0', 50); await shot('model_sahn_from_above');
  await set('120, 20, 6', '58, 19, 0', 58); await shot('model_qibla_front');
  await set('105, 58, 40', '43.5, 58, 29.5', 40); await shot('model_minaret');
  await set('15, 24, 85', '15, 22, 30', 50); await shot('model_street_front');
  await set('98, 50, 40', '57.6, 46, 0.4', 40); await shot('model_dome');
  await set('36, 5.6, -0.2', '-30, 11, -0.2', 67); await shot('model_room_default');
  await set('26, 5.6, -0.2', '44, 9, -0.2', 67); await shot('model_room_back');
  await set('-12, 6, 6', '14, 13, 12', 70); await shot('model_sahn_corner');
} finally { ws.close(); proc.kill(); await sleep(500); try { rmSync(profile, { recursive: true, force: true }); } catch {} }
