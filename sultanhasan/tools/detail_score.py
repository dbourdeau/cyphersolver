"""BENCHMARK.md part 2: how much of each eye-height view is flat, featureless surface?

usage: python -I tools/detail_score.py [likeness/detail]

Each view (from tools/detail_shots.mjs) is cut into 16 x 16 px blocks. A block is flat when its luminance varies by less than
FLAT_STD (no joints, carving, pattern or edge in it). Sky blocks (bluish and bright) are left out. A view passes when flat blocks
cover at most 15% of it. Writes <dir>/score.json and a contact sheet of the 12 worst views.
"""
import json, sys, os
import numpy as np
from PIL import Image

FLAT_STD, BLOCK, LIMIT = 3.0, 16, 0.15


def flat_share(path):
    a = np.asarray(Image.open(path).convert('RGB'), float)
    h, w = (a.shape[0] // BLOCK) * BLOCK, (a.shape[1] // BLOCK) * BLOCK
    a = a[:h, :w]
    lum = a @ [.299, .587, .114]
    L = lum.reshape(h // BLOCK, BLOCK, w // BLOCK, BLOCK).swapaxes(1, 2).reshape(h // BLOCK, w // BLOCK, -1)
    C = a.reshape(h // BLOCK, BLOCK, w // BLOCK, BLOCK, 3).swapaxes(1, 2).reshape(h // BLOCK, w // BLOCK, -1, 3).mean(2)
    sky = (C[..., 2] > C[..., 0] + 20) & (C[..., 2] > C[..., 1] + 5)          # blue-dominant blocks (the sky dome is now a darker blue gradient)
    flat = (L.std(-1) < FLAT_STD) & ~sky
    return float(flat.sum() / flat.size), flat


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else 'likeness/detail'
    idx = json.load(open(os.path.join(d, 'index.json')))
    rows = []
    for it in idx:
        share, _ = flat_share(os.path.join(d, it['name'] + '.png'))
        rows.append(dict(it, flat=round(share, 3), ok=share <= LIMIT))
    n_ok = sum(r['ok'] for r in rows)
    by = {}
    for r in rows: by.setdefault(r['spot'], []).append(r)
    for s, rs in by.items():
        print(f"{sum(r['ok'] for r in rs)}/{len(rs)}  worst {max(r['flat'] for r in rs):.0%}  {s}")
    print(f"detail score: {n_ok}/{len(rows)} views pass ({100 * n_ok / len(rows):.0f}%); median flat share {np.median([r['flat'] for r in rows]):.0%}")
    json.dump({'score': n_ok, 'of': len(rows), 'views': rows}, open(os.path.join(d, 'score.json'), 'w'), indent=1)
    worst = sorted(rows, key=lambda r: -r['flat'])[:12]
    tiles = []
    for r in worst:
        im = Image.open(os.path.join(d, r['name'] + '.png')).convert('RGB').resize((400, 250))
        _, flat = flat_share(os.path.join(d, r['name'] + '.png'))
        m = Image.fromarray((np.kron(flat, np.ones((BLOCK, BLOCK))) * 255).astype(np.uint8)).resize((400, 250))
        red = Image.new('RGB', (400, 250), (220, 40, 40)); im = Image.composite(Image.blend(im, red, .45), im, m)
        tiles.append(im)
    sheet = Image.new('RGB', (1200, 250 * ((len(tiles) + 2) // 3)), 'white')
    for i, t in enumerate(tiles): sheet.paste(t, ((i % 3) * 400, (i // 3) * 250))
    sheet.save(os.path.join(d, 'worst.png')); print('wrote', os.path.join(d, 'worst.png'), '(red: flat blocks)')


if __name__ == '__main__':
    main()
