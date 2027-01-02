"""The first screen of a write-up: who wrote to whom, one line of the text, the page itself, and one plain verdict.

wrap() runs at the end of process() in _build_site.py and adds, inside the page's own <section class="hero">:
  .op-lead    round the kicker, title, standfirst, portraits and buttons, with .op-quote and .op-verdict put in
  .op-fig     the manuscript (IMAGES in _manifest.py), sharp and zoomable; across the top when it is a wide strip (.op-wide)
  .op-cover   where no image is published: the ciphertext itself, set in type, from reveal/<slug>.json or the cipherstrip
  .op-record  round the dateline, method, credits and map
It only inserts, never moves, so unwrap() gives the page back exactly; normalise() and process() both call it first.

The quoted line is the manifest's `quote`, or the first quotation in the glance box's "What it says". A quote that is a
count, a key entry or a run of figures is not a line of the text and is left out.
  python docs/_openings.py      lists the write-ups with no picture or no quoted line, and why (_openings.json is not kept)
"""
import html, json, pathlib, re
import _images as IMG
import _methods as M

HERE = pathlib.Path(__file__).parent
WIDE, WIDE_MIN = 2.9, 1000          # a strip at least this many times wider than high, and this many pixels, runs across the top

INSERTED = re.compile(r'<!-- op -->.*?<!-- /op -->', re.S)

def unwrap(s):
    s = INSERTED.sub('', s)
    # a few pages wrap their hero in one more <div class="in">, which nothing styles and which the opening cannot sit inside
    s = re.sub(r'(<section class="hero[^>]*>)\s*<div class="in">(.*?)</div>\s*(</section>)', r'\1\2\3', s, count=1, flags=re.S)
    return re.sub(r'<section class="hero op(?: op-[a-z]+)*">', '<section class="hero">', s, count=1)

def text(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).strip()

# ---------------------------------------------------------------- the quoted line
CJK = re.compile(r'[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]')
COUNT = re.compile(r'\b\d[\d,./]* (?:of|and) \d|\bcipher words?\b|\bcipher groups?\b|\bgroups\b|\bsigns\b', re.I)

def is_line(t):
    """A line of text, not a count, a key entry or a run of cipher figures."""
    bare = t.replace(' ', '')
    if not bare or COUNT.search(t) or re.search(r'\S = \S', t): return False
    letters = sum(c.isalpha() for c in t)
    if letters / len(bare) <= .72: return False
    return len(CJK.findall(t)) >= 5 or (len(t.split()) >= 3 and letters >= 10)

# _opening_lines.json: slug -> q (the line, where the manifest's quote is not one; '' = the page has none worth quoting),
# en (the line in English), by ('page': the page's own translation; 'new': made for the opening), qen (q is itself English
# from the page), note ('clear text': the line stood unenciphered in the letter)
LINES = json.loads((HERE / '_opening_lines.json').read_text(encoding='utf-8'))

def english(slug):
    return LINES.get(slug, {}).get('en', '')

def quote(page, s):
    own = LINES.get(page['slug'], {})
    if 'q' in own:
        q = html.escape(own['q'].strip(), quote=False)
        return q if not q or re.search(r'[“«»„]', q) else f'&ldquo;{q}&rdquo;'
    q = re.sub(r'\s*(?:&middot;|·)\s*(?:[\d.]+%|[^·]*(?:per letter|shuffled|\bnats\b)).*$', '', (page.get('quote') or '').strip())      # a measured share is the verdict's business
    if q and is_line(text(q)):
        t = text(q)
        # some manifest quotes were cut at a fixed length in mid-word: the cut is shown
        if not re.search(r'[“”"«»„]', t) and len(t) >= 85 and not re.search(r'[.!?…。]$', t): q = re.sub(r'[\s,;:]*\s\S+$', '', q); q += '' if q[-1] in '.!?' else '&hellip;'
        return q
    m = re.search(r'<dt>\s*What (?:it says|the letters? says?|the text says)\s*</dt>\s*<dd>(.*?)</dd>', s, re.S)
    for x in re.findall(r'(?:&ldquo;|“).*?(?:&rdquo;|”)', m.group(1) if m else '', re.S):
        x = re.sub(r'</?(?!i\b|em\b)[a-z][^>]*>', '', x)
        if x.count('<') == 2 * x.count('</') and is_line(text(x)) and 25 <= len(text(x)) <= 190: return x
    return ''

