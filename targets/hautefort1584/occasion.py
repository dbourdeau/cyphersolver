"""Compare three readings of occasion and the nearby first-hand f forms."""
import csv
import subprocess
import sys
from pathlib import Path

from code_context import BASE, literal

# View and centre on half-size Gallica images. Include every f and
# hookfoot on 160r, 161r and 161v, then the second hand's occasion.
sites = {
    ('f160r', 4, 24): (166, 3532, 1314),
    ('f160r', 9, 17): (166, 3280, 1873),
    ('f160r', 12, 26): (166, 3826, 2132),
    ('f161v', 3, 10): (168, 978, 596),
    ('f160r', 11, 20): (166, 3524, 2060),
    ('f161r', 12, 28): (167, 3956, 1443),
    ('f209r', 8, 21): (217, 3821, 1064),
}


def compare():
    found = set()
    for page in ('f160r', 'f161r', 'f161r-end', 'f161v', 'f209r'):
        with (BASE / page / 'lines.tsv').open() as src:
            seq = [((page, int(row['line']), pos), sign)
                   for row in csv.DictReader(src, delimiter='\t')
                   for pos, sign in enumerate(row['signs'].split(), 1)]
        for i, (site, sign) in enumerate(seq):
            if page == 'f209r' and site not in sites:
                continue
            if sign not in ('f', 'hookfoot'):
                continue
            found.add(site)
            if sign == 'hookfoot':
                word = [s for _, s in seq[i-1:i+6]]
                masked = literal(word, int(page == 'f209r'))
                assert masked == 'o?asion'
                print(site, *word, masked.replace('?', '[cc]'))
    assert found == set(sites)


def sheet(folder):
    from PIL import Image, ImageDraw
    folder.mkdir(parents=True, exist_ok=True)
    out = Image.new('L', (640, 380), 255)
    draw = ImageDraw.Draw(out)
    for i, ((page, line, pos), (view, x, y)) in enumerate(sites.items()):
        volume = 'btv1b9063927n' if view == 217 else 'btv1b90639282'
        path = folder / f'{view}.jpg'
        if not path.exists():
            url = f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{volume}/f{view}/full/pct:50/0/default.jpg'
            subprocess.run(['curl', '-fsSL', url, '-o', str(path)], check=True)
        with Image.open(path) as image:
            tile = image.crop((x-37, y-42, x+37, y+38))
        a, b = 160*(i%4), 180*(i//4)
        out.paste(tile.resize((148, 160)), (a+6, b))
        draw.text((a+20, b+161), f'{page}.{line}.{pos}', fill=0)
    draw.text((10, 361), 'Source gallica.bnf.fr / BnF   ·   Français 15567 and 15568', fill=0)
    out.save(folder / 'occasion.png')


if __name__ == '__main__':
    compare()
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))
