"""python ink.py <folder with the 9 site crops> <folder with the Ark page crops>   writes docs/comma/ink/<key>.js: the ink of each page image as points."""
import base64, json, pathlib, re, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
R = pathlib.Path(__file__).resolve().parents[2]/'docs'/'comma'; OUT = R/'ink'; OUT.mkdir(exist_ok=True)
N = 20000; rng = np.random.default_rng(7)
def ink(p, key, box=None):
    im = Image.open(p).convert('RGB')
    if box: W, H = im.size; im = im.crop((int(box[0]*W), int(box[1]*H), int((box[0]+box[2])*W), int((box[1]+box[3])*H)))
    if im.width < 1100: im = im.resize((1100, round(im.height*1100/im.width)), Image.LANCZOS)
    a = np.asarray(im).astype(float); g = a.min(axis=2)*.5+a.mean(axis=2)*.5; H, W = g.shape
    bg = nd.gaussian_filter(nd.percentile_filter(nd.zoom(g, .25, order=1), 80, size=17), 6); bg = nd.zoom(bg, (H/bg.shape[0], W/bg.shape[1]), order=1)[:H, :W]
    d = np.clip((bg-g)/np.maximum(bg, 40), 0, 1); d = nd.gaussian_filter(d, .8)
    hi = np.percentile(d, 97); t = max(.10, hi*.42); m = d > t
    lab, n = nd.label(m); sz = nd.sum(m, lab, range(1, n+1)); ob = nd.find_objects(lab); keep = np.zeros(n+1, bool)
    for i, s in enumerate(ob):
        h, w = s[0].stop-s[0].start, s[1].stop-s[1].start
        # drop specks, long ruled lines, and dark slabs at the edge of the crop
        keep[i+1] = sz[i] > 30 and not (w > .3*W and h < 14) and not (h > .8*H and w < 26) and not (sz[i] > .02*W*H and sz[i]/(w*h) > .6)
    m &= keep[lab]; w = np.where(m, np.clip(d/hi, .3, 1), 0); f = w.ravel()/w.sum()
    c = rng.choice(f.size, N, p=f, replace=f.astype(bool).sum() < N); y = c//W+rng.random(N); x = c % W+rng.random(N)
    o = np.argsort(x); q = np.empty(N*2, '<u2'); q[0::2] = np.clip(x[o]/W*65535, 0, 65535); q[1::2] = np.clip(y[o]/H*65535, 0, 65535)
    (OUT/f'{key}.js').write_text('(window.INK||={})['+json.dumps(key)+']='+json.dumps([round(W/H, 4), base64.b64encode(q.tobytes()).decode()])+';\n')
    return x, y, W, H
if __name__ == '__main__':
    S, A = map(pathlib.Path, sys.argv[1:3]); prev = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else None
    src = (R/'finds.js').read_text(encoding='utf-8'); jobs = []
    for m in re.finditer(r"\{k:'(\w+)'.*?img:(?:'(\w+)'|0)", src):
        if m[2]: jobs.append((m[1], (R/'img'/f'{m[2]}.jpg') if (R/'img'/f'{m[2]}.jpg').exists() else S/f'{m[2]}.jpg'))
    for k in ('latin2287', 'latin14265', 'latin16551', 'latin12315', 'latin15038', 'charleville171', 'assemblee3', 'arras184'): jobs.append((k, A/f'crop-{k}.jpg'))
    for k, p in jobs:
        x, y, W, H = ink(p, k); print(k, W, H)
        if prev:
            I = np.zeros((H//2+1, W//2+1)); np.add.at(I, ((y/2).astype(int), (x/2).astype(int)), 90); Image.fromarray(np.clip(I, 0, 255).astype('uint8')).save(prev/f'{k}.png')
