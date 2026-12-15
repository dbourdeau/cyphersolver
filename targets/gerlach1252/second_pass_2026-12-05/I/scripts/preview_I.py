"""preview_I.py <scan>: overview (1/4 size) with detected line centres (numbered in detection order) and the x range drawn;
tmp/pv_<scan>.jpg. For mapping detected peaks to BLIND lines on pages with pictures."""
import sys, json
from PIL import Image, ImageDraw
W = '/home/claude/gsp/I'; s = sys.argv[1]; M = json.load(open(f'{W}/tmp/linemap.json'))[s]
im = Image.open(f'{W}/img/full{s}.jpg').convert('RGB'); d = ImageDraw.Draw(im)
for k, y in enumerate(M['centres']):
    d.line([(M['x0'], y), (M['x0'] + 120, y)], fill='red', width=8); d.text((M['x0'] - 120, y - 20), str(k + 1), fill='red')
d.line([(M['x0'], 0), (M['x0'], im.height)], fill='blue', width=6); d.line([(M['x1'], 0), (M['x1'], im.height)], fill='blue', width=6)
im.resize((im.width // 4, im.height // 4)).save(f'{W}/tmp/pv_{s}.jpg', quality=80)
