"""python sheets.py <man> [a] [b] [cols=6] [rows=4] [tw=330]: contact sheets of the local 900 px copies (every leaf, in order) -> scratch/ps/<man>_c_<a>.jpg"""
import sys, os, glob
from PIL import Image, ImageDraw
import rik
man = sys.argv[1]; fs = sorted(glob.glob(f'{rik.SP}/pg/{man}/*.jpg')); ids = [int(os.path.basename(f)[:5]) for f in fs]
a = int(sys.argv[2]) if len(sys.argv) > 2 else 1; b = int(sys.argv[3]) if len(sys.argv) > 3 else 99999
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 6; rows = int(sys.argv[5]) if len(sys.argv) > 5 else 4; tw = int(sys.argv[6]) if len(sys.argv) > 6 else 330
ids = [i for i in ids if a <= i <= b]; th = int(tw * 0.72)
for k in range(0, len(ids), cols * rows):
    ch = ids[k:k + cols * rows]; sh = Image.new('L', (cols * tw, ((len(ch) + cols - 1) // cols) * th), 200)
    for j, i in enumerate(ch):
        t = Image.open(f'{rik.SP}/pg/{man}/{i:05d}.jpg').convert('L'); t.thumbnail((tw, th))
        d = ImageDraw.Draw(t); d.rectangle([0, 0, 26, 11], fill=255); d.text((1, 0), str(i), fill=0)
        sh.paste(t, ((j % cols) * tw, (j // cols) * th))
    p = f'{rik.SP}/ps/{man}_c_{ch[0]:03d}.jpg'; sh.save(p, quality=75); print(p)
