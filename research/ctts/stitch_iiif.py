"""Join image tiles named <prefix>_<x>_<y>.jpg (x, y = top left corner on the full image) into one picture.

  python stitch_iiif.py TILE_DIR PREFIX OUT.png     prints the corner of the joined picture on the full image
"""
import sys
from pathlib import Path
from PIL import Image

T = []
for p in Path(sys.argv[1]).glob(sys.argv[2] + '_*_*.jpg'):
    x, y = map(int, p.stem.split('_')[-2:]); T.append((x, y, Image.open(p).convert('RGB')))
x0, y0 = min(t[0] for t in T), min(t[1] for t in T)
out = Image.new('RGB', (max(t[0] + t[2].width for t in T) - x0, max(t[1] + t[2].height for t in T) - y0), 'white')
for x, y, im in T:
    out.paste(im, (x - x0, y - y0))
out.save(sys.argv[3]); print(sys.argv[2], 'corner', x0, y0, 'size', out.size, len(T), 'tiles')
