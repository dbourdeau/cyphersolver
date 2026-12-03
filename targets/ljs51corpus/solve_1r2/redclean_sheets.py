"""Numbered contact sheets of the red reference set by letter (index in redref.npz under each cut); cuts the
cross-validation flags (label probability under 0.2) get a grey frame. python .../redclean_sheets.py <outdir>"""
import sys, numpy as np, cv2, json, os
O = 'C:/Users/dbour/cypher/output/ljs51/'; out = sys.argv[1]
d = np.load(O + 'red_1r/redref.npz', allow_pickle=True); X, meta = d['X'], d['meta']
NM = {'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ى': 'ي', 'ة': 'ه', 'ئ': 'ي', 'ؤ': 'و', 'ء': 'ا'}
cv = {r['i']: r for r in json.load(open(out + '/cv.json', encoding='utf8'))} if os.path.exists(out + '/cv.json') else {}
by = {}
for i, m in enumerate(meta):
    if m[4]: by.setdefault(NM.get(m[4], m[4]), []).append(i)
NAMES = dict(zip('ابتثجحخدذرزسشصضطظعغفقكلمنهوي', 'alif ba ta tha jim ha kha dal dhal ra zay sin shin sad dad ta_ za_ ayn ghayn fa qaf kaf lam mim nun he waw ya'.split()))
Z = 96; W = 16; sheets = []; cur = []; 
for ch in sorted(by):
    ii = by[ch]
    for r0 in range(0, len(ii), W):
        row = np.full((Z + 18, W * Z + 70), 255, np.uint8)
        cv2.putText(row, NAMES.get(ch, '?') if r0 == 0 else '', (2, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.55, 0, 2)
        for k, i in enumerate(ii[r0:r0 + W]):
            g = 255 - (cv2.resize(X[i], (Z, Z), interpolation=cv2.INTER_CUBIC).clip(0, 1) * 255).astype(np.uint8)
            x = 70 + k * Z; row[:Z, x:x + Z] = g
            fl = i in cv and cv[i]['p'] < 0.2
            if fl: cv2.rectangle(row, (x + 1, 1), (x + Z - 2, Z - 2), 120, 3)
            cv2.putText(row, str(i) + ('*' if fl else ''), (x + 4, Z + 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, 0, 1)
        cur.append(row)
        if len(cur) == 13: sheets.append(np.vstack(cur)); cur = []
if cur: sheets.append(np.vstack(cur))
for k, s in enumerate(sheets): cv2.imwrite(out + '/sheet_%02d.png' % k, s)
print(len(sheets), {NAMES.get(c, c): len(v) for c, v in by.items()})
