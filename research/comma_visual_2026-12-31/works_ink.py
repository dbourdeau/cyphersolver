"""python works_ink.py <folder with the page images> [preview folder]   crops for the 'only copies' cards and their ink as points."""
import pathlib, sys
import numpy as np
from PIL import Image
import ink
S = pathlib.Path(sys.argv[1]); P = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
JOBS = {'clm14159': ('clmhi.jpg', (.012, .03, .975, .955)), 'cambrai930': ('camb.jpg', (.07, .035, .78, .127)), 'troyes862': ('t862_171.jpg', (.442, .400, .352, .113)), 'latin2627': ('l2627_hi.jpg', (.075, .190, .76, .068))}
for k, (f, b) in JOBS.items():
    if not (S/f).exists(): print(k, 'no image yet'); continue
    im = Image.open(S/f).convert('RGB'); W, H = im.size; im = im.crop((int(b[0]*W), int(b[1]*H), int((b[0]+b[2])*W), int((b[1]+b[3])*H))); im.thumbnail((1300, 1300)); q = ink.R/'img'/f'w-{k}.jpg'; im.save(q, quality=84)
    x, y, w, h = ink.ink(q, k); print(k, im.size, q.stat().st_size)
    if P: I = np.zeros((h//2+1, w//2+1)); np.add.at(I, ((y/2).astype(int), (x/2).astype(int)), 90); Image.fromarray(np.clip(I, 0, 255).astype('uint8')).save(P/f'ink-{k}.png')
