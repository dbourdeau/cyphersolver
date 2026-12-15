"""The cipher iceberg (docs/iceberg.html): its tier sections, its corpus data and its poster.

  docs/iceberg.json        hand-written: the tiers and their entries, with sources. The page is rendered from it.
  docs/iceberg-data.json   generated: one point for every write-up and every open catalogue entry, drawn in the ice
                           by iceberg.js (story tier, year, outcome method, archive), and the count of unvetted leads.
  docs/iceberg-snips.json  generated: the cipher snip of each write-up that has one, with its caption and credit.
  docs/iceberg_poster.png  the flat poster (the share image). Not rebuilt by the site build, because a different
                           Pillow or font would change its bytes: run `python docs/_iceberg_page.py --poster`.

    python docs/_iceberg_page.py            check iceberg.json (ids, sources, links) and report
    python docs/_iceberg_page.py --poster   draw the poster again after editing iceberg.json

The site build calls render(), which refuses a broken iceberg.json, and build_data().
Leads are not on the site (research/leads.json): only their count goes into the data, no title and no shelfmark.
"""
import hashlib, html, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = HERE / 'iceberg.json'
START, END = '<!-- ib:tiers:start -->', '<!-- ib:tiers:end -->'
TRIES = ('caesar', 'pigpen', 'count', 'nomenclator', 'climb', 'atbash', 'draw')   # the widgets iceberg-try.js has
# story mode: the tier a write-up sits in when no entry of the page links to it
T_ARCHIVE, T_OLD, T_UNREAD = 5, 6, 7
OLD_BEFORE = 1400


def load():
    return json.loads(SRC.read_text(encoding='utf-8'))


def plain(s):
    return html.unescape(re.sub(r'<[^>]+>', '', str(s or ''))).strip()


def entries(data):
    return [(t, it) for t in data['tiers'] for it in t['items']]


def check(data, docs=HERE):
    """Problems in iceberg.json, as a list of strings (empty when sound)."""
    bad, seen = [], set()
    tiers = data.get('tiers') or []
    for k, t in enumerate(tiers):
        if t.get('n') != k + 1: bad.append(f'tier {k + 1}: "n" is {t.get("n")!r}')
        if k and t['y0'] != tiers[k - 1]['y1']: bad.append(f'tier {t["n"]}: y0 {t["y0"]} does not continue tier {k} (y1 {tiers[k - 1]["y1"]})')
        if not t['y0'] > t['y1']: bad.append(f'tier {t["n"]}: y0 must be above y1')
        for f in ('name', 'hid', 'h', 'lead'):
            if not t.get(f): bad.append(f'tier {t["n"]}: no "{f}"')
        tr = t.get('try')
        if tr and tr.get('id') not in TRIES: bad.append(f'tier {t["n"]}: unknown try "{tr.get("id")}"')
        if tr and not tr.get('label'): bad.append(f'tier {t["n"]}: try without a label')
        for it in t.get('items') or []:
            i = it.get('id') or '?'
            if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', i): bad.append(f'entry "{i}": the id must be lower-case letters, digits and hyphens')
            if i in seen: bad.append(f'entry "{i}": id used twice')
            seen.add(i)
            for f in ('title', 'yr', 'src'):
                if not plain(it.get(f)): bad.append(f'entry "{i}": no "{f}"')
            if not it.get('body') or not all(plain(p) for p in it['body']): bad.append(f'entry "{i}": empty body')
            for f in [it.get('title', ''), it.get('src', '')] + list(it.get('body') or []):
                if re.search(r'<(?!/?(?:i|b|em|a|span|sup|sub)\b)', f): bad.append(f'entry "{i}": markup other than i, b, em, a, span, sup, sub')
            site = it.get('site')
            if site:
                href = site.get('href', '')
                if not plain(site.get('text')): bad.append(f'entry "{i}": site link without text')
                if not re.fullmatch(r'[\w-]+\.html(#[\w-]+)?', href) or not (docs / href.split('#')[0]).is_file():
                    bad.append(f'entry "{i}": site link {href!r} is not a page of this site')
    return bad


# ---------------------------------------------------------------- the page

