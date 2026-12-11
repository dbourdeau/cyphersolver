// Open the real reading-room viewer (book.js) with a room parameter in headless Chrome, wait for the room, report console errors, save screenshots.
// usage: node tools/book_test.mjs "<url>" <outdir> <prefix>
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync, mkdirSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const url = process.argv[2], out = process.argv[3] || 'likeness', prefix = process.argv[4] || 'book';
mkdirSync(out, { recursive: true });
const chrome = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const port = 9333 + Math.floor(Math.random() * 500), profile = mkdtempSync(join(tmpdir(), 'book-'));
const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--no-first-run', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--window-size=1100,760', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets; for (let i = 0; i < 60; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (targets.length) break; } catch {} await sleep(250); }
let id = 0; const pending = new Map(), errors = []; const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
ws.onmessage = ev => { const m = JSON.parse(ev.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  else if (m.method === 'Runtime.exceptionThrown') errors.push('exception: ' + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text).slice(0, 300));
  else if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errors.push('console.error: ' + m.params.args.map(a => a.value ?? a.description ?? '').join(' ').slice(0, 300));
  else if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push('log: ' + m.params.entry.text.slice(0, 200) + ' ' + (m.params.entry.url || '')); };
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails.exception?.description)); return r.result.result.value; };
const shot = async name => { await sleep(1200); writeFileSync(join(out, `${prefix}_${name}.png`), Buffer.from((await send('Page.captureScreenshot', { format: 'png' })).result.data, 'base64')); console.log('wrote', `${prefix}_${name}`); };
try {
  await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1100, height: 760, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url });
  let ready = false; for (let i = 0; i < 160 && !ready; i++) { await sleep(250); try { ready = await ev('!!window.__b'); } catch {} }
  console.log('viewer object present:', ready);
  if (ready) {
    const loaded = await Promise.race([ev('window.__b.roomReady.then(() => true)'), sleep(90000).then(() => 'timeout')]);
    console.log('room ready:', loaded);
    await ev('window.__b.markDirty()'); await shot('default_view');
    await ev(`(() => { const {camera, controls} = window.__b; camera.position.set(2.6, 5.6, 16.5); controls.target.set(0, 4.6, -1.8); controls.update(); window.__b.markDirty(); })()`); await shot('home_pose');
    await ev(`(() => { const {camera, controls} = window.__b; camera.position.set(40, 8, 30); controls.target.set(-60, 30, -10); controls.update(); window.__b.markDirty(); })()`); await shot('looking_out');
    const info = await ev(`({far: window.__b.camera.far, fov: window.__b.camera.fov, pos: window.__b.camera.position.toArray().map(v => +v.toFixed(1)), maxDistance: window.__b.controls.maxDistance})`);
    console.log('camera', JSON.stringify(info));
  }
  console.log('errors:', errors.length ? '\n  ' + [...new Set(errors)].slice(0, 10).join('\n  ') : 'none');
} finally { ws.close(); proc.kill(); await sleep(500); try { rmSync(profile, { recursive: true, force: true }); } catch {} }
