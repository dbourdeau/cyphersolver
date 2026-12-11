import cv2, numpy as np, sys
im = cv2.imread('dl/plan_sv.jpg', 0)
_, b = cv2.threshold(im, 110, 255, cv2.THRESH_BINARY_INV)   # black poche = 255
b[1780:, :] = 0
b[1480:, :1320] = 0              # scale bars + labels
b[:80, :] = 0
# remove thin features (dotted domes, diagonals, hatching): opening
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
o = cv2.morphologyEx(b, cv2.MORPH_OPEN, k)
# keep big components only (drops text, numerals)
n, lab, st, _ = cv2.connectedComponentsWithStats(o, connectivity=8)
keep = np.zeros_like(o)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] > 3000: keep[lab == i] = 255
cv2.imwrite('out/mask.png', keep)
print('components kept', sum(1 for i in range(1,n) if st[i,cv2.CC_STAT_AREA]>3000), 'of', n-1)
vis = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR); vis[keep > 0] = (0, 0, 255) if False else vis[keep>0]
ov = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
ov[(b > 0) & (keep == 0)] = (0, 200, 255)   # dropped black = orange
cv2.imwrite('out/dropped.png', cv2.resize(ov, None, fx=0.5, fy=0.5))
