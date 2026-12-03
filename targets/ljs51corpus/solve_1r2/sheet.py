import cv2, numpy as np, dstretch as D
img, M = D.img, D.M
rows = []
W = None
for ln, lab in (('4', 'line 4 (verse 2 starts at 4.12, left end): f-t-y'), ('5', 'line 5: sh-r-y-f | 3-a-d | b-a-l-m-T'), ('6', 'line 6: y-h | t-l-y | a-l-d-r-a-r-y | (faded l)'), ('7', 'line 7: y-th | a-b-n | th-a-y-r')):
    ids = [k for k in M if k.startswith(ln + '.')]
    y0 = min(M[k][1] for k in ids) - 95; y1 = max(M[k][3] for k in ids) + 10
    x0 = min(M[k][0] for k in ids) - 240; x1 = max(M[k][2] for k in ids) + 30
    c = img[y0:y1, x0:x1]; d = D.dstretch(c, 'lab')
    for k in ids:
        cv2.putText(d, k.split('.')[1], (M[k][0] - x0 + 8, d.shape[0] - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
    t = np.vstack([c, d])
    if W is None: W = 1700
    t = cv2.resize(t, (W, int(t.shape[0] * W / t.shape[1])), interpolation=cv2.INTER_CUBIC)
    bar = np.full((34, W, 3), 255, np.uint8); cv2.putText(bar, lab, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    rows += [bar, t]
out = 'C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2/verse2_red_letters_dstretch.jpg'
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(np.vstack(rows).shape)