def card_line(page):
    """The line for a card: the same line as the opening, but the English first, since a card has room for little else."""
    en, q = english(page['slug']), quote(page, '') or page.get('quote', '')
    return f'<span class="en" lang="en">&ldquo;{html.escape(en, quote=False)}&rdquo;</span> <span class="orig">{q}</span>' if en else q

# ---------------------------------------------------------------- the verdict
HOW = {
    M.CT:      'The key was recovered from the ciphertext alone',
    M.EXT_PT:  'The key was rebuilt from a plaintext found elsewhere',
    M.ADJ_PT:  'The key was rebuilt from plaintext beside the cipher',
    M.EXT_KEY: 'An existing key was matched to it',
    M.KNOWN:   'Its key was already known',
    M.DECIPH:  'The text comes from an existing decipherment',
}

def share(frac):
    """A share as a percentage. It must not round up to the bar or to 100% (74.7% shown as 75%, 99.5% as 100%)."""
    pct = 100 * frac
    if round(pct) != int(pct) and (round(pct) >= 75 > pct or round(pct) == 100 > pct): return f'{pct:.1f}' if f'{pct:.1f}' != '100.0' else '99.9'
    return f'{pct:.1f}' if abs(pct * 2 - round(pct * 2)) < 1e-6 and round(pct * 2) % 2 == 1 else str(round(pct))

def verdict(page, outcome):
    """One sentence on how much of the text is out, one on how. The figure is the outcome line's own, never counted again."""
    m, ext = page.get('method'), page.get('extent')
    if m not in HOW and m != M.NOT: return ''
    if page.get('parts') and len({x[1] for x in page['parts']}) > 1: much, how = 'Several texts, each with its own outcome', ''
    elif m == M.NOT: much, how = 'Not solved', ''
    elif M.key_only(m, ext): much, how = 'The key is known, the text is not', HOW[m]
    elif ext == 'complete':
        # complete starts at 75% of the words: "in full" only when every cipher word is sure, and no claim where words were not counted
        frac = page.get('frac') if page.get('frac_unit') == 'words' and page.get('frac_src') == 'read' else None
        much = 'Deciphered' if frac is None else 'Deciphered in full' if frac >= 1 else f'Deciphered: {share(frac)}% of the cipher words are sure'
        how = HOW[m]
    elif ext == 'partial': much, how = 'Deciphered in part', HOW[m]
    else: much, how = 'Text not obtained', ''
    pct = re.search(r'\(([\d.]+)% of cipher words sure', outcome)
    if ext == 'partial' and pct and not much.startswith('Several'): much += f': {pct.group(1)}% of the cipher words are sure'
    st = 'full' if ext == 'complete' else 'part' if ext == 'partial' else 'open'
    how = f' <a href="glossary.html#{M.KEY[m]}">{how}</a>.' if how else ''
    return f'<p class="op-verdict v-{st}"><b>{much}.</b>{how}</p>'

