"""The preview image of each contributor's page, docs/people/cards/<id>.jpg: what a shared link shows.

A card has the person's name and their best solve (or the first one they chose), with its picture, or its ciphertext set in
type where no image may be published. docs/_people_pages.py calls make() at every build. cards/index.json records what each
card was made from, so an unchanged one is not made again and a removed person loses theirs. Needs Pillow; without it the
build goes on and a page keeps the card it has, or shows the GitHub picture.
"""
import hashlib, json, pathlib

DOCS = pathlib.Path(__file__).resolve().parent.parent / 'docs'
OUT = DOCS / 'people' / 'cards'
VERSION = 2             # raise it when the drawing changes: every card is made again
W, H, PAD = 1200, 630, 64
BG, PANEL, RULE, GOLD, HEAD, INK, PAPER, PEN = '#0b1018', '#141c28', '#3a3423', '#d9ac52', '#ffffff', '#c9c3b4', '#ece2ca', '#2a2115'
FONTS = {'serif': ('serif-latin', 'serif-latin-ext', 'serif-greek', 'serif-cyrillic'), 'mono': ('mono-latin', 'mono-latin-ext', 'mono-greek', 'mono-cyrillic', 'serif-latin', 'serif-latin-ext', 'serif-greek')}


class Type:
    """The site's own fonts at one size. Each is split by script, so a character is drawn with the first file that has it, and
    left out when none has (a Chinese title keeps its Latin words)."""
    def __init__(self, family, size, weight):
        from PIL import ImageFont
        self.fonts, self.pick = [], {}
        for name in FONTS[family]:
            f = ImageFont.truetype(str(DOCS / 'fonts' / f'{name}.woff2'), size)
            f.set_variation_by_axes([weight])          # both families have the one axis
            self.fonts.append((f, self.shape(f, '\uffff')))
        self.asc, self.desc = self.fonts[0][0].getmetrics()

    @staticmethod
    def shape(f, ch):
        m = f.getmask(ch)
        return f.getlength(ch), m.size, bytes(m)

    def font(self, ch):
        if ch not in self.pick:
            self.pick[ch] = self.fonts[0][0] if ch.isspace() else next((f for f, none in self.fonts if self.shape(f, ch) != none), None)
        return self.pick[ch]

    def runs(self, text):
        out = []
        for ch in text:
            f = self.font(ch)
            if f is None: continue
            if out and out[-1][0] is f: out[-1][1] += ch
            else: out.append([f, ch])
        return out

    def can(self, text): return all(self.font(ch) for ch in text)

    def width(self, text): return sum(f.getlength(t) for f, t in self.runs(text))

    def draw(self, d, x, y, text, fill):
        for f, t in self.runs(text):
            d.text((x, y + self.asc), t, font=f, fill=fill, anchor='ls'); x += f.getlength(t)

    def wrap(self, text, room, lines):
        out, cur = [], ''
        words = text.split()
        for i, w in enumerate(words):
            if cur and self.width(f'{cur} {w}') > room:
                if len(out) == lines - 1:
                    while cur and self.width(cur + '…') > room: cur = cur[:-1]
                    return out + [cur.rstrip(' ,;:') + '…']
                out.append(cur); cur = w
            else: cur = f'{cur} {w}'.strip()
        return out + [cur] if cur else out


def draw(card):
    from PIL import Image, ImageDraw, ImageOps
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    pic_h = 250
    y0 = H - pic_h
    if card['image'] and (DOCS / card['image']).is_file():
        with Image.open(DOCS / card['image']) as src:
            im.paste(ImageOps.fit(src.convert('RGB'), (W, pic_h), Image.LANCZOS, centering=(.3, .3)), (0, y0))
    elif card['cipher'] and Type('mono', 34, 500).can(card['cipher']):     # a sign the fonts lack must not vanish from a ciphertext
        d.rectangle((0, y0, W, H), fill=PAPER)
        t = Type('mono', 34, 500)
        for i, line in enumerate(t.wrap(card['cipher'], W - 2 * PAD, 4)): t.draw(d, PAD, y0 + 26 + i * 52, line, PEN)
    else:
        y0 = H
    d.rectangle((0, y0 - 4, W, y0), fill=GOLD)
    small = Type('serif', 26, 600)
    small.draw(d, PAD, 44, 'Cyphersolver', GOLD)
    small.draw(d, W - PAD - small.width(card['kicker']), 44, card['kicker'], INK)
    size = 84
    while size > 44 and Type('serif', size, 500).width(card['name']) > W - 2 * PAD: size -= 6
    big = Type('serif', size, 500)
    y = 104
    for line in big.wrap(card['name'], W - 2 * PAD, 2): big.draw(d, PAD, y, line, HEAD); y += round(size * 1.12)
    if card['line']:
        t = Type('serif', 30, 400); t.draw(d, PAD, y + 6, t.wrap(card['line'], W - 2 * PAD, 1)[0], INK)
    if card['title']:
        t = Type('serif', 34, 400)
        lines = t.wrap(card['title'], W - 2 * PAD, 2)
        y = y0 - 30 - 46 * len(lines)
        for line in lines: t.draw(d, PAD, y, line, GOLD); y += 46
    return im


def digest(card):
    h = hashlib.sha1(json.dumps([VERSION, card], ensure_ascii=False, sort_keys=True).encode())
    if card['image'] and (DOCS / card['image']).is_file(): h.update((DOCS / card['image']).read_bytes())
    return h.hexdigest()[:12]


def make(cards):
    """Bring docs/people/cards/ up to date with {id: card}. Returns a line for the build log."""
    try:
        import PIL  # noqa: F401
    except ImportError:
        return 'Pillow is not installed, cards left as they are'
    try:
        Type('serif', 26, 600)
    except (OSError, NotImplementedError) as err:       # a Pillow built without WOFF2 or variable-font support
        return f'this Pillow cannot read the site fonts ({err}), cards left as they are'
    OUT.mkdir(parents=True, exist_ok=True)
    index = OUT / 'index.json'
    old = json.loads(index.read_text(encoding='utf-8')) if index.exists() else {}
    new = {w: digest(c) for w, c in cards.items()}
    made = 0
    for w, h in new.items():
        f = OUT / f'{w}.jpg'
        if old.get(w) == h and f.exists(): continue
        draw(cards[w]).save(f, 'JPEG', quality=80, optimize=True, progressive=True)
        made += 1
    for f in OUT.glob('*.jpg'):
        if f.stem not in new: f.unlink()
    index.write_text(json.dumps(dict(sorted(new.items())), indent=0) + '\n', encoding='utf-8', newline='\n')
    return f'{len(new)}, {made} made'
