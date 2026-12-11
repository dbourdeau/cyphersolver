# preview.py <lines.json> <page> <out.jpg>: 1/5 preview with detected line centres numbered
import sys, json
from PIL import Image, ImageDraw
J = json.load(open(sys.argv[1])); p = sys.argv[2]; d = J[p]
im = Image.open(d['path']).convert('RGB'); W, H = im.size
sm = im.resize((W // 5, H // 5)); dr = ImageDraw.Draw(sm)
for i, y in enumerate(d['y']):
    dr.line((0, y // 5, 40, y // 5), fill=(255, 0, 0), width=2); dr.text((2, y // 5 - 12), str(i + 1), fill=(255, 0, 0))
sm.save(sys.argv[3], quality=80)
