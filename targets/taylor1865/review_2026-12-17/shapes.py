"""Exploratory comparison of cropped signs. Requires Pillow and NumPy."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
import numpy as np
from PIL import Image, ImageFilter
from sheet import BOXES, DIGEST


def compare(page, mode, floor, size=32):
    forms = {}
    for line in BOXES.splitlines()[1:]:
        site, role, label, *positions = line.split()
        tile = page.crop(tuple(map(int,positions))).convert('L')
        gray = np.asarray(tile.filter(ImageFilter.GaussianBlur(1.5)), dtype=float)
        # Subtract slowly changing paper tone and threshold a fraction of local contrast.
        bg = np.asarray(tile.filter(ImageFilter.GaussianBlur(16)), dtype=float)
        ink = bg - gray
        level = np.percentile(ink,99.0)
        ink = (np.clip(ink/level - floor, 0, 1)*255).astype('uint8')
        tile = Image.fromarray(ink)
        if mode == 'native':
            square = Image.new('L',(180,180))
            square.paste(tile,((180-tile.width)//2,(180-tile.height)//2))
            tile = square
        vec = np.asarray(tile.resize((size,size),Image.Resampling.BOX),dtype=float)
        vec /= np.linalg.norm(vec)
        forms[site] = (role,label,vec)
    # Max cosine similarity over small translations, with zero padding.
    scores = {}
    for a,(role,label,vec) in forms.items():
        moves = np.lib.stride_tricks.sliding_window_view(np.pad(vec,3),(size,size))
        for b,(_,_,other) in forms.items():
            if b != a:
                scores[a,b] = float(np.max(np.einsum('ijkl,kl->ij',moves,other)))
    print(mode,floor)
    for site in ['2.2','5.2','10.1','11.2','7.6','8.1','12.2','13.6','9.7','10.6','6','4.3']:
        hits = sorted((scores[site,s], s, forms[s][1]) for s in forms if s != site)[::-1]
        print(site, ' '.join(f'{s}({c})={score:.3f}' for score,s,c in hits[:5]))
    controls = [s for s,(role,label,_) in forms.items() if role=='control']
    for k in [1,3]:
        tested = correct = 0
        for s in controls:
            if not any(forms[s][1] == forms[t][1] for t in controls if t!=s):
                continue
            order = sorted((scores[s,t],t) for t in controls if t!=s)[::-1]
            tested += 1
            correct += any(forms[s][1] == forms[t][1] for _,t in order[:k])
        print('Controls with another of same type in top',k,correct,'/',tested)


if __name__ == '__main__':
    data = Path(argv[1]).read_bytes()
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError('Use the original vol. 11 frame 0046')
    page = Image.open(BytesIO(data))
    for mode in ('native','stretch'):
        for floor in (0.2,0.4):
            compare(page, mode, floor)
