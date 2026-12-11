"""Sign and divider boxes for f. 3v l.12-13 (the first 28 signs of the cipher 3v.12 + 49r.1), written into
reviewed_boxes.json. The segmenter boxed 11 of the 13 signs of l.12 and only the right half of l.13, so the viewer
could not place the key. The boxes here were cut from the ink of the master (0084_0011.tif): connected pieces, split
at the x positions below, which were set by eye on an overlay (2 Dec 2026). No person has reviewed them
("reviewed": false). Run from the repository root, then tools/ljs51_apply_reviewed_boxes.py:

    python targets/ljs51corpus/solve_30v/boxes_3v.py <images dir with master/> [overlay.png]
"""
import json, sys
import cv2, numpy as np

D = 'targets/ljs51corpus/'
images = sys.argv[1]
g = cv2.cvtColor(cv2.imread(images + '/master/0084_0011.tif'), cv2.COLOR_BGR2GRAY)
# per line: the row's y range, then the items right to left as (kind, x0, x1)
S, V = 'sign', 'divider'
ROWS = {
    12: ((2118, 2268), [(S, 1397, 1498), (S, 1278, 1378), (S, 1166, 1237), (S, 1089, 1147), (V, 1037, 1066),
                        (S, 933, 1035), (S, 825, 920), (S, 707, 804), (V, 658, 695),
                        (S, 580, 656), (S, 524, 577), (S, 425, 512), (V, 377, 410),
                        (S, 302, 364), (S, 234, 300), (S, 172, 223), (V, 131, 170)]),
    13: ((2262, 2400), [(S, 1407, 1470), (S, 1312, 1388), (S, 1251, 1310), (S, 1167, 1249), (V, 1110, 1143),
                        (S, 1020, 1080), (S, 959, 1009), (S, 856, 939), (S, 786, 836), (S, 722, 784), (V, 661, 701),
                        (S, 527, 634), (S, 406, 502), (V, 376, 404),
                        (S, 328, 374), (S, 278, 326), (S, 210, 269), (S, 170, 201), (V, 132, 162)]),
}
page = {'chain': '3v.12+49r.1', 'reviewed': False,
        'note': 'f. 3v lines 12-13: 28 sign boxes and 8 divider boxes cut from the ink of the master by '
                'solve_30v/boxes_3v.py (2 Dec 2026), the splits set by eye on an overlay by the model session. '
                'Not reviewed by a person.',
        'lines': {}}
vis = cv2.cvtColor(g[2100:2410, 110:1530], cv2.COLOR_GRAY2BGR)
vis = cv2.resize(vis, None, fx=1.6, fy=1.6, interpolation=cv2.INTER_CUBIC)
for line, ((y0, y1), items) in ROWS.items():
    out, k = [], 0
    for kind, x0, x1 in items:
        roi = g[y0:y1, x0:x1 + 1]
        paper = cv2.morphologyEx(g[y0:y1, max(0, x0 - 60):x1 + 60], cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
        paper = paper[:, x0 - max(0, x0 - 60):][:, :roi.shape[1]]
        ink = (paper.astype(int) - roi) > 55
        n, lab, st, _ = cv2.connectedComponentsWithStats(ink.astype(np.uint8), connectivity=8)
        keep = [i for i in range(1, n) if st[i, 4] >= 25]
        ys = [(st[i, 1], st[i, 1] + st[i, 3]) for i in keep]
        xs = [(st[i, 0], st[i, 0] + st[i, 2]) for i in keep]
        box = [x0 + min(a for a, _ in xs), y0 + min(a for a, _ in ys), x0 + max(b for _, b in xs), y0 + max(b for _, b in ys)]
        if kind == S:
            k += 1
            box[3] = min(box[3], y0 + 112 if line == 13 else box[3])     # l.13: a blot under the line is not ink of the sign
            out.append({'kind': S, 'id': f'{line}.{k}', 'box': [int(v) for v in box]})
        else:
            out.append({'kind': V, 'box': [int(v) for v in box]})
        p = lambda x, y: (int((x - 110) * 1.6), int((y - 2100) * 1.6))
        cv2.rectangle(vis, p(box[0], box[1]), p(box[2], box[3]), (0, 0, 255) if kind == S else (0, 160, 0), 1)
        if kind == S:
            cv2.putText(vis, str(k), (p(box[0], box[1])[0], p(box[0], box[1])[1] - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
    page['lines'][str(line)] = out
    print(line, sum(i['kind'] == S for i in out), 'signs', sum(i['kind'] == V for i in out), 'dividers')
if len(sys.argv) > 2:
    cv2.imwrite(sys.argv[2], vis)
NL = chr(10)
p = D + 'reviewed_boxes.json'
t = open(p, encoding='utf-8').read().replace(chr(13) + NL, NL)
END = NL + ' }' + NL + '}' + NL
assert '"0084_0011"' not in t and t.endswith(NL + '  }' + END)
rows = ['    "%s": [' % line + NL + (',' + NL).join('     ' + json.dumps(i, ensure_ascii=False) for i in items) + NL + '    ]'
        for line, items in page['lines'].items()]
text = NL.join(['  "0084_0011": {', '   "chain": %s,' % json.dumps(page['chain']), '   "reviewed": false,',
                '   "note": %s,' % json.dumps(page['note'], ensure_ascii=False), '   "lines": {',
                (',' + NL).join(rows), '   }', '  }'])
t = t[:-len(END)] + ',' + NL + text + END
json.loads(t)
open(p, 'w', encoding='utf-8', newline=NL).write(t)
