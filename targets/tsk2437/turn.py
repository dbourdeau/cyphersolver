"""T-S K24.37 turned top to bottom: fetches the eight lines from CUDL and flips them, so that the signs stand as Hebrew letters
read right to left from the ruled margin. Images go to img/ (git-ignored; copyright Cambridge University Library).
Run: python -X utf8 turn.py   (needs Pillow; about 20 s)"""
import os, urllib.request
from PIL import Image, ImageOps
B = 'https://images.lib.cam.ac.uk/iiif/MS-TS-K-00024-00037-000-00001.jp2/'
# turned line number: region x, y, w, h on the native image (turned line 1 is the lowest line of the photograph)
R = {1: (1400, 5080, 3650, 480), 2: (1400, 4180, 3650, 360), 3: (1400, 3240, 3650, 320), 4: (1650, 2330, 3400, 260),
     5: (1500, 2100, 3500, 300), 6: (1650, 1880, 3400, 320), 7: (1500, 1080, 3500, 320), 8: (1350, 380, 3680, 330)}
os.makedirs('img', exist_ok=True)
for n, r in R.items():
    p = f'img/turned_{n}.jpg'
    u = B + ','.join(map(str, r)) + '/2000,/0/default.jpg'
    open(p, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read())
    ImageOps.autocontrast(ImageOps.flip(Image.open(p).convert('L')), cutoff=(1, 12)).save(p)
    print(p)
