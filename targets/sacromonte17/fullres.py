"""Cut each ruled line of the Book XVII script sides from the full-resolution photograph, background flattened,
in pieces of about 500 px with 40 px overlap: work/fr/<plate>_<line>_<piece>.png (git-ignored)."""
import os, numpy as np, strips as st
from PIL import Image
from scipy.ndimage import gaussian_filter
os.makedirs('work/fr', exist_ok=True)
NTEXT = {'8b': 4}
for plate in ['3b', '4a', '4b', '5a', '5b', '6a', '6b', '7a', '7b', '8a', '8b']:
    g, mask = st.prep(plate); ys = st.lines(g, mask); S = st.S
    a = np.asarray(Image.open(f'img/XVII_{plate}.jpg').convert('L'), float)
    for i, y in enumerate(ys[:NTEXT.get(plate, 99)]):
        xs = np.where(mask[y])[0]
        c = a[max(0, (y - 45) * S):(y + 35) * S, xs.min() * S:xs.max() * S]
        e = gaussian_filter(np.clip(gaussian_filter(c, 25) - c, 0, None), 1.2)
        e = np.clip(e / np.percentile(e, 99.7), 0, 1)
        w = e.shape[1]; n = max(1, round(w / 500))
        for k in range(n):
            p = e[:, k * w // n:min(w, (k + 1) * w // n + 40)]
            Image.fromarray((p * 255).astype(np.uint8)).save(f'work/fr/{plate}_{i+1:02d}_{k+1}.png')
    print(plate, len(ys[:NTEXT.get(plate, 99)]))
