"""Read a CTTS project back as manuscript lines of signs, e.g. after a person has corrected it.

  python project_lines.py PROJECT_DIR OUT.txt [--bands 1,2] [--ctts ctts]

Lines come from the line numbers of boxes.json: a straight line is fitted through each one, and every box of the saved
project goes to the nearest. Clear words, junk and the `?`, `!split`, `!part` flags are dropped. Empty lines stay ("_").
"""
import argparse, json, re
from pathlib import Path
import numpy as np


def project_lines(proj, ctts='ctts', bands=None):
    proj = Path(proj); boxes = json.load(open(proj / 'boxes.json', encoding='utf-8'))
    names = [l.rstrip('\n').split(';')[1] for l in open(proj / ctts / 'colors.txt', encoding='utf-8') if l.strip()]
    out = []
    for img in sorted(boxes):
        if bands and int(re.search(r'_b(\d+)', img)[1]) not in bands:
            continue
        fits = {}
        for k in sorted({b['line'] for b in boxes[img]}):
            B = [b for b in boxes[img] if b['line'] == k]
            x = np.array([b['x'] + b['w'] / 2 for b in B]); y = np.array([b['y'] + b['h'] / 2 for b in B])
            keep = abs(y - np.median(y)) < 40
            fits[k] = np.polyfit(x[keep], y[keep], 1) if keep.sum() > 5 else (0, np.median(y))
        rows = {k: [] for k in fits}
        for l in open(proj / ctts / 'positions' / (img[:-4] + '_positions.txt'), encoding='utf-8'):
            if not l.strip():
                continue
            x, y, w, h, t = l.split(); x, y, w, h = map(float, (x, y, w, h))
            cx, cy = x + w / 2, y + h / 2
            k = min(fits, key=lambda k: abs(np.polyval(fits[k], cx) - cy)); rows[k].append((cx, names[int(float(t))]))
        for k in fits:
            s = [re.sub(r'\s*!(split|part)', '', n).lstrip('?') or '?' for _, n in sorted(rows[k])]
            s = [c for c in s if not c.startswith(('_junk', '_clear'))]
            while s and s[-1] == 'dash':       # a stroke that fills out the line is not a sign
                s.pop()
            out.append(s)
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('project'); ap.add_argument('out')
    ap.add_argument('--bands'); ap.add_argument('--ctts', default='ctts'); a = ap.parse_args()
    L = project_lines(a.project, a.ctts, {int(b) for b in a.bands.split(',')} if a.bands else None)
    Path(a.out).write_text('\n'.join(' '.join(l) or '_' for l in L) + '\n', encoding='utf-8', newline='\n')
    print(a.out, len(L), 'lines', [len(l) for l in L])
