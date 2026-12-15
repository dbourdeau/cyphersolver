"""Compare the proposed 20 with every other 20 and the remaining first-hand o."""
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from code_context import streams

# View, x and y of the oval on the half-size BnF image.
sites = {
    ('f161r', 7, 20): (167, 3710, 977),
    ('f158r', 16, 24): (164, 3682, 1806),
    ('f158v', 6, 1): (165, 683, 855),
    ('f160r', 17, 22): (166, 3608, 2688),
    ('f161v', 10, 26): (168, 1841, 1205),
    ('f208v', 13, 5): (217, 954, 1973),
    ('f209v', 1, 25): (218, 1965, 481),
    ('f209v', 2, 18): (218, 1682, 556),
    ('f209v', 8, 4): (218, 966, 1030),
    ('f209v', 9, 12): (218, 1394, 1109),
}
control = ('f161v', 9, 4)


def check():
    signs = {(p, int(line), k): (hand, s) for hand, (p, line, k), s in streams()}
    assert {loc for loc, (_, s) in signs.items() if s == '20'} == set(sites)
    assert {loc for loc, v in signs.items() if v == (0, 'o')} == {control}
    print(len(sites), 'groups labelled 20, one separate first-hand o')


def sheet(folder):
    from PIL import Image, ImageDraw
    folder.mkdir(parents=True, exist_ok=True)
    out = Image.new('L', (900, 720), 255)
    draw = ImageDraw.Draw(out)
    for i, (loc, (view, x, y)) in enumerate((sites | {control: (168, 783, 1124)}).items()):
        path = folder / f'{view}.jpg'
        if not path.exists():
            volume = 'btv1b90639282' if view < 200 else 'btv1b9063927n'
            url = f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{volume}/f{view}/full/pct:50/0/default.jpg'
            subprocess.run(['curl', '-fsSL', url, '-o', str(path)], check=True)
        with Image.open(path) as image:
            tile = image.crop((x-85, y-36, x+50, y+36))
        a, b = 300*(i % 3), 175*(i // 3)
        out.paste(tile.resize((270, 144)), (a, b))
        draw.text((a+8, b+148), '.'.join(map(str, loc)), fill=0)
    draw.text((10, 700), 'Source gallica.bnf.fr / BnF, Français 15567 and 15568', fill=0)
    out.save(folder / 'twenty.png')


if __name__ == '__main__':
    check()
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))
