// BENCHMARK.md part 3: render the model from the camera matched to each reference in tools/likeness_views.json, and write
// side-by-side pairs (reference | model) to likeness/pairs/ (git-ignored: the references are not redistributed).
// usage: node tools/likeness_shots.mjs [url]      then score the pairs (edge overlap: python -I tools/likeness_score.py; reviewer: see BENCHMARK.md)
import { spawn, execFileSync } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync, mkdirSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const url = process.argv[2] || 'http://localhost:8801/';
const out = 'likeness/pairs'; mkdirSync(out, { recursive: true });
const V = JSON.parse(readFileSync('tools/likeness_views.json', 'utf8')).views;
const chrome = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const port = 9333 + Math.floor(Math.random() * 500), profile = mkdtempSync(join(tmpdir(), 'like-'));
const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--no-first-run', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--window-size=1000,800', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets; for (let i = 0; i < 60; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (targets.length) break; } catch {} await sleep(250); }
let id = 0; const pending = new Map(); const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
ws.onmessage = ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails.exception?.description)); return r.result.result.value; };
try {
  await send('Page.enable');
  await send('Page.navigate', { url: url + (url.includes('?') ? '&' : '?') + 'q=high&like=' + Date.now() + (process.env.LOOK ? '&look=' + process.env.LOOK : '') });
  for (let i = 0; i < 160; i++) { await sleep(250); try { if (await ev('!!window.__built && !!window.__portalAt')) break; } catch {} }
  await ev(`(() => { document.getElementById('ui').style.display = 'none'; const g = document.getElementById('grid'); if (g) g.click(); window.__view.controls.maxPolarAngle = Math.PI; })()`);
  const [ox, oz] = await ev('window.__portalAt');
  for (const v of V){
    const [x0, y0, x1, y1] = v.crop, H = 700, W = Math.round(H * (x1 - x0) / (y1 - y0));
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
    const pos = v.portal ? [ox + 0.447 * 75, 21, oz - 0.894 * 75] : v.pos, tgt = v.portal ? [ox, 21, oz] : v.target;
    await ev(`(() => { const {camera, controls, renderer, scene} = window.__view; renderer.setSize(${W}, ${H}); camera.aspect = ${W / H}; camera.fov = ${v.fov}; camera.near = .1; camera.far = 3000; camera.updateProjectionMatrix(); camera.position.set(${pos}); controls.target.set(${tgt}); controls.update(); renderer.render(scene, camera); })()`);
    await sleep(900);
    const r = await send('Page.captureScreenshot', { format: 'png' }); writeFileSync(join(out, v.id + '_model.png'), Buffer.from(r.result.data, 'base64'));
    console.log('shot', v.id);
  }
} finally { ws.close(); proc.kill(); await sleep(500); try { rmSync(profile, { recursive: true, force: true }); } catch {} }
execFileSync('python', ['-I', 'tools/likeness_pairs.py'], { stdio: 'inherit' });
