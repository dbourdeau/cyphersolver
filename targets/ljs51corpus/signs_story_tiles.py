"""Shared helpers: resolve (cipher, label or letter) to a glyph-sprite tile from the LJS 51 sign catalogue."""
import json, collections, io, subprocess
from pathlib import Path

D = Path(__file__).resolve().parents[2] / 'docs'
cat = json.loads((D / 'ljs51-signs/catalogue.json').read_text(encoding='utf-8'))
signs = json.loads((D / 'ljs51-book/signs.json').read_text(encoding='utf-8'))

TR = {'alif': 'ا', 'ba': 'ب', "ba'": 'ب', 'ta': 'ت', "ta'": 'ت', 'tha': 'ث', "tha'": 'ث', 'jim': 'ج', 'ha': 'ه', "ha'": 'ه',
      'kha': 'خ', "kha'": 'خ', 'dal': 'د', 'dhal': 'ذ', 'ra': 'ر', "ra'": 'ر', 'za': 'ز', 'zay': 'ز', 'sin': 'س', 'shin': 'ش',
      'sad': 'ص', 'dad': 'ض', "'ayn": 'ع', 'ghayn': 'غ', "fa'": 'ف', 'qaf': 'ق', 'kaf': 'ك', 'lam': 'ل', 'mim': 'م', 'nun': 'ن',
      'waw': 'و', "ya'": 'ي', 'ya': 'ي'}


def letter(c, lab):
    lt = collections.Counter(x[3] for x in cat['chains'][c][lab] if x[3])
    return ' / '.join(k for k, _ in lt.most_common()) or ''


def by_letter(c, ar):
    """label whose majority letter is ar (most occurrences first)"""
    best = None
    for lab, inst in cat['chains'][c].items():
        lt = collections.Counter(x[3] for x in inst if x[3])
        if lt and lt.most_common(1)[0][0] == ar and (best is None or len(inst) > len(cat['chains'][c][best])):
            best = lab
    return best


def tile(c, lab, which=0):
    inst = cat['chains'][c][lab]
    img, line, k = inst[min(which, len(inst) - 1)][:3]
    i = 0
    for row in signs.get(img, []):
        if row[0] == line:
            return img, i + k, len(inst)
        i += len(row[3])
    return None


def top(c, n):
    return [l for l, _ in sorted(cat['chains'][c].items(), key=lambda kv: -len(kv[1]))[:n]]


_cache = {}


def sprite(img):
    from PIL import Image
    if img not in _cache:
        _cache[img] = Image.open(D / 'ljs51-book/glyphs' / f'{img}.jpg').convert('RGB')
    return _cache[img]


def crop(img, n, px=64):
    sp = sprite(img)
    x, y = (n % 16) * 32, (n // 16) * 32
    return sp.crop((x, y, x + 32, y + 32)).resize((px, px))
