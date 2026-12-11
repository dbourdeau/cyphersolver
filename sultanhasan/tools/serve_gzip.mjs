// Tiny static server with gzip, like a real host (python -m http.server sends everything uncompressed).
// usage: node tools/serve_gzip.mjs [port] [dir]
import http from 'node:http';
import { createReadStream, statSync } from 'node:fs';
import { createGzip } from 'node:zlib';
import { join, extname, normalize } from 'node:path';
const port = +(process.argv[2] || 8802), root = process.argv[3] || '.';
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.css': 'text/css', '.md': 'text/plain' };
http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname); if (p.endsWith('/')) p += 'index.html';
  const f = normalize(join(root, p)); let st;
  try { st = statSync(f); if (!st.isFile()) throw 0; } catch { res.writeHead(404); return res.end('not found'); }
  const ext = extname(f), gz = /gzip/.test(req.headers['accept-encoding'] || '') && ['.html', '.js', '.json', '.css'].includes(ext);
  const h = { 'Content-Type': types[ext] || 'application/octet-stream', 'Cache-Control': 'public, max-age=300' };
  if (gz) { h['Content-Encoding'] = 'gzip'; h['Vary'] = 'Accept-Encoding'; } else h['Content-Length'] = st.size;
  res.writeHead(200, h); const s = createReadStream(f); (gz ? s.pipe(createGzip({ level: 6 })) : s).pipe(res);
}).listen(port, () => console.log('serving', root, 'on', port));
