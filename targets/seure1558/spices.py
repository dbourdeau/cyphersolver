"""Test both segmentations of the spice passage against the 83L controls."""
from collections import Counter
from pathlib import Path
from statistics import correlation
import sys

from PIL import Image

from collate import ROOT, key, labels, pairs, streams

PREFIX = '43mid-43mid-83L-'
BOXES = {
    (12, 15): (985, 43, 1015, 67),
    (18, 20): (1304, 39, 1322, 65),
    (23, 12): (794, 51, 827, 77),
    (8, 17): (1105, 43, 1147, 68),
    (18, 8): (567, 44, 614, 69),
    (22, 4): (204, 42, 244, 69),
}


def vector(image, box, level):
    patch = image.crop(box)
    lo, hi = patch.getextrema()
    ink = patch.point(lambda x: 255*(hi-x)/(hi-lo))
    bounds = ink.point(lambda x: 255 if x >= level else 0).getbbox()
    return list(ink.crop(bounds).resize((32, 24), Image.Resampling.BILINEAR).tobytes())


def compare(folder):
    images = {r: Image.open(folder/f'{PREFIX}{r}.jpg').convert('L') for r, _ in BOXES}
    group = {(int(r.split('-')[-1]), i): s for r, (signs, _) in pairs.items()
             if r.startswith(PREFIX) for i, s in enumerate(signs, 1) if s in ('x_r', 'x2')}
    assert group.pop((12, 20)) == 'x_r' and group.keys() == BOXES.keys()
    for cutoff in (64, 96, 128, 160):
        refs = {pos: vector(images[pos[0]], box, cutoff) for pos, box in BOXES.items()}

        def nearest(v, ignore=None):
            score, pos = max((correlation(v, ref), k) for k, ref in refs.items() if k != ignore)
            return group[pos], pos, round(score, 3)

        print(cutoff, 'controls correct', sum(nearest(v, p)[0] == group[p] for p, v in refs.items()))
        for edge in (1336, 1340, 1344, 1346):
            print(edge, nearest(vector(images[12], (1324, 45, edge, 70), cutoff)))


def audit():
    for label in ('x_r', 'x2', 'p', 'hash_i', 'longs', 'cc'):
        print(label, Counter(vals[i] for signs, vals in pairs.values()
                             for i, sign in enumerate(signs) if sign == label))
    assert sorted(s for s, value in key.items() if value == 'i') == ['cc', 'hash_i', 'longs']
    for d, text in streams.items():
        print(d, 'oict', text.count('oict'))
    readings = ['copy\tfirst_position\tpassage\tsign_outputs']
    proposed = set()
    for expressions in [
        ('despiceries', 'desg?ceryes', 'despiceries'),
        ('uauldroitbien', 'uauldro?ctbien', 'uauldroientbien'),
        ('nauiresdeguerealacom', 'nauiresdepuerealacom', 'nauiresdepuerealacom'),
        ('enpalice', 'e?galice', 'engalice'),
    ]:
        for doc, word in zip(('41', '43', '44'), expressions):
            assert streams[doc].count(word) == 1, (doc, word)
            i = streams[doc].index(word)
            sites = list(dict.fromkeys(labels[doc][i:i+len(word)]))
            signs = [pairs[r][0][j-1] for r, j in sites]
            values = [pairs[r][1][j-1] for r, j in sites]
            assert ''.join(values).replace('[...]', '?') == word
            reading = word
            if doc == '43' and word in ('desg?ceryes', 'uauldro?ctbien'):
                row, slot = labels[doc][i+word.index('?')]
                proposed.add(f'{row}.{slot}')
                reading = word.replace('?', '[?i]')
            first = '{}.{}'.format(*sites[0])
            readings.append('\t'.join((doc, first, reading, ' '.join(
                f'{s}={v}' for s, v in zip(signs, values)))))
    earlier = {row.split()[0] for f in ('parallel.tsv', 'mixed_rows.tsv')
               for row in (ROOT/f).read_text().splitlines()[1:]}
    damaged = {f'{r}.{i}' for r, (signs, vals) in pairs.items()
               for i, (sign, v) in enumerate(zip(signs, vals), 1)
               if v == '[...]' and sign.startswith('?')}
    assert len(proposed) == 2 and proposed.isdisjoint(earlier)
    assert len(damaged) == 27 and earlier | proposed == damaged
    (ROOT/'spices.tsv').write_text('\n'.join(readings)+'\n', encoding='utf8')


if __name__ == '__main__':
    audit()
    if len(sys.argv) > 1:
        compare(Path(sys.argv[1]))
