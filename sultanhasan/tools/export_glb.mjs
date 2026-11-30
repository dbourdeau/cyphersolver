// Write model/sultanhasan.glb by running the viewer's own exporter in headless Chrome (software WebGL). usage: node tools/export_glb.mjs [url] [out]
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync, mkdirSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
const url = process.argv[2] || 'http://localhost:8801/', out = process.argv[3] || 'model/sultanhasan.glb';
mkdirSync(dirname(out), { recursive: true });
const chrome = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const port = 9333 + Math.floor(Math.random() * 500), profile = mkdtempSync(join(tmpdir(), 'glb-'));
const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--no-first-run', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets; for (let i = 0; i < 60; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (targets.length) break; } catch {} await sleep(250); }
let id = 0; const pending = new Map(); const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
ws.onmessage = ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails.exception?.description)); return r.result.result.value; };
try {
  await send('Page.enable'); await send('Page.navigate', { url: url + (url.includes('?') ? '&' : '?') + 'q=high&glb=' + Date.now() });
  for (let i = 0; i < 120; i++) { await sleep(250); try { if (await ev('!!window.__built && !!window.__exportGlb64')) break; } catch {} }
  const b64 = await ev('window.__exportGlb64()'); const buf = Buffer.from(b64, 'base64'); writeFileSync(out, buf);
  console.log('wrote', out, buf.length, 'bytes; magic', buf.subarray(0, 4).toString('latin1'), 'version', buf.readUInt32LE(4));
} finally { ws.close(); proc.kill(); await sleep(500); try { rmSync(profile, { recursive: true, force: true }); } catch {} }