# ---------------------------------------------------------------- the picture, or the ciphertext set in type
def tokens(slug, room=330):
    """The start of the transcribed ciphertext as HTML, clear words in italics, or '' when there is too little of it."""
    p = HERE / 'reveal' / f'{slug}.json'
    if not p.exists(): return ''
    ts = [t for t in json.loads(p.read_text(encoding='utf-8')).get('tokens', []) if t.get('g') or t.get('cls') == 'plain']
    signs = [t['g'] for t in ts if t.get('g')]
    if len(signs) < 12 and sum(map(len, signs)) < 60: return ''
    words = sum(bool(t.get('w')) for t in ts) * 12 >= len(signs) and max(map(len, signs)) <= 2 and not any(g.isdigit() and len(g) > 1 for g in signs)
    out, n = [], 0
    for i, t in enumerate(ts):
        g = t.get('g'); v = str(g or t.get('p') or '').strip()
        if not v: continue
        if n + len(v) > room: out.append(' &hellip;'); break
        gap = '' if not out or (words and g and not t.get('w')) else ' '
        out.append(gap + (html.escape(v) if g else f'<i>{html.escape(v)}</i>')); n += len(v) + len(gap)
    return ''.join(out).strip()

def cipherish(t):
    """True for a line of ciphertext: figures, signs, capitals or equal groups, and not prose, a key entry or a remark."""
    w = [x for x in t.split() if x not in '·…']
    if not w or len(t.replace(' ', '')) < 8 or re.search(r'[=→“(:]', t): return False
    a = [c for c in t if c.isalpha()]
    if len(w) >= 5 and min(map(len, w)) == max(map(len, w)) >= 4: return True
    if a and sum(c.isupper() for c in a) > .8 * len(a): return True
    return sum(len(x) > 2 and x.isalpha() for x in w) < .35 * len(w)

# ciphertext lines to take where the shapes cannot tell: route and vowelless ciphers look like prose, spaced plaintext like cipher
STRIP_LINES = {'agad131': 1, 'soviet1919': 1, 'ernestomadero1911': 1, 'mir1919no159': 0, 'flak1940': 0, 'r9319': 0,
               'milroy': 1, 'timesaibara1854': 1, 'prague1611': 1, 'prussia1702': 1}

def strip(s, take=None):
    """The ciphertext lines at the head of the cipherstrip. The strip also carries readings, key entries and notes."""
    m = re.search(r'<div class="cipherstrip"[^>]*>(.*?)</div>', s, re.S)
    out, shape = [], None
    for x in re.split(r'<br\s*/?>|</span>', m.group(1) if m else ''):
        t = text(x).split('→')[0].strip()
        t = re.sub(r'\s*\([^)]*\)?$', '', t)
        if not t: continue
        n = len(t.replace(' ', '')) or 1
        sh = (sum(c.isdigit() for c in t) / n, sum(c.isupper() for c in t) / n, sum(c.isalpha() for c in t) / n)
        if take is not None:
            if len(out) >= take: break
        elif not cipherish(t) or shape and max(abs(p - q) for p, q in zip(sh, shape)) > .2: break
        shape = shape or sh; out.append(html.escape(t, quote=False))
    return '<br>'.join(out)

def body_image(s):
    """The manuscript shown further down a page that has no picture in the manifest."""
    for f in re.findall(r'<figure(?! class="(?:party|mapsnip))[^>]*>.*?</figure>', s[s.find('<main>'):], re.S):
        m = re.search(r'<img[^>]*?src="([^"]*(?:/leaf_1\.jpg|_papyrus\.jpg|-curves\.png))"', f)
        if not m: continue
        alt = re.search(r'alt="([^"]*)"', f)
        cap = re.search(r'<figcaption>(.*?)</figcaption>', f, re.S)
        credit = re.search(r'Image: (.*?)(?:</span>|$)', cap.group(1) if cap else '', re.S)
        return m.group(1), alt.group(1) if alt else '', credit.group(1).strip() if credit else ''

