import json, sys, cv2, numpy as np, dstretch as D
img, M = D.img, D.M
K = json.load(open('C:/Users/dbour/cypher-signrev/targets/ljs51corpus/keys_eye/1r.2.json', encoding='utf-8'))
V1 = {r[0]: r[1] for r in K['reading']['verse_1']['letters']}
S = 5
cache = {}
def line_ds(ln):
    ids = [k for k in M if k.startswith(ln + '.')]
    y0 = min(M[k][1] for k in ids) - 110; y1 = max(M[k][3] for k in ids) + 12
    x0 = min(M[k][0] for k in ids) - 220; x1 = max(M[k][2] for k in ids) + 40
    x0 = max(0, x0); y0 = max(0, y0)
    c = img[y0:y1, x0:x1]
    return D.dstretch(c, 'lab'), x0, y0
def tile(i, lab):
    ln = i.split('.')[0]
    if ln not in cache: cache[ln] = line_ds(ln)
    d, x0, y0 = cache[ln]
    b = M[i]
    xa, xb = max(0, b[0] - 26 - x0), b[2] + 26 - x0
    ya, yb = max(0, b[1] - 90 - y0), b[1] + 30 - y0     # the red letter zone and the top of the sign
    t = cv2.resize(d[ya:yb, xa:xb], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
    t = cv2.copyMakeBorder(t, 34, 0, 0, 8, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(t, lab, (4, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
    return t
TR = {'ب':'b','ا':'a','م':'m','ي':'y','ر':'r','ل':'l','و':'w','ن':'n','غ':'gh','ض':'D','ف':'f','ذ':'dh','س':'s','ه':'h','ق':'q','ت':'t','ع':'3','ك':'k','ز':'z'}
def sheet(name, items):
    ts = [tile(i, lab) for i, lab in items]
    rows = []; row = []; w = 0
    for t in ts:
        if w + t.shape[1] > 2400 and row:
            rows.append(row); row = []; w = 0
        row.append(t); w += t.shape[1]
    rows.append(row)
    out = []
    for r in rows:
        h = max(t.shape[0] for t in r)
        r = [cv2.copyMakeBorder(t, 0, h - t.shape[0], 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for t in r]
        rr = np.hstack(r); rr = cv2.copyMakeBorder(rr, 0, 8, 0, 2400 - rr.shape[1] if rr.shape[1] < 2400 else 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
        out.append(rr[:, :2400] if rr.shape[1] >= 2400 else rr)
    o = np.vstack(out); cv2.imwrite(name, o, [cv2.IMWRITE_JPEG_QUALITY, 88]); print(name, o.shape)
order = sorted(V1, key=lambda i: (TR[V1[i]], [int(x) for x in i.split('.')]))
items = [(i, '%s %s' % (TR[V1[i]], i)) for i in order]
sheet('ref1.jpg', items[:20]); sheet('ref2.jpg', items[20:])
sheet('unk.jpg', [(i, '? ' + i) for i in ['4.12','4.13','4.14','5.1','5.2','5.3','5.4','5.8','5.11','5.12','6.1','6.2','6.3','6.5','6.8','6.9','6.11','6.12','7.1','7.2','7.8']])
