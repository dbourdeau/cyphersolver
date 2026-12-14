"""Cut the manuscript signs shown on key-evolution.html into one small sprite.

  python docs/_key_evolution_glyphs.py [--crops DIR]

Reads docs/ljs51-signs/{catalogue,shapes}.json and the segmenter's 64-px crops (output/ljs51/signs_v3, git-ignored, main
checkout only), and writes docs/key-evolution-glyphs.webp (ink as transparency, so CSS can colour it) and
docs/_key_evolution_glyphs.json (which sign is in which tile). Run by hand, not by the site build: the crops are not in
git. _key_evolution_page.py reads the two files and leaves a sign out when the live sign list no longer gives it that letter.
"""
import collections, json, pathlib, sys
import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
SEG = pathlib.Path(sys.argv[sys.argv.index('--crops') + 1]) if '--crops' in sys.argv else HERE.parent / 'output' / 'ljs51' / 'signs_v3'
sys.path.insert(0, str(HERE.parent / 'targets' / 'ljs51corpus' / 'shapes'))
T, COLS, PER, HEAT = 80, 12, 11, 24
ALPHABET = '4r.9'                 # the one whole alphabet shown


def crop(img, line, k):
    from scipy import ndimage
    d = SEG / img[-4:]
    idx = json.loads((d / 'index.json').read_text(encoding='utf-8'))
    fn = next((r['file'] for r in idx if r['kind'] == 'sign' and r['line'] == line and r['pos'] == k + 1), None)
    if not fn:
        return None
    a = 1 - np.asarray(Image.open(d / fn).convert('L'), np.float32) / 255
    lab, n = ndimage.label(a > .3)
    if not n:
        return None
    size = ndimage.sum(a > .3, lab, range(1, n + 1))
    keep = ndimage.binary_dilation(np.isin(lab, [i + 1 for i in range(n) if size[i] >= max(4, .03 * size.max())]), iterations=2)
    ys, xs = np.nonzero(keep)
    g = np.where(keep, a, 0)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = max(g.shape)
    sq = np.zeros((s, s), np.float32)
    sq[(s - g.shape[0]) // 2:(s - g.shape[0]) // 2 + g.shape[0], (s - g.shape[1]) // 2:(s - g.shape[1]) // 2 + g.shape[1]] = g
    sq = np.clip((sq - .12) / .62, 0, 1)
    out = Image.new('L', (T, T), 0)
    out.paste(Image.fromarray((sq * 255).astype(np.uint8)).resize((T - 16, T - 16), Image.LANCZOS), (8, 8))
    return out


def main():
    chains = json.loads((HERE / 'ljs51-signs' / 'catalogue.json').read_text(encoding='utf-8'))['chains']
    shapes = json.loads((HERE / 'ljs51-signs' / 'shapes.json').read_text(encoding='utf-8'))['groups']
    tiles, man = [], {'shapes': [], 'heat': {}, 'alphabet': {'cipher': ALPHABET, 'signs': []}}

    def add(c, lab, let):
        for img, line, k, l, how in sorted(chains[c][lab], key=lambda i: i[4] != 'exact'):
            if l == let and (how == 'exact' or c == ALPHABET):
                im = crop(img, line, k)
                if im:
                    tiles.append(im)
                    return len(tiles) - 1
        return None
    ids = [int(x) for x in sys.argv[sys.argv.index('--shapes') + 1].split(',')] if '--shapes' in sys.argv else [1, 2, 5, 12, 13, 10]
    for g in (g for i in ids for g in shapes if g['id'] == i):
        row, seen = [], set()
        for c, lab, let, n, *_ in sorted(g['signs'], key=lambda s: -s[3]):      # the best attested sign for each letter
            if let and let not in seen and c in chains and lab in chains[c] and len(row) < PER:
                t = add(c, lab, let)
                if t is not None:
                    seen.add(let)
                    row.append([c, lab, let, t])
        man['shapes'].append({'id': g['id'], 'signs': row})
    for g in shapes[:HEAT]:                        # one tile per row of the shape-by-letter chart
        for c, lab, let, n, *_ in sorted(g['signs'], key=lambda s: -s[3]):
            t = add(c, lab, let) if let and lab in chains.get(c, {}) else None
            if t is not None:
                man['heat'][str(g['id'])] = t
                break
    for lab, inst in sorted(chains[ALPHABET].items(), key=lambda kv: -len(kv[1])):
        let = collections.Counter(i[3] for i in inst if i[3]).most_common(1)
        t = add(ALPHABET, lab, let[0][0]) if let else None
        if t is not None:
            man['alphabet']['signs'].append([lab, let[0][0], len(inst), t])
    rows = -(-len(tiles) // COLS)
    sheet = Image.new('L', (COLS * T, rows * T), 0)
    for i, im in enumerate(tiles):
        sheet.paste(im, (i % COLS * T, i // COLS * T))
    rgba = Image.new('RGBA', sheet.size, (0, 0, 0, 0))
    rgba.putalpha(sheet)
    rgba.save(HERE / 'key-evolution-glyphs.webp', quality=80, alpha_quality=85, method=6)
    man['cols'], man['rows'] = COLS, rows
    (HERE / '_key_evolution_glyphs.json').write_text(json.dumps(man, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    print(len(tiles), 'tiles')
    return sheet


if __name__ == '__main__':
    s = main()
    if '--preview' in sys.argv:
        Image.eval(s, lambda v: 255 - v).save(sys.argv[sys.argv.index('--preview') + 1])