def figure(slug, image, s):
    """(html, 'wide' | 'side' | '')"""
    if not (image and image[0].lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))): image = body_image(s)
    if image:
        wh = IMG.size(HERE / image[0])
        wide = bool(wh) and wh[0] >= WIDE_MIN and wh[0] / wh[1] >= WIDE
        cap = f'<span class="credit">Image: {image[2].rstrip(".")}.</span>' if len(image) > 2 and image[2] else ''
        kind = 'op-wide' if wide else 'op-side'
        alt = re.sub(r'<[^>]+>', '', image[1]).replace('"', '&quot;')      # the caption may carry markup, an attribute cannot
        return (f'<figure class="op-fig"><img class="{kind}-img" src="{image[0]}" alt="{alt}" fetchpriority="high">'
                f'<figcaption>{cap}</figcaption></figure>', kind)
    body = s[s.find('<main>'):]
    note = '' if re.search(r'<figure(?! class="(?:party|mapsnip))[^>]*>\s*(?:<a[^>]*>\s*)?<img', body) else ' No image of the original is published here.'
    t = tokens(slug)
    if t: cap = 'From the ciphertext, as transcribed.'
    else:
        t = strip(s, STRIP_LINES.get(slug))
        cap = 'From the ciphertext, as transcribed.'
    if not t: return '', ''
    return (f'<figure class="op-fig op-cover" translate="no"><p dir="auto">{t}</p>'
            f'<figcaption>{cap}{note}</figcaption></figure>', 'op-side')

# ---------------------------------------------------------------- the page
def wrap(s, page, image):
    """The page with its opening. s must be unwrapped, with everything else the build puts in the hero already there."""
    m = re.search(r'<section class="hero">(.*?)</section>', s, re.S)
    if not m or '</h1>' not in m.group(1) or '<p class="meta">' not in m.group(1): return s
    hero = m.group(1)
    q, (fig, kind) = quote(page, s), figure(page['slug'], image, s)
    oc = re.search(r'<p class="outcome">.*?</p>', hero, re.S)
    v = verdict(page, oc.group(0) if oc else '')
    if q:
        n = len(text(q)); size = 'short' if n <= 60 else 'long' if n > 130 else 'mid'
        if not re.search(r'[A-Za-z\u0370-\u04ff]{3}', text(q)): size += ' upright'      # no italics in Arabic, Hebrew, Chinese or Japanese
        own = LINES.get(page['slug'], {}); en = own.get('en', '')
        if en and en.lower() in text(q).lower(): en = ''
        how = 'The page\u2019s own translation' if own.get('by') == 'page' else 'Translated for this opening'
        en = f'<p class="op-en" lang="en" dir="ltr" title="{how}">{html.escape(en, quote=False)}</p>' if en else ''
        if own.get('note') == 'clear text': en += '<p class="op-note">These words were written in clear.</p>'
        hero = hero.replace('</h1>', f'</h1><!-- op --><blockquote class="op-quote {size}" dir="auto" translate="no"><p>{q}</p>{en}</blockquote><!-- /op -->', 1)
    a, b = hero.split('<p class="meta">', 1)
    hero = (f'<!-- op --><div class="op-lead"><!-- /op -->{a}<!-- op -->{v}</div>{fig}<div class="op-record"><!-- /op -->'
            f'<p class="meta">{b}<!-- op --></div><!-- /op -->')
    return s[:m.start()] + f'<section class="hero op{" " + (kind or "op-bare")}">' + hero + '</section>' + s[m.end():]

if __name__ == '__main__':
    import _manifest as MAN
    nopic, noq, n = [], [], 0
    for p in MAN.PAGES:
        f = HERE / (p['slug'] + '.html')
        if not f.exists(): continue
        s = unwrap(f.read_text(encoding='utf-8')); n += 1
        if not figure(p['slug'], MAN.IMAGES.get(p['slug']), s)[0]: nopic.append(p['slug'])
        if not quote(p, s): noq.append((p['slug'], 'its manifest quote is a count or figures' if p.get('quote') else 'no quote in the manifest', p['st']))
    print(f'{n} write-ups')
    print(f'\n{len(nopic)} with neither an image nor a transcription to set in type:\n  ' + ' '.join(nopic))
    print(f'\n{len(noq)} with no quoted line:')
    for why in sorted({w for _, w, _ in noq}): print(f'  {why}: ' + ' '.join(k for k, w, _ in noq if w == why))
