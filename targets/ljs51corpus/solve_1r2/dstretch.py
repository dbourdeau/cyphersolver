import json, sys
import cv2, numpy as np
IM = 'C:/Users/dbour/cypher/output/ljs51/'
img = cv2.imread(IM + 'master/0084_0006.tif')
M = json.load(open(IM + 'red_1r/review/master_boxes.json'))
def dstretch(c, space='lab', scale=40.0):
    x = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float64) if space == 'lab' else c.astype(np.float64)
    # remove slow background
    for k in range(3):
        x[..., k] -= cv2.GaussianBlur(x[..., k], (0, 0), 25)
    f = x.reshape(-1, 3)
    mu = f.mean(0); cov = np.cov((f - mu).T)
    w, v = np.linalg.eigh(cov)
    T = v @ np.diag(scale / np.sqrt(w + 1e-6)) @ v.T
    y = (f - mu) @ T.T
    y = y.reshape(x.shape)
    if space == 'lab':
        y[..., 0] = np.clip(y[..., 0] + 150, 0, 255); y[..., 1:] = np.clip(y[..., 1:] + 128, 0, 255)
        return cv2.cvtColor(y.astype(np.uint8), cv2.COLOR_LAB2BGR)
    return np.clip(y + 128, 0, 255).astype(np.uint8)
def redonly(c):
    lab = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32)
    a = lab[..., 1] - cv2.GaussianBlur(lab[..., 1], (0, 0), 20)
    b = lab[..., 2] - cv2.GaussianBlur(lab[..., 2], (0, 0), 20)
    L = lab[..., 0] - cv2.GaussianBlur(lab[..., 0], (0, 0), 20)
    r = a + 0.3 * b                        # red-brown axis
    r[L < -18] = 0                          # drop black ink
    r = cv2.bilateralFilter(r, 5, 6, 3)
    v = np.clip(r * 22, 0, 255)
    return cv2.cvtColor(255 - v.astype(np.uint8), cv2.COLOR_GRAY2BGR)
S = 3
for ln in (sys.argv[1:] if __name__ == "__main__" else []):
    ids = [k for k in M if k.startswith(ln + '.')]
    y0 = min(M[k][1] for k in ids) - 85; y1 = max(M[k][3] for k in ids) + 10
    x0 = min(M[k][0] for k in ids) - 200; x1 = max(M[k][2] for k in ids) + 30
    c = img[y0:y1, x0:x1]
    outs = [c, dstretch(c, 'lab'), redonly(c)]
    outs = [cv2.resize(o, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC) for o in outs]
    for o in outs:
        for k in ids:
            b = M[k]; cx = int(((b[0] + b[2]) / 2 - x0) * S)
            cv2.putText(o, k.split('.')[1], (cx - 10, o.shape[0] - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 120, 0), 2)
    full = np.vstack(outs)
    h = full.shape[1] // 2
    cv2.imwrite(f'ds{ln}_R.jpg', full[:, h - 40:], [cv2.IMWRITE_JPEG_QUALITY, 92])
    cv2.imwrite(f'ds{ln}_L.jpg', full[:, :h + 40], [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(ln, full.shape)