def thumb(name, width=480):
    """The thumbnail of a site image if the build has made one, else the image itself."""
    f = HERE / 'thumbs' / 'index.json'
    idx = json.loads(f.read_text(encoding='utf-8')) if f.is_file() else {}
    w = (idx.get(name) or {}).get('w') or []
    return f'thumbs/{pathlib.Path(name).stem}-{width}.webp' if width in w else name


def figure(it, images):
    """The cipher snip of the write-up an entry links to, credited."""
    slug = ((it.get('site') or {}).get('href') or '').split('.html')[0]
    im = (images or {}).get(slug)
    if not im: return ''
    return (f'\n      <figure class="ib-fig"><a href="{slug}.html"><img src="{thumb(im[0])}" alt="{html.escape(plain(im[1]), quote=True)}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{html.escape(plain(im[2]), quote=False)}</figcaption></figure>')


def render_tiers(data, images=None):
    out = []
    for t in data['tiers']:
        o = [f'<section class="ib-ch ib-tier" id="tier-{t["n"]}" data-tier="{t["n"]}" data-name="{t["name"]}" data-y0="{t["y0"]}" data-y1="{t["y1"]}">',
             '  <div class="ib-say">',
             f'    <p class="ib-k">Tier {t["n"]} &middot; {t["name"]}</p>',
             f'    <h2 id="{t["hid"]}" class="ib-h">{t["h"]}</h2>',
             f'    <p class="ib-l">{t["lead"]}</p>']
        tr = t.get('try')
        if tr:
            o.append(f'    <details class="ib-try" data-try="{tr["id"]}"><summary><span>Try it</span> {tr["label"]}</summary>'
                     '<div class="ib-try-body"><p class="ib-try-wait">This part needs JavaScript.</p></div></details>')
        o += ['  </div>', '  <ul class="ib-items">']
        for it in t['items']:
            body = ''.join(f'\n      <p>{p}</p>' for p in it['body'])
            site = it.get('site')
            o.append(f'    <li id="ib-{it["id"]}"><details><summary><b>{it["title"]}</b> <span class="yr">{it["yr"]}</span></summary><div class="ib-body">'
                     f'{body}{figure(it, images)}\n      <p class="ib-src">{it["src"]}</p>'
                     + (f'\n      <p class="ib-site"><a href="{site["href"]}">On this site: {site["text"]}</a></p>' if site else '')
                     + '</div></details></li>')
        out += o + ['  </ul>', '</section>', '']
    return '\n'.join(out) + '\n'


def render(s, images=None):
    """iceberg.html with its tier sections written from iceberg.json. Raises on a broken file."""
    data = load()
    bad = check(data)
    if bad: raise SystemExit('iceberg.json:\n  ' + '\n  '.join(bad))
    if START not in s or END not in s: raise SystemExit('iceberg.html: the ib:tiers markers are missing')
    a, b = s.index(START) + len(START), s.index(END)
    s = s[:a] + '\n' + render_tiers(data, images) + s[b:]
    for name in ('iceberg-data.json', 'iceberg-snips.json'):       # the data files carry a hash of their own content
        f = HERE / name
        v = hashlib.sha1(f.read_bytes()).hexdigest()[:8] if f.is_file() else '0'
        s = re.sub(rf'{re.escape(name)}(?:\?v=\w+)?"', f'{name}?v={v}"', s)
    return s


# ---------------------------------------------------------------- the corpus

