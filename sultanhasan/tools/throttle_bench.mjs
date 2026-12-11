// Run the viewer's gate in a separate headless Chrome (throwaway profile) with software WebGL (SwiftShader),
// a phone viewport and user agent, and a CPU throttle, as a proxy for a weak device.
// usage: node tools/throttle_bench.mjs [url] [rates, e.g. 1,4,6] [net: none | slow4g]
// slow4g = Lighthouse's mobile network profile (150 ms RTT, 1.6 Mbit/s down, 750 kbit/s up); 4x CPU is Lighthouse's mobile CPU slowdown.
// Targets from outside this project: first model frame <= 2500 ms (Core Web Vitals 'good' LCP), total blocking time <= 200 ms (Lighthouse 'good'),
// sustained animation >= 30 fps on the low-end proxy (60 fps is the usual ideal).
// needs: Chrome at the default path, Node 22+ (built-in WebSocket), the viewer served at the url.
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const url = process.argv[2] || 'http://localhost:8801/';
const rates = (process.argv[3] || '1,4,6').split(',').map(Number);
const net = process.argv[4] || 'none';
const chrome = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const port = 9333 + Math.floor(Math.random() * 500);
const profile = mkdtempSync(join(tmpdir(), 'throttle-'));
const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--no-first-run',
  '--no-default-browser-check', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--window-size=375,812', 'about:blank'],
  { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function json(path, method = 'GET') { const r = await fetch(`http://127.0.0.1:${port}${path}`, { method }); return r.json(); }
let targets;
for (let i = 0; i < 60; i++) { try { targets = await json('/json/list'); if (targets.length) break; } catch {} await sleep(250); }
if (!targets?.length) { proc.kill(); throw new Error('Chrome did not start'); }

let id = 0; const pending = new Map();
const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
ws.onmessage = ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const evalJs = async expr => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails.exception?.description || r.result.exceptionDetails.text)); return r.result.result.value; };

await send('Page.enable'); await send('Network.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 375, height: 812, deviceScaleFactor: 2, mobile: true });
await send('Emulation.setUserAgentOverride', { userAgent: 'Mozilla/5.0 (Linux; Android 11; Moto G Power) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Mobile Safari/537.36' });
await send('Emulation.setTouchEmulationEnabled', { enabled: true });
const out = [];
try {
  for (const rate of rates) {
    await send('Network.clearBrowserCache');
    await send('Emulation.setCPUThrottlingRate', { rate });
    await send('Network.emulateNetworkConditions', net === 'slow4g' ? { offline: false, latency: 150, downloadThroughput: 1.6 * 1024 * 1024 / 8, uploadThroughput: 750 * 1024 / 8 } : { offline: false, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });
    const t0 = Date.now();
    await send('Page.navigate', { url: url + (url.includes('?') ? '&' : '?') + 'tb=' + rate + '_' + Date.now() });
    let ready = false; for (let i = 0; i < 240 && !ready; i++) { await sleep(250); try { ready = await evalJs('!!window.__buildMs && !!window.__gate'); } catch {} }
    if (!ready) { out.push({ rate, error: 'viewer did not finish building in 60 s' }); continue; }
    const wall = Date.now() - t0;
    if (url.includes('gate')) { let dt = null; for (let i = 0; i < 160 && !dt; i++) { await sleep(250); try { dt = await evalJs('window.__deviceTest ? window.__deviceTest.join("\\n") : null'); } catch {} } out.push({ rate, net, device_test: dt }); continue; }
    const fps = await evalJs(`new Promise(res => { const {camera, controls} = window.__view; let n = 0, worst = 0, last = performance.now(); const t0 = last; const f = () => { const now = performance.now(); worst = Math.max(worst, now - last); last = now; camera.position.x += 0.02; controls.dispatchEvent({type: 'change'}); n++; if (now - t0 < 2500) requestAnimationFrame(f); else res({fps: +(n / ((now - t0) / 1000)).toFixed(1), worst_frame_ms: Math.round(worst)}); }; requestAnimationFrame(f); })`);
    const load = await evalJs('({first_model_frame_ms: Math.round(window.__boot + window.__firstRender), module_load_ms: Math.round(window.__boot), tbt_ms: Math.round(window.__tbt), longest_task_ms: Math.max(0, ...window.__long), long_tasks: window.__long, build_ms_page: window.__buildMs, fetch_ms_page: window.__fetchMs, first_render_page: window.__firstRender, win_debug: window.__winDebug})');
    const g = await evalJs('(async () => { const g = await window.__gate(); const gl = document.createElement("canvas").getContext("webgl2"); const dbg = gl && gl.getExtension("WEBGL_debug_renderer_info"); return {...g, renderer: dbg ? gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) : "unknown", ua: navigator.userAgent.slice(0, 50), cores: navigator.hardwareConcurrency}; })()');
    out.push({ rate, net, navigate_to_gate_ms: wall, ...load, ...fps, ...g });
  }
} finally { ws.close(); proc.kill(); await sleep(500); try { rmSync(profile, { recursive: true, force: true }); } catch {} }
console.log(JSON.stringify(out, null, 1));
