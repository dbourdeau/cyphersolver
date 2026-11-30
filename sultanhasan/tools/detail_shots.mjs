// BENCHMARK.md part 2: capture 8 eye-height views (every 45 degrees) from the start and every waypoint in tools/waypoints.json.
// usage: node tools/detail_shots.mjs [url] [outdir]      then: python -I tools/detail_score.py [outdir]
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync, mkdirSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const url = process.argv[2] || 'http://localhost:8801/';
const out = process.argv[3] || 'likeness/detail';
mkdirSync(out, { recursive: true });
const wp = JSON.parse(readFileSync('tools/waypoints.json', 'utf8'));
const spots = [wp.start, ...wp.points].filter(p => p.x != null);
const chrome = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const port = 9333 + Math.floor(Math.random() * 500), profile = mkdtempSync(join(tmpdir(), 'detail-'));
const W = 800, H = 500;
const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--no-first-run', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', `--window-size=${W},${H}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets; for (let i = 0; i < 60; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (targets.length) break; } catch {} await sleep(250); }
let id = 0; const pending = new Map(); const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
ws.onmessage = ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails.exception?.description)); return r.result.result.value; };
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '');
const index = [];
try {
  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: url + (url.includes('?') ? '&' : '?') + 'q=high&detail=' + Date.now() });
  for (let i = 0; i < 160; i++) { await sleep(250); try { if (await ev('!!window.__built && !!window.__portalAt')) break; } catch {} }
  await ev(`(() => { document.getElementById('ui').style.display = 'none'; const g = document.getElementById('grid'); if (g) g.click(); const {controls} = window.__view; controls.maxPolarAngle = Math.PI; })()`);
  for (const p of spots){
    const y = (p.y == null ? 1.9 : p.y) + 1.7, [px, pz] = p.eye || [p.x, p.z];      // eye: the most open point near the waypoint (tools/waypoints.json)
    for (let k = 0; k < 8; k++){
      const a = k * Math.PI / 4, tx = px + 5 * Math.cos(a), tz = pz + 5 * Math.sin(a);
      await ev(`(() => { const {camera, controls, renderer, scene} = window.__view; camera.fov = 70; camera.near = .1; camera.updateProjectionMatrix(); camera.position.set(${px}, ${y}, ${pz}); controls.target.set(${tx}, ${y + .4}, ${tz}); controls.update(); renderer.render(scene, camera); })()`);
      await sleep(350);
      const name = `${slug(p.name)}__${k * 45}`;
      const r = await send('Page.captureScreenshot', { format: 'png' }); writeFileSync(join(out, name + '.png'), Buffer.from(r.result.data, 'base64'));
      index.push({ name, spot: p.name, deg: k * 45 });
    }
    console.log('shot', p.name);
  }
  writeFileSync(join(out, 'index.json'), JSON.stringify(index, null, 1));
} finally { ws.close(); proc.kill(); await sleep(500); try { rmSync(profile, { recursive: true, force: true }); } catch {} }