def build_data(pages, profiles, images, skip=()):
    """Write iceberg-data.json and iceberg-snips.json. Returns (write-ups, open entries, leads, snips)."""
    import _catalogue_page as C, _repositories as R, _methods as M
    data = load()
    linked = {}                                        # write-up slug -> tier of the shallowest entry that links to it
    for t, it in entries(data):
        slug = ((it.get('site') or {}).get('href') or '').split('.html')[0]
        if slug: linked.setdefault(slug, t['n'])
    repos, rix = [], {}
    def repo(rid):
        if rid not in rix:
            r = R.BY_ID.get(rid) or {}
            rix[rid] = len(repos); repos.append([rid, r.get('short') or r.get('name') or 'Archive not identified', r.get('city') or ''])
        return rix[rid]
    W, snips = [], {}
    for p in pages:
        if p['slug'] in skip or not (HERE / (p['slug'] + '.html')).is_file(): continue
        y = p.get('y') or 0
        m = M.KEY.get(p.get('method')) or 'na'
        if p['slug'] in linked: tier = linked[p['slug']]
        elif m == 'notsolved': tier = T_UNREAD
        elif y and y < OLD_BEFORE: tier = T_OLD
        else: tier = T_ARCHIVE
        rid = None
        for f in p.get('folders') or []:
            for d in (profiles[f].get('documents') or []):
                rid = R.guess({'id': None, 'shelfmark': d.get('shelfmark') or ''})
                if rid: break
            if rid: break
        im = images.get(p['slug'])
        if im: snips[p['slug']] = [thumb(im[0]), plain(im[1]), plain(im[2])]
        W.append([p['slug'], plain(p['label']), round(y, 2) if y else 0, m, p.get('extent') == 'partial' and 1 or 0, tier,
                  repo(rid or 'unidentified'), 1 if im else 0])
    O = []
    for e in C.DATA['entries']:
        if not C.is_open(e): continue
        t = plain(e.get('title'))
        O.append([e['id'], e.get('year') or 0, t if len(t) <= 110 else t[:108].rsplit(' ', 1)[0] + '…', repo(R.of(e))])
    n_leads = lead_count()
    out = {'methods': {M.KEY[k]: M.LABEL[k] for k in M.METHODS}, 'repos': repos, 'w': W, 'o': O, 'leads': n_leads}
    (HERE / 'iceberg-data.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    (HERE / 'iceberg-snips.json').write_text(json.dumps(snips, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    return len(W), len(O), n_leads, len(snips)


def lead_count():
    lf = ROOT / 'research' / 'leads.json'
    leads = json.loads(lf.read_text(encoding='utf-8')).get('leads', []) if lf.is_file() else []
    return sum(1 for l in leads if (l.get('vetting') or {}).get('verdict') in (None, 'open'))


# ---------------------------------------------------------------- the poster

def poster(path=HERE / 'iceberg_poster.png', size=(1200, 630)):
    """The flat iceberg, in the layout of the internet picture: the tiers as bands, the entries written in them."""
    from PIL import Image, ImageDraw, ImageFont
    data = load()
    Wd, Hd = size
    S = 2                                                # drawn at twice the size, then reduced
    W, H = Wd * S, Hd * S
    def font(names, px):
        for n in names:
            try: return ImageFont.truetype(n, px * S)
            except OSError: pass
        return ImageFont.load_default(px * S)
    SANS, BOLD = ['segoeui.ttf', 'DejaVuSans.ttf', 'arial.ttf'], ['seguisb.ttf', 'segoeuib.ttf', 'DejaVuSans-Bold.ttf', 'arialbd.ttf']
    im = Image.new('RGB', (W, H))
    px = im.load()
    wl = int(H * 0.2)                                     # the waterline
    sky = [(28, 30, 70), (108, 86, 140), (246, 150, 104)]
    sea = [(18, 104, 132), (6, 46, 72), (2, 12, 24)]
    def grad(stops, f):
        f = min(max(f, 0), 1) * (len(stops) - 1); i = min(int(f), len(stops) - 2); k = f - i
        return tuple(int(stops[i][c] + (stops[i + 1][c] - stops[i][c]) * k) for c in range(3))
    for y in range(H):
        c = grad(sky, y / wl) if y < wl else grad(sea, ((y - wl) / (H - wl)) ** 0.8)
        for x in range(W): px[x, y] = c
    d = ImageDraw.Draw(im, 'RGBA')
    tiers = data['tiers']
    top, bot = tiers[0]['y0'], tiers[-1]['y1']
    cx = W * 0.5
    # the berg: a small peak above the water, a wide body under it, drawn from a width profile
    def half(yy):                                        # half-width of the ice at scene height yy, in pixels
        prof = [(14, 0.0), (9, 0.05), (1, 0.105), (0, 0.11), (-6, 0.2), (-20, 0.32), (-45, 0.38), (-70, 0.34), (-95, 0.22), (-112, 0.07), (-118, 0.0)]
        for (ya, wa), (yb, wb) in zip(prof, prof[1:]):
            if ya >= yy >= yb: return W * (wa + (wb - wa) * (ya - yy) / (ya - yb))
        return 0
    def ypx(yy):                                         # scene height -> pixel row: the tip gets a fifth of the picture
        return wl * (1 - yy / 14) if yy >= 0 else wl + (H - wl - 10 * S) * (yy / -118)
    ys = [14 - i * 0.5 for i in range(int((14 + 118) / 0.5) + 1)]
    import math
    jag = lambda yy, s: 1 + 0.07 * math.sin(yy * 0.55 + s) + 0.04 * math.sin(yy * 1.7 + s * 3)
    left = [(cx - half(yy) * jag(yy, 1.0), ypx(yy)) for yy in ys]
    right = [(cx + half(yy) * jag(yy, 4.0), ypx(yy)) for yy in ys]
    d.polygon(left + right[::-1], fill=(214, 236, 250, 255))
    under = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ud = ImageDraw.Draw(under)
    for y in range(wl, H):                                # the ice darkens with depth
        f = (y - wl) / (H - wl)
        ud.line([(0, y), (W, y)], fill=(10, 70, 110, int(60 + 120 * f)))
    mask = Image.new('L', (W, H), 0)
    ImageDraw.Draw(mask).polygon(left + right[::-1], fill=255)
    wm = Image.new('L', (W, H), 0); ImageDraw.Draw(wm).rectangle([0, wl, W, H], fill=255)
    from PIL import ImageChops
    im.paste(under, (0, 0), ImageChops.multiply(mask, wm))
    d = ImageDraw.Draw(im, 'RGBA')
    d.line([(0, wl), (W, wl)], fill=(255, 255, 255, 150), width=S)
    # tier bands and their entries
    fk, ft = font(BOLD, 11), font(SANS, 12)
    for t in tiers:
        ya, yb = ypx(min(t['y0'], 12)), ypx(t['y1'])
        if t['n'] > 1: d.line([(cx - half(t['y0']) * 1.05, ya), (cx + half(t['y0']) * 1.05, ya)], fill=(255, 255, 255, 90), width=S)
        ink = (20, 40, 62, 255) if t['n'] == 1 else (238, 246, 255, 255)
        d.text((W - 22 * S, (ya + yb) / 2), t['name'].upper(), font=fk, fill=(255, 143, 133, 255), anchor='rm')
        names = [plain(it['title']) for it in t['items']]
        rows, rowh = [], 15 * S
        maxrows = max(1, int((yb - ya - 6 * S) // rowh))
        ymid = (t['y0'] + t['y1']) / 2
        room = (half(ymid) * 2 * 0.86) if t['n'] > 1 else W * 0.9
        line = ''
        for n in names:
            trial = (line + '   ·   ' + n) if line else n
            if d.textlength(trial, font=ft) > room and line: rows.append(line); line = n
            else: line = trial
        if line: rows.append(line)
        if len(rows) > maxrows: rows = rows[:maxrows]; rows[-1] = rows[-1].rsplit('   ·   ', 1)[0] + '   ·   …'
        y0 = (ya + yb) / 2 - (len(rows) - 1) * rowh / 2
        if t['n'] == 1:                                  # the tip is narrow: its names sit in the sky on both sides of it
            h2 = (len(names) + 1) // 2
            for side, part in ((-1, names[:h2]), (1, names[h2:])):
                x = cx + side * (half(2) + 26 * S)
                for k, n in enumerate(part):
                    d.text((x, wl - (len(part) - k) * rowh + 2 * S), n, font=ft, fill=(255, 255, 255, 240), anchor='rm' if side < 0 else 'lm')
            continue
        for k, r in enumerate(rows):
            d.text((cx, y0 + k * rowh), r, font=ft, fill=ink, anchor='mm')
    d.text((22 * S, 16 * S), 'The cipher iceberg', font=font(BOLD, 30), fill=(255, 255, 255, 255))
    d.text((W - 22 * S, 26 * S), 'cyphersolver.com/iceberg', font=font(SANS, 13), fill=(255, 255, 255, 220), anchor='rm')
    im = im.resize((Wd, Hd), Image.LANCZOS)
    im.save(path, optimize=True)
    return path


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    d = load()
    bad = check(d)
    for b in bad: print('  ' + b)
    print(f'iceberg.json: {len(d["tiers"])} tiers, {len(entries(d))} entries, {sum(1 for _, it in entries(d) if it.get("site"))} with a link into the site')
    if '--poster' in sys.argv and not bad: print('poster:', poster())
    print('result:', 'broken' if bad else 'valid')
    sys.exit(1 if bad else 0)
