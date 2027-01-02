"""Guided review of a CTTS project in the browser: one small task per screen, saved back into CTTS's own files.

CTTS is the reference tool, but it is hard to learn. This page walks a person through the same corrections
(fix flagged boxes, add missed signs, check each symbol type side by side) and writes the result to the CTTS project's
positions/<image>_positions.txt and colors.txt, so the corrected project still opens in CTTS.

  python review_server.py PROJECT_DIR [--port 8792]
PROJECT_DIR holds ctts/ (the CTTS project), boxes.json and labels_*.json (for the list of missed signs).
Local only: binds 127.0.0.1.
"""
import argparse
import json
import mimetypes
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from to_ctts import color_set

HERE = Path(__file__).resolve().parent


def load_project(proj):
    ct = proj / 'ctts'
    colors = color_set()
    names = {}
    for line in (ct / 'colors.txt').read_text(encoding='utf-8').splitlines():
        p = line.split(';')
        if len(p) >= 2 and p[1]:
            names[p[0]] = p[1]
    boxes = []
    images = sorted(f.name for f in ct.glob('*.png') if not f.name.endswith('_negative.png'))
    for img in images:
        pf = ct / 'positions' / f'{img[:-4]}_positions.txt'
        if not pf.exists():
            continue
        for line in pf.read_text(encoding='utf-8').splitlines():
            v = line.replace(',', '.').split()
            if len(v) != 5:
                continue
            idx = int(v[4])
            label = names.get(colors[idx], '?') if idx < len(colors) else '?'
            boxes.append({'img': img, 'x': float(v[0]), 'y': float(v[1]), 'w': float(v[2]), 'h': float(v[3]), 'label': label})
    # missed signs reported by the first pass, located between two of the original candidate boxes
    missed = []
    orig = json.loads((proj / 'boxes.json').read_text(encoding='utf-8')) if (proj / 'boxes.json').exists() else {}
    for lf in sorted(proj.glob('labels_*.json')):
        lab = json.loads(lf.read_text(encoding='utf-8'))
        for m in lab.get('missed', []):
            bx = {str(b['n']): b for b in orig.get(m['band'], [])}
            ends = [bx[k] for k in str(m.get('between', '')).replace('after', '').replace(' ', '').split('-') if k in bx]
            if not ends:
                continue
            x0 = min(b['x'] for b in ends); x1 = max(b['x'] + b['w'] for b in ends)
            y0 = min(b['y'] for b in ends); y1 = max(b['y'] + b['h'] for b in ends)
            if len(ends) == 1:
                x1 += 250
            missed.append({'img': m['band'], 'x': x0, 'y': y0, 'w': x1 - x0, 'h': y1 - y0, 'label': m['label']})
    return {'images': images, 'boxes': boxes, 'missed': missed}


def save_project(proj, data):
    ct = proj / 'ctts'
    colors = color_set()
    old = {}
    for line in (ct / 'colors.txt').read_text(encoding='utf-8').splitlines():
        p = line.split(';')
        if len(p) >= 2 and p[1]:
            old[p[1]] = p[0]
    names = []
    for b in data['boxes']:
        if b['label'] not in names:
            names.append(b['label'])
    # keep each existing type on its colour; new types take the next free colour
    used = {old[n] for n in names if n in old}
    free = [c for c in colors if c not in used]
    col = {}
    for n in names:
        col[n] = old[n] if n in old else free.pop(0)
    idx = {c: i for i, c in enumerate(colors)}
    for img in data['images']:
        rows = [b for b in data['boxes'] if b['img'] == img]
        with open(ct / 'positions' / f'{img[:-4]}_positions.txt', 'w', encoding='utf-8', newline='\n') as fh:
            for b in rows:
                fh.write('%f %f %f %f %3d\n' % (b['x'], b['y'], b['w'], b['h'], idx[col[b['label']]]))
    order = {n: k for k, n in enumerate(sorted(names, key=lambda n: ('!' in n, n.startswith('_'), n)))}
    by_col = {col[n]: n for n in names}
    with open(ct / 'colors.txt', 'w', encoding='utf-8', newline='\n') as fh:
        for c in colors:
            n = by_col.get(c)
            fh.write(f'{c};{n};{order[n]}\n' if n else f'{c};;null\n')
    log = proj / 'review_log.jsonl'
    with open(log, 'a', encoding='utf-8') as fh:
        fh.write(json.dumps({'saved': time.strftime('%Y-%m-%d %H:%M:%S'), 'signs': len(data['boxes']), 'types': len(names),
                             'seconds_active': data.get('seconds_active'), 'step': data.get('step')}) + '\n')
    (proj / 'review_progress.json').write_text(json.dumps({'done': data.get('done', [])}), encoding='utf-8')
    return len(data['boxes']), len(names)


def make_handler(proj):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def send(self, code, body, ctype):
            self.send_response(code)
            self.send_header('Content-Type', ctype)
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            p = self.path.split('?')[0]
            if p in ('/', '/index.html'):
                return self.send(200, (HERE / 'review_app.html').read_bytes(), 'text/html; charset=utf-8')
            if p == '/project':
                d = load_project(proj)
                prog = proj / 'review_progress.json'
                d['done'] = json.loads(prog.read_text(encoding='utf-8'))['done'] if prog.exists() else []
                return self.send(200, json.dumps(d).encode(), 'application/json')
            if p.startswith('/img/'):
                f = proj / 'ctts' / Path(p[5:]).name
                if f.exists():
                    return self.send(200, f.read_bytes(), mimetypes.guess_type(f.name)[0] or 'image/png')
            self.send(404, b'not found', 'text/plain')

        def do_POST(self):
            if self.path != '/save':
                return self.send(404, b'', 'text/plain')
            n = int(self.headers.get('Content-Length', 0))
            data = json.loads(self.rfile.read(n))
            signs, types = save_project(proj, data)
            self.send(200, json.dumps({'signs': signs, 'types': types}).encode(), 'application/json')
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('project'); ap.add_argument('--port', type=int, default=8792)
    a = ap.parse_args()
    proj = Path(a.project).resolve()
    srv = ThreadingHTTPServer(('127.0.0.1', a.port), make_handler(proj))
    print(f'review page: http://127.0.0.1:{a.port}/  (project {proj})', flush=True)
    srv.serve_forever()


if __name__ == '__main__':
    main()
