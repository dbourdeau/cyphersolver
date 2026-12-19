#!/usr/bin/env python3
"""Recadrage (étude privée) : crop.py IMAGE SORTIE x0 y0 x1 y1 [largeur_max]  (fractions 0-1 de l'image)"""
import sys
sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages')
from PIL import Image
im = Image.open(sys.argv[1]); w, h = im.size
x0, y0, x1, y1 = [float(v) for v in sys.argv[3:7]]
c = im.crop((int(x0*w), int(y0*h), int(x1*w), int(y1*h)))
mw = int(sys.argv[7]) if len(sys.argv) > 7 else 1600
if c.size[0] > mw:
    c = c.resize((mw, int(c.size[1]*mw/c.size[0])))
c.save(sys.argv[2], quality=90)
