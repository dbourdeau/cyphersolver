// Open rooms.html?room=... (the reading room's room page) in headless Chrome at a given viewport, wait for the room inside its iframe,
// switch on Fly around, hold W for 2 s and report how far the camera moved. usage: node tools/rooms_page_test.mjs <url> <width> <height> <mobile 0|1> <outdir> <prefix>
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync, mkdirSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const [url, W, H, mobile, out = 'likeness', prefix = 'rooms'] = process.argv.slice(2);
mkdirSync(out, { recursive: true });
const chrome = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const port = 9333 + Math.floor(Math.random() * 500), profile = mkdtempSync(join(tmpdir(), 'rp-'));
const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--no-first-run', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', `--window-size=${W},${H}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets; for (let i = 0; i < 60; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (targets.length) break; } catch {} await sleep(250); }
let id = 0; const pending = new Map(), errors = []; const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
ws.onmessage = ev => { const m = JSON.parse(ev.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  else if (m.method === 'Runtime.exceptionThrown') errors.push('exception: ' + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text).slice(0, 240));
  else if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errors.push('console.error: ' + m.params.args.map(a => a.value ?? a.description ?? '').join(' ').slice(0, 240));
  else if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push('log: ' + m.params.entry.text.slice(0, 160) + ' ' + (m.params.entry.url || '')); };
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails.exception?.description)); return r.result.result.value; };
const shot = async name => { await sleep(1200); writeFileSync(join(out, `${prefix}_${name}.png`), Buffer.from((await send('Page.captureScreenshot', { format: 'png' })).result.data, 'base64')); console.log('wrote', `${prefix}_${name}`); };
try {
  await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: +W, height: +H, deviceScaleFactor: mobile === '1' ? 2 : 1, mobile: mobile === '1' });
  if (mobile === '1') { await send('Emulation.setUserAgentOverride', { userAgent: 'Mozilla/5.0 (Linux; Android 11; Moto G Power) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Mobile Safari/537.36' }); await send('Emulation.setTouchEmulationEnabled', { enabled: true }); }
  await send('Page.navigate', { url });
  let ok = false; for (let i = 0; i < 200 && !ok; i++) { await sleep(250); try { ok = await ev(`!!document.getElementById('model')?.contentWindow?.__b`); } catch {} }
  console.log('room page + iframe viewer present:', ok);
  if (ok) {
    const state = await ev(`(async () => { const w = document.getElementById('model').contentWindow; await w.__b.roomReady; const nav = [...document.querySelectorAll('nav a')].map(a => a.textContent + (a.hasAttribute('aria-current') ? ' (current)' : ''));
      return { title: document.title, nav, sultanVisible: !document.getElementById('sultanHasanRoom').hidden, mogilaVisible: !document.getElementById('mogilaRoom').hidden, iframeSize: [w.innerWidth, w.innerHeight], far: w.__b.camera.far, fov: w.__b.camera.fov }; })()`);
    console.log('state', JSON.stringify(state)); await shot('default');
    const fly = await ev(`(async () => { const w = document.getElementById('model').contentWindow, d = w.document, b = d.getElementById('fly'); if (!b) return {error: 'no fly button'};
      const p0 = w.__b.camera.position.clone(); b.click(); const label = b.textContent;
      const key = (t, code, shift) => w.dispatchEvent(new w.KeyboardEvent(t, {code, bubbles: true}));
      key('keydown', 'KeyW'); if (${mobile === '1' ? 'false' : 'true'}) key('keydown', 'ShiftLeft'); await new Promise(r => setTimeout(r, 2000)); key('keyup', 'KeyW'); key('keyup', 'ShiftLeft');
      const p1 = w.__b.camera.position; return {label, movedUnits: +p0.distanceTo(p1).toFixed(1), movedMetres: +(p0.distanceTo(p1) * .18).toFixed(1), speedUnitsPerS: +(p0.distanceTo(p1) / 2).toFixed(1)}; })()`);
    console.log('fly', JSON.stringify(fly)); await shot('after_flying');
  }
  console.log('errors:', errors.length ? '\n  ' + [...new Set(errors)].slice(0, 8).join('\n  ') : 'none');
} finally { ws.close(); proc.kill(); await sleep(500); try { rmSync(profile, { recursive: true, force: true }); } catch {} }
