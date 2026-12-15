"""Compare the feet of all transcribed F and hooked-FF signs in nine half-size scans."""
import csv
from pathlib import Path
import re
import sys

from PIL import Image, ImageDraw

BASE = Path(__file__).resolve().parent
VIEWS = dict(zip('158r 158v 160r 160v 161r 161v 207r 207v 208r 208v 209r 209v'.split(),
                 (164, 165, 166, 167, 167, 168, 215, 216, 216, 217, 217, 218)))


def sites():
    expected = {}
    for folio in VIEWS:
        for path in BASE.glob(f'f{folio}*/lines.tsv'):
            with path.open(encoding='utf8') as stream:
                for row in csv.DictReader(stream, delimiter='\t'):
                    signs = row['signs'].split()
                    for pos, label in enumerate(signs, 1):
                        if label in ('F', 'hooked-FF'):
                            expected[folio, int(row['line']), pos] = label, signs[pos:pos+1]
    with (BASE / 'hooked_ff.tsv').open() as stream:
        for folio, line, pos, x, y in csv.reader(stream, delimiter='\t'):
            label, after = expected.pop((folio, int(line), int(pos)))
            yield f'{folio}.{line}.{pos}', VIEWS[folio], int(x), int(y), label, after
    assert not expected, expected


def width(tile, threshold):
    runs = (len(run) for y in range(tile.height)
            for run in re.findall('1+', ''.join(
                '1' if tile.getpixel((x, y)) < threshold else '0'
                for x in range(tile.width))))
    return max(runs, default=0)


def main(folder):
    sheet = Image.new('L', (1080, 1144), 255)
    draw = ImageDraw.Draw(sheet)
    previous = None
    sizes = [(4397, 3446), (4398, 3444), (4395, 3444), (4395, 3440), (4397, 3447),
             (4821, 3400), (4821, 3401), (4822, 3403), (4823, 3402)]
    expected_size = dict(zip(sorted(set(VIEWS.values())), sizes, strict=True))
    for n, (site, view, x, y, label, after) in enumerate(sites()):
        if view != previous:
            with Image.open(folder / f'{view}.jpg') as source:
                assert source.size == expected_size[view], (view, source.size)
                image = source.convert('L')
            previous = view
        a, b = n % 12 * 90, n // 12 * 104
        sheet.paste(image.crop((x-45, y-43, x+45, y+43)), (a, b))
        draw.text((a+2, b+86), site, fill=0)
        tile = image.crop((x-20, y+28, x+24, y+41))
        values = [width(tile, t) for t in (140, 160, 180, 200)]
        if max(values) >= 11 or label == 'hooked-FF' or after == ['w']:
            print(site, label, *values, 'before w' if after == ['w'] else '')
    assert n + 1 == 129
    sheet.save(folder / 'double-shafts.png')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
