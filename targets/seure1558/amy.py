"""Compare the isolated sign preceding amy with known signs across letters."""
from html import unescape
from pathlib import Path
import re
import sys
from urllib.request import urlretrieve

import cv2 as cv
import numpy as np

from gutter_n import pairs, vector


def crops(root):
    page = (root/'decryption.html').read_text(encoding='utf8')
    for row, (labels, _) in pairs.items():
        if not (row.startswith('39-') or {'D', 'C_open'}.intersection(labels)):
            continue
        path = root/(row+'.jpg')
        if not path.exists():
            urlretrieve('https://angusrobinson.github.io/historical-decipherment/seure/rows/'+path.name, path)
        image = cv.imread(str(path), 0)
        body = page.split(f'id="row-{row}"')[1].split('</figure>')[0]
        top = float(re.search(r'<image [^>]* y="([\d.]+)"', body)[1])
        width, height = re.search(r'<image [^>]* width="([0-9]+)" height="([0-9]+)"', body).groups()
        image = cv.resize(image, (int(width), int(height)))
        boxes = re.findall(r'<title>[^<]+? · ([^<]+?) = [^<]*</title><rect class="row-box" '
                           r'x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', body)
        assert len(boxes) == len(labels), (row, len(boxes), len(labels))
        for pos, ((sign, x, y, w, h), label) in enumerate(zip(boxes, labels), 1):
            assert unescape(sign) == label or label.startswith('?'), (row, sign, label)
            x, y, w, h = round(float(x)), round(float(y)-top), round(float(w)), round(float(h))
            yield (row, pos, label), image[max(0,y):y+h, max(0,x):x+w].astype(float)


def main(root):
    keys, images = zip(*crops(root))
    target = keys.index(('39--10', 4, 'N10_4'))
    labels = np.array([k[2] for k in keys])
    letters = np.array([k[0][:2] for k in keys])
    known = (labels != 'N10_4') & ~np.char.startswith(labels, '?')
    controls = np.where(labels == 'D')[0]
    print(len(keys), known.sum(), len(controls))
    for corrected in (False, True):
        for level in (0, .35, .5, .65, .8):
            matrix = np.stack([vector(im, level, corrected) for im in images])
            scores = matrix @ matrix.T
            scores[:, ~known] = -np.inf
            np.fill_diagonal(scores, -np.inf)
            pooled = labels[scores.argmax(axis=1)]
            pooled_hits = sum(pooled[controls] == "D")
            pooled_rank = np.where(labels[scores[target].argsort()[::-1]] == "D")[0][0]+1
            scores[letters[:, None] == letters] = -np.inf
            nearest = labels[scores.argmax(axis=1)]
            order = scores[target].argsort()[::-1]
            print(corrected, level, 'pooled', pooled_hits, pooled_rank, 'D hits', sum(nearest[controls] == 'D'),
                  'false', sum((nearest == 'D') & (labels != 'D') & known),
                  'D rank', np.where(labels[order] == 'D')[0][0]+1,
                  'nearest', keys[order[0]])


if __name__ == '__main__':
    main(Path(sys.argv[1]))
