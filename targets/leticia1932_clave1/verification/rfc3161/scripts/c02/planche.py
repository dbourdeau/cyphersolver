#!/usr/bin/env python3
"""Planche contact (étude privée) : planche.py DOSSIER_IMAGES SORTIE_PREFIX [par_planche]
Vignettes 6 colonnes avec index + nom de folio (galleryinfo.json). Ne modifie pas la source."""
import sys, json, os
sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages')
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
per = int(sys.argv[3]) if len(sys.argv) > 3 else 24
gi = json.load(open(os.path.join(src, 'galleryinfo.json')))
names = {e['index']: e['galleryinfo']['displayName'].replace('Folio_', '').replace('.jpg', '') for e in gi}
idx = sorted(names, key=lambda i: names[i])
W, H, C = 300, 450, 6
for p in range(0, len(idx), per):
    chunk = idx[p:p+per]
    rows = (len(chunk) + C - 1) // C
    sheet = Image.new('RGB', (C*W, rows*(H+22)), 'white')
    d = ImageDraw.Draw(sheet)
    for k, i in enumerate(chunk):
        im = Image.open(os.path.join(src, '%03d.jpg' % i)).convert('RGB')
        im.thumbnail((W, H))
        x, y = (k % C)*W, (k//C)*(H+22)
        sheet.paste(im, (x, y+22))
        d.text((x+4, y+4), '%03d %s' % (i, names[i]), fill='red')
    sheet.save('%s_%02d.jpg' % (out, p//per), quality=80)
