import json, sys
import cv2, numpy as np
import dstretch as D
img, M = D.img, D.M
S = 6
def line_ds(ln):
    ids = [k for k in M if k.startswith(ln + '.')]
    y0 = min(M[k][1] for k in ids) - 100; y1 = max(M[k][3] for k in ids) + 12
    x0 = min(M[k][0] for k in ids) - 220; x1 = max(M[k][2] for k in ids) + 40
    c = img[y0:y1, x0:x1]
    return c, D.dstretch(c, 'lab'), x0, y0
cache = {}
def tile(i):
    ln = i.split('.')[0]
    if ln not in cache: cache[ln] = line_ds(ln)
    c, d, x0, y0 = cache[ln]
    b = M[i]
    xa, xb = b[0] - 22 - x0, b[2] + 22 - x0
    ya, yb = b[1] - 80 - y0, b[3] + 6 - y0
    t1 = cv2.resize(c[ya:yb, xa:xb], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
    t2 = cv2.resize(d[ya:yb, xa:xb], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
    t = np.vstack([t2, t1])
    cv2.putText(t, i, (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 4); cv2.putText(t, i, (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)
    return t
for a in sys.argv[1:]:
    name, ids = a.split('=')
    ts = [tile(i) for i in ids.split(',')]
    h = max(t.shape[0] for t in ts)
    ts = [cv2.copyMakeBorder(t, 0, h - t.shape[0], 0, 10, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for t in ts]
    cv2.imwrite(f'dt_{name}.jpg', np.hstack(ts), [cv2.IMWRITE_JPEG_QUALITY, 90]); print(name, np.hstack(ts).shape)
