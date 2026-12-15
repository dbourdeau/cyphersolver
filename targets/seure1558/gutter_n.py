"""Test the N proposal at 82L row 12 sign 22. See NOTES.md for inputs."""
from pathlib import Path
import re
import sys

import cv2 as cv
import numpy as np

from collate import pairs


def crops(root):
    page = (root/'decryption.html').read_text(encoding='utf8')
    pattern = (r'<title>43mid\.82L\.\d+\.(\d+) · ([^<]+) = [^<]+</title>'
               r'<rect class="row-box" x="(\d+)" y="(\d+)\.0" width="(\d+)" height="(\d+)"')
    for row in range(1, 39):
        name = f'43mid-43mid-82L-{row}'
        image = cv.imread(str(root/(name+'.jpg')), 0)
        body = page.split(f'id="row-{name}"')[1].split('</figure>')[0]
        assert 'y="40.0"' in body.split('<g class="row-sign"')[0]
        boxes = re.findall(pattern, body)
        assert len(boxes) == len(pairs[name][0])
        for (pos, sign, x, y, w, h), label in zip(boxes, pairs[name][0]):
            assert sign == label or label.startswith('?')
            x, y, w, h = int(x), int(y)-40, int(w), int(h)
            yield (row, int(pos), sign), image[max(0,y):y+h, x:x+w].astype(float)


def vector(image, level, corrected):
    if corrected:
        image = np.clip(image - np.percentile(image, 80, axis=0) + 200, 0, 255)
    dark, bg = np.percentile(image, [2, 85])
    ink = np.clip((bg-image)/(bg-dark), 0, 1)
    if level:
        y, x = np.where(ink >= level)
        ink = ink[y.min():y.max()+1, x.min():x.max()+1]
    v = cv.resize(ink, (24, 32)).ravel()
    v -= v.mean()
    return v/(np.linalg.norm(v)+1e-7)


def main(root):
    keys, images = zip(*crops(root))
    assert len(keys) == 849
    target = keys.index((12, 22, '?'))
    known = np.array([i for i, k in enumerate(keys) if k[2] != '?'])
    print('known', len(known), 'N', sum(keys[i][2] == 'N' for i in known))
    for corrected in (False, True):
        for level in (0, .35, .5, .65, .8):
            matrix = np.stack([vector(im, level, corrected) for im in images])
            scores = matrix @ matrix.T
            np.fill_diagonal(scores, -np.inf)
            best = scores[target].argsort()[::-1][:5]
            nn = known[scores[np.ix_(known, known)].argmax(axis=1)]
            predicted = [keys[i] for i, j in zip(known, nn) if keys[j][2] == 'N']
            print(corrected, level, 'N hits', sum(k[2] == 'N' for k in predicted),
                  'false', sum(k[2] != 'N' for k in predicted),
                  [(keys[j], round(float(scores[target,j]), 3)) for j in best])


if __name__ == '__main__':
    main(Path(sys.argv[1]))
