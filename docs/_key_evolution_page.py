"""Build docs/key-evolution.html: how the cipher keys in the targets change, from the Arabic casebook of c. 1330–61 to 1950.

Called from _build_site.py before the pages are processed (like archives.html), so it gets the nav and footer; or
  python docs/_key_evolution_page.py           writes the page (and pg-key-evolution.css)
  python docs/_key_evolution_page.py --table   prints the per-period numbers only

Every number on the page is counted here from targets/*/profile.json (the `system` block and the documents' years and
countries) and docs/keys.json (the key web: targets that share one key are counted as one cipher system). Nothing is
typed in. The Arabic alphabets come from _key_evolution_arabic.py (Penn LJS 51's reviewed sign list); they are drawn on the
first chart and counted apart, because 206 alphabets from one book are not comparable with one key per target. A field that is "unknown" in a profile is left out of that measure, and each measure shows how many systems
it rests on. The page's rules are STYLE below, written to pg-key-evolution.css.
"""
import collections, html, json, math, pathlib, re, statistics, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _key_evolution_arabic as KA
import _key_evolution_style as KS

HERE = pathlib.Path(__file__).resolve().parent.parent
# --root DIR counts from another checkout (a worktree at origin/main), so a stale working tree does not date the numbers
ROOT = pathlib.Path(sys.argv[sys.argv.index('--root') + 1]).resolve() if '--root' in sys.argv else HERE
OUT = HERE / 'docs' / 'key-evolution.html'
CSS = HERE / 'docs' / 'pg-key-evolution.css'
C = collections.Counter
E = html.escape
START, END, STEP = 1400, 1950, 50
WIDE0 = 1300         # the first chart and the size chart start here; the half-century shares start at START
BOOK = {'ljs51', 'ljs51corpus', 'ljs51f48r', 'qaysarani1350'}      # targets inside Penn LJS 51: drawn cipher by cipher instead
UNDATED = {'arabe1966'}     # its year is the manuscript's; the line itself is undated and may not be a text (its NOTES)
BINS = list(range(START, END, STEP))
MIN_N = 5            # a share resting on fewer known systems is drawn hollow and greyed in the table

FAMILIES = [('mono', 'Simple alphabet', 'one sign for each letter'),
            ('homo', 'Alphabet with spare signs', 'several signs for a letter, or signs for syllables; no word list (homophonic)'),
            ('nomen', 'Alphabet plus word list', 'an alphabet, and extra signs for names and common words (a nomenclator)'),
            ('code', 'Code', 'a number or group for each word or phrase'),
            ('poly', 'Shifting or shuffling', 'the key changes as you write, or the letters are reordered or taken in groups')]
SIGNS = [('symbols', 'Invented signs', 'symbols, alone or with letters'),
         ('mixed', 'Numbers mixed with signs', 'numbers mixed with letters or symbols'),
         ('digits', 'Numbers only', 'numbers only'),
         ('letters', 'Letters', 'letters only')]
POWERS = [('France', ('France',)), ('Spain', ('Spain',)), ('England and Britain', ('England', 'Great Britain', 'United Kingdom')),
          ('Italian states', ('Italy', 'Milan', 'Florence', 'Siena', 'Mantua', 'Ferrara', 'Naples', 'Venice', 'Savoy', 'Genoa',
                              'Urbino', 'Modena', 'Lucca', 'Parma', 'Tuscany', 'Duchy of Milan', 'Kingdom of the Two Sicilies')),
          ('Papacy', ('Papal', 'Papacy', 'Vatican')),
          ('German lands and the Empire', ('Germany', 'Holy Roman Empire', 'Austria', 'Prussia', 'Saxony', 'Bavaria', 'Hesse',
                                           'Brandenburg', 'Palatinate')),
          ('Netherlands', ('Dutch Republic', 'Netherlands', 'The Netherlands', 'United Provinces', 'Batavian Republic', 'Kingdom of Holland')),
          ('United States', ('United States', 'Confederate States'))]


def d(x):
    return x if isinstance(x, dict) else {}


def family(s):
    t = set(s.get('types') or [])
    if 'not a cipher' in t:
        return None
    if t & {'polyalphabetic', 'transposition', 'polygraphic'}:
        return 'poly'
    if 'nomenclator' in t or (d(s.get('nomenclator')).get('present') is True and 'code' not in t):
        return 'nomen'
    if 'code' in t:
        return 'code'
    if t & {'homophonic', 'polyphonic', 'syllabic'}:
        return 'homo'
    if 'monoalphabetic' in t:
        return 'mono'
    return 'undet'


def signs(s):
    k = s.get('symbol_kind')
    return {'symbols': 'symbols', 'letters and symbols': 'symbols', 'letters': 'letters', 'digits': 'digits',
            'digits and symbols': 'mixed', 'digits and letters': 'mixed'}.get(k)


def flag(v):
    return v if isinstance(v, bool) else None


OUT_FAM = [('o-key', 'Key worked out', 'rebuilt by the solver, from the cipher alone or from matching plain text'),
           ('o-ext', 'Key or answer already existed', 'a surviving key, or an old decipherment'),
           ('o-no', 'Not solved', 'no key and no reading')]


def how(m):
    if m.startswith('key recovered'):
        return 'o-key'
    if m.startswith('read '):
        return 'o-ext'
    return 'o-no' if m == 'not solved' else None


PAGE_FILES = {f.name for f in (ROOT / 'docs').glob('*.html')}     # exact case: Pages is case-sensitive, Windows is not
SKIPPED = []          # profiles typed "not a cipher": not counted


def load():
    """One row per cipher system: the targets joined by a shared key in the key web count once (the earliest)."""
    web = json.loads((ROOT / 'docs' / 'keys.json').read_text(encoding='utf-8'))
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for l in web['links']:
        if l.get('how') in ('read unchanged', 'rebuilt from', 'partial'):
            parent[find('t:' + l['target'])] = find(l['key'])
    del SKIPPED[:]
    groups, n_targets = collections.defaultdict(list), 0
    for f in sorted((ROOT / 'targets').glob('*/profile.json')):
        try:
            p = json.loads(f.read_text(encoding='utf-8'))
        except ValueError:
            continue
        s = p.get('system') or {}
        fam = family(s)
        if fam is None:
            SKIPPED.append(p['target'])
            continue
        n_targets += 1
        years = [x['year'] for x in p['documents'] if isinstance(x.get('year'), int)]
        country = C(x.get('country') for x in p['documents']).most_common(1)[0][0]
        nom = d(s.get('nomenclator'))
        t = set(s.get('types') or [])
        syl = None if fam == 'undet' else ('syllabic' in t or 'syllables' in (nom.get('kinds') or []))
        order = s.get('key_order')
        wd = s.get('word_division')
        groups[find('t:' + p['target'])].append(dict(
            target=p['target'], title=p.get('title', ''), year=min(years) if years else None, country=country, fam=fam,
            signs=signs(s), summary=s.get('summary') if isinstance(s.get('summary'), str) else '',
            size=s['distinct_symbols'] if isinstance(s.get('distinct_symbols'), int) else None,
            entries=nom['entries'] if isinstance(nom.get('entries'), int) else None,
            homophones=flag(d(s.get('homophones')).get('used')), nulls=flag(d(s.get('nulls')).get('present')),
            marks=flag(d(s.get('diacritics')).get('used')), syllables=syl,
            disordered={'random': True, 'alphabetical': False, 'partly alphabetical': False}.get(order),
            wordbreaks={'kept': True, 'partial': True, 'none': False, 'separator symbol': False}.get(wd),
            wordend={'kept': True, 'partial': True, 'separator symbol': True, 'none': False}.get(wd),
            method=d(p.get('outcome')).get('method', ''), page=p['target'] + '.html' in PAGE_FILES))
    rows = []
    for g in groups.values():
        g.sort(key=lambda r: (r['year'] is None, r['year'] or 0, r['target']))
        rows.append(g[0])
    return rows, n_targets


FEATURES = [('homophones', 'Spare signs', 'more than one sign for a letter (homophones)'),
            ('nulls', 'Dummy signs', 'signs that mean nothing (nulls)'),
            ('syllables', 'Syllable signs', 'one sign for a syllable such as “ba”; at least this many'),
            ('marks', 'Dots and strokes', 'small marks that change what a sign means'),
            ('disordered', 'Scrambled key', 'the numbers do not run in alphabetical order'),
            ('wordbreaks', 'Word gaps left in', 'you can still see where words end')]


def tabulate(rows):
    T = {}
    for b in BINS:
        rs = [r for r in rows if r['year'] is not None and b <= r['year'] < b + STEP]
        det = [r for r in rs if r['fam'] != 'undet']
        row = dict(n=len(rs), det=len(det), fam=C(r['fam'] for r in det), signs=C(r['signs'] for r in rs if r['signs']))
        row['signs_n'] = sum(row['signs'].values())
        row['how'] = C(how(r['method']) for r in rs if how(r['method']))
        row['how_n'] = sum(row['how'].values())
        for k, _, _ in FEATURES:
            known = [r[k] for r in rs if r[k] is not None]
            row[k] = (sum(known), len(known))
        known = [r['wordend'] for r in rs if r['wordend'] is not None]
        row['wordend'] = (sum(known), len(known))
        for k in ('size', 'entries'):
            v = sorted(r[k] for r in rs if r[k])
            row[k] = (v[len(v) // 4], statistics.median(v), v[min(len(v) - 1, (3 * len(v)) // 4)], len(v)) if v else None
        T[b] = row
    return T


def pct(a, n):
    return round(100 * a / n) if n else None


def label(b):
    return f'{b}–{str(b + STEP - 1)[2:]}'


# ---- charts: inline SVG on the site's .vchart classes (style.css; slots s1 to s5 are the validated series colours) ----
W, PL, PR = 760, 44, 10
BW = (W - PL - PR) / len(BINS)
SIGN_ORDER = ['symbols', 'mixed', 'digits', 'letters', None]
SIGN_CLASS = {'symbols': 'k-sym', 'mixed': 'k-mix', 'digits': 'k-dig', 'letters': 'k-let', None: 'k-unk'}
SIGN_NAME = {k: nm for k, nm, _ in SIGNS}
FAM_NAME = {k: nm for k, nm, _ in FAMILIES}
UNIT, TILE = 5, 5.2                      # the dot timelines: one tile per system, in columns of UNIT years
UX0, UX1 = 8, W - 8
USTEP = (UX1 - UX0) / ((END - START) / UNIT)


def tip(text):
    return f' data-tip="{E(text, quote=True)}"'


def power_of(r):
    for name, keys in POWERS:
        if isinstance(r['country'], str) and r['country'].startswith(keys):
            return name
    return 'Elsewhere'


def xmid(i):
    return PL + BW * (i + .5)


def unit_tip(r):
    bits = [FAM_NAME.get(r['fam'], 'kind not determined'), SIGN_NAME.get(r['signs'], 'signs not recorded').lower()]
    return f'{r["year"]} · {short(r)}\n{bits[0]}, {bits[1]}'


def short(r, n=64):
    t = r['title'] or r['target']
    for sep in (': ', '; '):
        if sep in t and len(t.split(sep)[0]) > 18:
            t = t.split(sep)[0]
    if len(t.split(' (')[0]) > 30:
        t = t.split(' (')[0]
    return t if len(t) <= n else t[:n - 1].rsplit(' ', 1)[0] + '\u2026'


def num(v):
    """A median, rounded the same way in the text, the charts and the table."""
    return f'{v:,.0f}'


def columns(rs):
    """Systems grouped into UNIT-year columns, each sorted by sign kind so the colours band."""
    cols = collections.defaultdict(list)
    for r in rs:
        cols[(r['year'] - START) // UNIT].append(r)
    for c in cols.values():
        c.sort(key=lambda r: (SIGN_ORDER.index(r['signs']), r['year'], r['target']))
    return cols


def century_axis(y0, y1, ylab):
    out = []
    for c in range(START, END + 1, 100):
        x = UX0 + (c - START) / UNIT * USTEP
        out.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="{y0}" y2="{y1}"/>'
                   f'<text x="{x + 4:.1f}" y="{ylab}">{c}</text>')
    return ''.join(out)


def tile(r, x, y):
    return (f'<rect class="u {SIGN_CLASS[r["signs"]]}" x="{x:.1f}" y="{y:.1f}" width="{TILE}" height="{TILE}" rx="1.4"'
            f'{tip(unit_tip(r))}/>')


def hero_strip(dated, A):
    """Every system one square (a link to its page when it has one), and the Arabic book's ciphers as one block at 1330-61."""
    X0, X1, VW = 10, 1230, 1240
    n_col = (END - WIDE0) // UNIT
    st = (X1 - X0) / n_col
    tl = st - 1.4
    cols = collections.defaultdict(list)
    for r in dated:
        cols[(r['year'] - WIDE0) // UNIT].append(r)
    bc0, bc1 = (Y0A - WIDE0) // UNIT, (Y1A - WIDE0) // UNIT
    nb = bc1 - bc0
    tall_b = -(-len(A.ciphers) // nb)
    tall = max([len(c) for c in cols.values()] + [tall_b])
    top, base = 40, 40 + tall * st
    out = [f'<svg class="vchart kunits khero-svg" viewBox="0 0 {VW} {base + 30:.0f}" role="img" aria-label="Every cipher system counted, one square each, placed at its year and coloured by what its ciphertext is written in. A block at 1330 to 1361 holds the {len(A.ciphers)} ciphers of one Arabic book.">']
    for c in range(WIDE0, END + 1, 100):
        x = X0 + (c - WIDE0) / UNIT * st
        out.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="18" y2="{base:.1f}"/><text x="{x + 5:.1f}" y="{base + 20:.1f}">{c}</text>')
    out.append(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{base + 1:.1f}" y2="{base + 1:.1f}"/>')

    def sq(col, j, cls, attrs):
        return (f'<rect class="u {cls}" data-c="{col}" data-j="{j}" x="{X0 + col * st + .7:.1f}" y="{base - (j + 1) * st + .7:.1f}" width="{tl:.1f}" height="{tl:.1f}" rx="1.6"{attrs}/>')
    out.append('<g class="book">')
    for i, c in enumerate(A.ciphers):
        kind = 'k-sym'
        href = f' data-href="{c["page"]}"' if c['exists'] else ''
        tx = 'the tree script' if c['id'] == '63v.trees' else f'{c["size"]} different signs, {c["n"]} in all'
        tx = f'c. 1330\u201361 \u00b7 Arabic casebook, cipher {c["id"]}\n' + tx
        out.append(sq(bc0 + i % nb, i // nb, f'{kind} f-arab o-arab', f' data-p="book"{href}{tip(tx)}'))
    out.append('</g>')
    bx0, bx1, by = X0 + bc0 * st, X0 + bc1 * st, base - tall_b * st
    out.append(f'<path class="bkt" d="M{bx0:.1f} {by - 5:.1f}V{by - 11:.1f}H{bx1:.1f}V{by - 5:.1f}"/>'
               f'<text class="bkt-t" x="{bx1 + 9:.1f}" y="{by + 4:.1f}">One Arabic book</text>'
               f'<text class="bkt-s" x="{bx1 + 9:.1f}" y="{by + 20:.1f}">{len(A.ciphers)} ciphers, c. {Y0A}\u2013{Y1A % 100}</text>')
    for i, c in sorted(cols.items()):
        c.sort(key=lambda r: (SIGN_ORDER.index(r['signs']), r['year'], r['target']))
        for j, r in enumerate(c):
            href = f' data-href="{E(r["target"])}.html"' if r['page'] else ''
            pw = next((str(k) for k, (nm, _) in enumerate(POWERS) if nm == r['power']), 'x')
            out.append(sq(i, j, f'{SIGN_CLASS[r["signs"]]} f-{r["fam"]} {how(r["method"]) or "o-unk"}', f' data-p="{pw}"{href}{tip(unit_tip(r))}'))
    out.append('</svg>')
    return ''.join(out)


def ranges(dated):
    """Where the middle half of each kind of sign falls: one bar per kind."""
    out, VW, X = [], 1240, lambda y: 10 + (y - WIDE0) / (END - WIDE0) * 1220
    H = 0
    for k, nm, _ in SIGNS:
        ys = sorted(r['year'] for r in dated if r['signs'] == k)
        if len(ys) < 8:
            continue
        q1, md, q3 = ys[len(ys) // 4], ys[len(ys) // 2], ys[(3 * len(ys)) // 4]
        y = 14 + H * 24
        right = X(q3) < VW * .7
        out.append(f'<g{tip(f"{nm}: half of these {len(ys)} systems fall between {q1} and {q3}, with the midpoint at {md}")}><rect class="hit" x="10" y="{y - 11}" width="1220" height="22"/>'
                   f'<rect class="kq {SIGN_CLASS[k]}" x="{X(q1):.1f}" y="{y - 2}" width="{max(X(q3) - X(q1), 4):.1f}" height="4" rx="2"/><circle class="kq {SIGN_CLASS[k]}" cx="{X(md):.1f}" cy="{y}" r="5"/>'
                   f'<text class="kqt" x="{X(q3) + 12 if right else X(q1) - 12:.1f}" y="{y + 4}" text-anchor="{"start" if right else "end"}">{E(nm)} <tspan class="kqy">{q1}\u2013{q3}</tspan></text></g>')
        H += 1
    return f'<svg class="vchart kunits kranges" viewBox="0 0 {VW} {H * 24 + 6}" role="img" aria-label="The years between which half of each kind of sign falls">{"".join(out)}</svg>'


def legends():
    """Three legends, one shown at a time by the Colour by buttons."""
    li = lambda cls, nm: f'<li class="kf" data-k="{cls}" role="button" tabindex="0" aria-pressed="false"><i class="sw {cls}"></i><b>{E(nm)}</b></li>'
    L = {'k': [(SIGN_CLASS[k], nm) for k, nm, _ in SIGNS] + [('k-unk', 'Not recorded')],
         'f': [('f-' + k, nm) for k, nm, _ in FAMILIES] + [('f-undet', 'Kind not known'), ('f-arab', 'The Arabic book')],
         'o': [(k, nm) for k, nm, _ in OUT_FAM] + [('o-unk', 'Does not apply'), ('o-arab', 'The Arabic book')]}
    return ''.join(f'<ul class="klegend" data-leg="{m}"{"" if m == "k" else " hidden"}>' + ''.join(li(*x) for x in v) + '</ul>' for m, v in L.items())


def controls():
    b = lambda m, nm, on: f'<button type="button" data-mode="{m}" aria-pressed="{"true" if on else "false"}">{nm}</button>'
    opts = ''.join(f'<option value="{i}">{E(nm)}</option>' for i, (nm, _) in enumerate(POWERS))
    return (f'<div class="kctl"><div class="kseg" role="group" aria-label="Colour the squares by"><span>Colour by</span>{b("k", "What it is written in", 1)}{b("f", "Kind of key", 0)}{b("o", "How it was solved", 0)}</div>'
            f'<label>Show <select><option value="">everyone</option><option value="book">the Arabic book</option>{opts}<option value="x">elsewhere</option></select></label></div>')


Y0A, Y1A = KA.Y0, KA.Y1


def sign_legend(extra='', unknown=True):
    return ('<ul class="klegend">' + ''.join(f'<li class="kf" data-k="{SIGN_CLASS[k]}" role="button" tabindex="0"><i class="sw {SIGN_CLASS[k]}"></i><b>{E(nm)}</b></li>' for k, nm, _ in SIGNS)
            + ('<li class="kf" data-k="k-unk" role="button" tabindex="0"><i class="sw k-unk"></i><b>Not recorded</b></li>' if unknown else '') + extra + '</ul>')


def lanes(dated):
    names = [n for n, _ in POWERS] + ['Elsewhere']
    by = collections.defaultdict(list)
    for r in dated:
        by[r['power']].append(r)
    y, out = 18, []
    for name in names:
        rs = by.get(name)
        if not rs:
            continue
        cols = columns(rs)
        tall = max(len(c) for c in cols.values())
        h = max(tall * USTEP + 10, 26)
        ys = sorted(r['year'] for r in rs)
        out.append(f'<rect class="lane" x="0" y="{y:.1f}" width="{W}" height="{h + 20:.1f}" rx="8"/>'
                   f'<text class="lname" x="{UX0 + 4}" y="{y + 14:.1f}">{E(name)}</text>'
                   f'<text class="lmeta" x="{UX1 - 4}" y="{y + 14:.1f}" text-anchor="end">{len(rs)} systems · {ys[0]}–{ys[-1]}</text>')
        mid = y + 20 + h / 2
        for i, c in sorted(cols.items()):
            for j, r in enumerate(c):
                out.append(tile(r, UX0 + i * USTEP + (USTEP - TILE) / 2, mid + (j - len(c) / 2) * USTEP + (USTEP - TILE) / 2))
        y += h + 20 + 8
    H = y + 18
    grid = century_axis(4, y - 4, f'{y + 12:.0f}')
    return (f'<svg class="vchart kunits klanes" viewBox="0 0 {W} {H:.0f}" role="img" aria-label="The cipher systems of each power, one square each, by year, coloured by what the ciphertext is written in">'
            + ''.join(o for o in out if o.startswith('<rect class="lane"')) + grid + ''.join(o for o in out if not o.startswith('<rect class="lane"')) + '</svg>')


def stacked(T, cats, field, nfield, name, classes=None):
    H, top, base = 300, 12, 258
    out = [f'<svg class="vchart kstack" viewBox="0 0 {W} {H}" role="img" aria-label="{E(name)}">']
    for g in (0, 25, 50, 75, 100):
        y = base - (base - top) * g / 100
        out.append(f'<line class="{"axis" if g == 0 else "grid"}" x1="{PL}" x2="{W - PR}" y1="{y:.1f}" y2="{y:.1f}"/>'
                   f'<text x="{PL - 8}" y="{y + 4:.1f}" text-anchor="end">{g}%</text>')
    for i, b in enumerate(BINS):
        n = T[b][nfield]
        x, w = PL + BW * i + 6, BW - 12
        out.append(f'<text x="{xmid(i):.1f}" y="{base + 18}" text-anchor="middle" class="lab">{label(b)}</text>'
                   f'<text x="{xmid(i):.1f}" y="{base + 33}" text-anchor="middle" class="nn">{n} systems</text>')
        if not n:
            continue
        y, col = base, []
        for j, (k, nm, _) in enumerate(cats):
            v = T[b][field][k]
            if not v:
                continue
            h = (base - top) * v / n
            cls = classes[k] if classes else f's{j + 1}'
            col.append(f'<rect class="seg {cls}" x="{x:.1f}" y="{y - h + 1:.1f}" width="{w:.1f}" height="{max(h - 2, 1.5):.1f}" rx="3"'
                       f'{tip(f"{label(b)} · {nm}\n{v} of {n} systems ({pct(v, n)}%)")}/>'
                       + (f'<text class="segv" x="{xmid(i):.1f}" y="{y - h / 2 + 4:.1f}" text-anchor="middle">{pct(v, n)}%</text>' if v / n >= .14 else ''))
            y -= h
        out.append(f'<g class="col{" thin" if n < 25 else ""}">{"".join(col)}</g>')
    out.append('</svg>')
    legend = ''.join(f'<li class="kf" data-k="{classes[k] if classes else f"s{j + 1}"}" role="button" tabindex="0"><i class="sw {classes[k] if classes else f"s{j + 1}"}"></i><b>{E(nm)}</b>{"" if classes is SIGN_CLASS else f" <span>{E(gloss)}</span>"}</li>'
                     for j, (k, nm, gloss) in enumerate(cats))
    return f'<ul class="klegend{"" if classes is SIGN_CLASS else " wide"}">{legend}</ul><div class="vfig">{"".join(out)}</div>'


def rows_chart(T, cats, field, nfield, unit):
    vw, top, full = 572, 18, 112            # full = height of a 100% bar; every row uses it, rows are only as tall as their peak
    bw = vw / len(BINS)
    rows = []
    for k, nm, gloss in cats:
        vals = [(T[b][field][k], T[b][nfield]) for b in BINS]
        shares = [a / n if n else 0 for a, n in vals]
        peak = max(range(len(BINS)), key=lambda i: shares[i])
        vh = top + max(round(full * shares[peak]), 10) + 1
        s = [f'<svg class="vchart krowsvg" viewBox="0 0 {vw} {vh}" role="img" aria-label="{E(nm)}: share by half-century">',
             f'<line class="axis" x1="0" x2="{vw}" y1="{vh - .5}" y2="{vh - .5}"/>']
        for i, b in enumerate(BINS):
            a, n = vals[i]
            h = max(full * shares[i], 1.2 if a else 0)
            x = i * bw + 5
            s.append(f'<rect class="hit" x="{i * bw:.1f}" y="0" width="{bw:.1f}" height="{vh}"{tip(f"{label(b)} \u00b7 {nm}\n{a} of {n} {unit} ({pct(a, n) or 0}%)")}/>')
            if a:
                s.append(f'<rect class="rb{" pk" if i == peak else ""}{" thin" if n < 25 else ""}" x="{x:.1f}" y="{vh - h:.1f}" width="{bw - 10:.1f}" height="{h:.1f}" rx="2.5" pointer-events="none"/>')
            if i == peak or (a and i in (0, len(BINS) - 1)):
                s.append(f'<text class="rv{" pk" if i == peak else ""}" x="{i * bw + bw / 2:.1f}" y="{vh - h - 4:.1f}" text-anchor="middle">{pct(a, n)}%</text>')
        s.append('</svg>')
        rows.append(f'<div class="krow"><div class="kl"><b>{E(nm)}</b><span>{E(gloss)}</span></div>{"".join(s)}</div>')
    ax = [f'<svg class="vchart krowsvg" viewBox="0 0 {vw} 30" aria-hidden="true">']
    for i, b in enumerate(BINS):
        ax.append(f'<text class="lab" x="{i * bw + bw / 2:.1f}" y="12" text-anchor="middle">{b}</text>'
                  f'<text class="nn" x="{i * bw + bw / 2:.1f}" y="25" text-anchor="middle">{T[b][nfield]}</text>')
    ax.append('</svg>')
    rows.append(f'<div class="krow kaxis"><div class="kl"><span>half-century from<br>{unit} counted</span></div>{"".join(ax)}</div>')
    return '<div class="krows">' + ''.join(rows) + '</div>'


def multiples(T):
    pw, ph, ml, mt = 250, 132, 8, 14
    panels = []
    for k, nm, gloss in FEATURES:
        x0, x1, y0, y1 = ml, pw - 34, ph - 22, mt
        s = [f'<svg class="vchart" viewBox="0 0 {pw} {ph}" role="img" aria-label="{E(nm)}: share of systems by half-century">']
        for g in (0, 50, 100):
            y = y0 - (y0 - y1) * g / 100
            s.append(f'<line class="{"axis" if g == 0 else "grid"}" x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}"/>')
        pts = []
        for i, b in enumerate(BINS):
            a, n = T[b][k]
            if n:
                pts.append((x0 + (x1 - x0) * (i + .5) / len(BINS), y0 - (y0 - y1) * a / n, b, a, n))
        solid = [p for p in pts if p[4] >= MIN_N]
        if len(solid) > 1:
            line = ' L'.join(f'{x:.1f} {y:.1f}' for x, y, *_ in solid)
            s.append(f'<path class="karea" d="M{solid[0][0]:.1f} {y0} L{line} L{solid[-1][0]:.1f} {y0} Z"/><path class="line s1" d="M{line}"/>')
        for x, y, b, a, n in pts:
            s.append(f'<g class="pt"><circle class="hit" cx="{x:.1f}" cy="{y:.1f}" r="10"{tip(f"{label(b)} · {nm}\n{a} of {n} systems where it is recorded ({pct(a, n)}%)")}/>'
                     f'<circle class="s1{"" if n >= MIN_N else " hollow"}" cx="{x:.1f}" cy="{y:.1f}" r="3.2"/></g>')
        if solid:
            x, y, b, a, n = solid[-1]
            s.append(f'<text class="endv" x="{x + 8:.1f}" y="{y + 4:.1f}">{pct(a, n)}%</text>')
        for i in (0, 4, 8):
            s.append(f'<text x="{x0 + (x1 - x0) * (i + .5) / len(BINS):.1f}" y="{ph - 6}" text-anchor="middle">{BINS[i]}</text>')
        s.append('</svg>')
        peak = max(solid, key=lambda p: p[3] / p[4]) if solid else None
        head = (f'<b class="big">{pct(peak[3], peak[4])}%</b><span>at its height, {label(peak[2])}</span>' if peak else '')
        known, total = sum(T[b][k][1] for b in BINS), sum(T[b]['n'] for b in BINS)
        if peak:
            s.insert(-1, f'<circle class="pkdot" cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="4.6" pointer-events="none"/>')
        panels.append(f'<figure class="kpanel"><h3>{E(nm)}</h3><p class="gloss">{E(gloss)}</p><p class="peak">{head}</p>{"".join(s)}'
                      f'<p class="kn"><i style="--w:{pct(known, total)}%"></i>recorded for {known} of {total} systems</p></figure>')
    return '<div class="kgrid">' + ''.join(panels) + '</div>'


def sizes(T, dated, A):
    """Every system whose size is known: one dot, with the median of each half-century; the Arabic ciphers at 1330-61."""
    VW, H, l, top, base = 1240, 430, 52, 16, 384
    lo, hi = math.log10(5), math.log10(5000)
    Y = lambda v: base - (base - top) * (math.log10(min(max(v, 5), 5000)) - lo) / (hi - lo)
    X = lambda y: l + (VW - l - 14) * (y - WIDE0) / (END - WIDE0)
    out = [f'<svg class="vchart ksize" viewBox="0 0 {VW} {H}" role="img" aria-label="Different signs or groups in each key, one dot per system, with the middle value of each half-century">',
           f'<rect class="dim" x="{X(1850):.1f}" y="{top}" width="{X(END) - X(1850):.1f}" height="{base - top}" rx="6"/>']
    for g in (10, 30, 100, 300, 1000, 3000):
        out.append(f'<line class="grid" x1="{l}" x2="{VW - 14}" y1="{Y(g):.1f}" y2="{Y(g):.1f}"/><text x="{l - 10}" y="{Y(g) + 4:.1f}" text-anchor="end">{g:,}</text>')
    out.append(f'<line class="axis" x1="{l}" x2="{VW - 14}" y1="{base}" y2="{base}"/>')
    for c in range(WIDE0, END + 1, 100):
        out.append(f'<text x="{X(c):.1f}" y="{base + 20}" text-anchor="{"middle"}">{c}</text>')
    n = len(A.ciphers)
    for i, c in enumerate(A.ciphers):
        href = f' data-href="{c["page"]}"' if c['exists'] else ''
        if c['id'] != '63v.trees':
            out.append(f'<circle class="d ar" cx="{X(Y0A + (Y1A - Y0A) * i / n):.1f}" cy="{Y(c["size"]):.1f}" r="3.2"{href}{tip(f"Arabic casebook, cipher {c["id"]}\n{c["size"]} different signs used")}/>')
    for r in dated:
        if r['size']:
            href = f' data-href="{E(r["target"])}.html"' if r['page'] else ''
            out.append(f'<circle class="d" cx="{X(r["year"] + .5):.1f}" cy="{Y(r["size"]):.1f}" r="3.2"{href}{tip(f"{r["year"]} \u00b7 {short(r)}\n{r["size"]:,} different signs or groups")}/>')
    q1, med, q3, mn, mx = A.size
    meds = [((Y0A, Y1A), q1, med, q3, n, True)]
    for b in BINS:
        if T[b]['size']:
            a, m, z, k = T[b]['size']
            meds.append(((b, b + STEP), a, m, z, k, b < 1850))
    for (a, z), lo_, m, hi_, k, solid in meds:
        out.append(f'<g class="pt"><line class="medl{"" if solid else " faint"}" x1="{X(a) + 3:.1f}" x2="{X(z) - 3:.1f}" y1="{Y(m):.1f}" y2="{Y(m):.1f}"{tip(f"{a}\u2013{z - 1 if z % 50 == 0 else z}: middle key has {m:,.0f} signs\nhalf of the {k} keys have {lo_:,} to {hi_:,}")}/>'
                   f'<text class="medv" x="{(X(a) + X(z)) / 2:.1f}" y="{Y(m) - 8:.1f}" text-anchor="middle">{m:,.0f}</text></g>')
    out.append(f'<text class="dimlab" x="{X(1850) + 10:.1f}" y="{top + 18}">after 1850 we often</text><text class="dimlab" x="{X(1850) + 10:.1f}" y="{top + 34}">count letters, not codes</text>'
               f'<text class="dimlab" x="{X(Y1A) + 8:.1f}" y="{Y(med) + 34:.1f}">the Arabic book</text></svg>')
    return f'<div class="vfig">{"".join(out)}</div>'


def versus(T, A):
    """The Arabic book beside the European systems of 1400-49: paired bars, each measure on its own scale."""
    e = T[1400]
    sys_n = len(A.typ)
    rows = [('Different signs', 'in the middle key', A.size[1], e['size'][1], 'n', f'{len(A.ciphers)} ciphers', f'{e["size"][3]} keys'),
            ('Word list', 'extra signs for names and words', 0, pct(e['fam']['nomen'], e['det']), '%', 'none in our readings', f'{e["fam"]["nomen"]} of {e["det"]}'),
            ('Spare signs', 'some letters have two or more signs', pct(A.spare, A.keyed), pct(*e['homophones']), '%', f'{A.spare} of {A.keyed}', f'{e["homophones"][0]} of {e["homophones"][1]}'),
            ('Word ends shown', 'by a gap or a dividing sign', pct(A.dividers, sys_n), pct(*e['wordend']), '%', f'at least {A.dividers} of {sys_n}; not noted for {sys_n - A.dividers}', f'{e["wordend"][0]} of {e["wordend"][1]}')]
    out = []
    for nm, gl, a, b, u, sa, sb in rows:
        hi = 100 if u == '%' else max(a, b)
        bar = lambda v, cls, sub: f'<div class="vb {cls}"><i style="--w:{100 * v / hi:.1f}%"></i><em>{num(v)}{"%" if u == "%" else ""}</em><small>{sub}</small></div>'
        out.append(f'<div class="vrow"><div class="vl"><b>{nm}</b><span>{gl}</span></div><div>{bar(a, "va", sa)}{bar(b, "ve", sb)}</div></div>')
    return ('<ul class="klegend"><li><i class="sw va"></i><b>Arabic book, c. 1330–61</b></li><li><i class="sw ve"></i><b>European systems, 1400–49</b></li></ul>'
            f'<div class="kversus">{"".join(out)}</div>')


def cell(a, n):
    if not n:
        return '<td class="na">–</td>'
    p = pct(a, n)
    return f'<td{" class=\"thin\"" if n < MIN_N else ""} style="--h:{p}"{tip(f"{a} of {n} systems")}>{p}%</td>'


def data_table(T):
    head = ('<tr><th>Period</th><th>Systems</th>' + ''.join(f'<th>{E(nm)}</th>' for _, nm, _ in FAMILIES) + '<th>Numbers only</th>'
            + ''.join(f'<th>{E(nm)}</th>' for _, nm, _ in FEATURES) + '<th>Key worked out</th><th>Already existed</th><th>Not solved</th><th>Middle size</th><th>Middle word list</th></tr>')
    body = []
    for b in BINS:
        r = T[b]
        body.append(f'<tr><th>{label(b)}</th><td>{r["n"]}</td>' + ''.join(cell(r['fam'][k], r['det']) for k, _, _ in FAMILIES)
                    + cell(r['signs']['digits'], r['signs_n']) + ''.join(cell(*r[k]) for k, _, _ in FEATURES) + ''.join(cell(r['how'][k], r['how_n']) for k, _, _ in OUT_FAM)
                    + (f'<td>{num(r["size"][1])}<small> /{r["size"][3]}</small></td>' if r['size'] else '<td class="na">–</td>')
                    + (f'<td>{num(r["entries"][1])}<small> /{r["entries"][3]}</small></td>' if r['entries'] else '<td class="na">–</td>') + '</tr>')
    return f'<div class="vfig"><table class="ktable heat"><thead>{head}</thead><tbody>{"".join(body)}</tbody></table></div>'


def powers_table(dated):
    out = []
    for name, _ in POWERS:
        rs = [r for r in dated if r['power'] == name]
        if not rs:
            continue
        ys = sorted(r['year'] for r in rs)
        dig = sorted((r['year'], r['target']) for r in rs if r['signs'] == 'digits')
        last_sym = sorted((r['year'], r['target']) for r in rs if r['signs'] == 'symbols' and r['fam'] != 'undet')
        code = sorted((r['year'], r['target']) for r in rs if r['fam'] == 'code')
        big = max((r for r in rs if r['size']), key=lambda r: r['size'], default=None)
        f = lambda v: f'{v[0]} <small>{E(v[1])}</small>' if v else '–'
        out.append(f'<tr><th>{E(name)}</th><td>{len(rs)}</td><td>{ys[0]}–{ys[-1]}</td><td>{f(dig[0] if dig else None)}</td>'
                   f'<td>{f(last_sym[-1] if last_sym else None)}</td><td>{f(code[0] if code else None)}</td>'
                   f'<td>{f"{big["size"]:,} <small>{E(big["target"])}, {big["year"]}</small>" if big else "–"}</td></tr>')
    return ('<div class="vfig"><table class="ktable left"><thead><tr><th>Country</th><th>Systems</th><th>Years</th><th>First in numbers only</th>'
            '<th>Last in invented signs</th><th>First code</th><th>Largest key</th></tr></thead><tbody>' + ''.join(out) + '</tbody></table></div>')


def credit_of(r):
    """The credit the write-up gives the picture whose thumbnail is used, or None (then the card is not used)."""
    page = ROOT / 'docs' / (r['target'] + '.html')
    if not r.get('thumb') or not page.exists():
        return None
    base = re.sub(r'-480\.webp$', '', r['thumb'])
    m = re.search(r'<figure[^>]*data-credit="([^"]+)"[^>]*>\s*<img src="' + re.escape(base) + r'\.', page.read_text(encoding='utf-8'))
    return m.group(1) if m else None


def era(dated, lo, hi, k=3):
    """An era block: what the counts say in one line, and up to k systems with a page (and a picture) on the site."""
    rs = [r for r in dated if lo <= r['year'] < hi]
    det = [r for r in rs if r['fam'] != 'undet']
    def tops(counter):
        best = counter.most_common(1)[0][1]
        return [k for k, v in counter.most_common() if v == best], best
    fams, fn = tops(C(r['fam'] for r in det))
    sgs, sn = tops(C(r['signs'] for r in rs if r['signs']))
    sn_all = sum(1 for r in rs if r['signs'])
    pws, tn = tops(C(r['power'] for r in rs if r['power'] != 'Elsewhere'))
    the = lambda t: t if t.startswith(('France', 'Spain', 'England')) else 'the ' + t
    name = ' and '.join(f'{tn} from {the(t)}' for t in pws)
    WORDS = {'nomen': ('nomenclator',), 'code': ('code',), 'homo': ('homophon',), 'mono': ('simple substitution', 'monoalphabetic', 'one sign'),
             'poly': ('transposition', 'polyalphabetic', 'vigen', 'columnar')}
    says = lambda r: any(w in r['summary'].lower() for w in WORDS[r['fam']]) and not (r['fam'] != 'code' and 'code' in r['summary'].lower()[:60] and r['fam'] == 'nomen')
    cand = sorted((r for r in rs if r['page'] and r['thumb'] and r['fam'] != 'undet' and 40 < len(r['summary']) < 300 and says(r) and credit_of(r)),
                  key=lambda r: (r['year'], r['target']))
    seen, pick = set(), []
    for r in cand:                                    # one per kind of system first, then spread across the years
        if r['fam'] not in seen and len(pick) < k:
            seen.add(r['fam'])
            pick.append(r)
    for r in cand[len(cand) // 2:] + cand:
        if len(pick) < k and r not in pick:
            pick.append(r)
    pick.sort(key=lambda r: r['year'])
    cards = ''.join(
        f'<a class="card hasthumb" href="{E(r["target"])}.html"><img class="thumb" src="thumbs/{E(r["thumb"])}" alt="" loading="lazy">'
        f'<div class="eyebrow"><span>{E(FAM_NAME[r["fam"]])}</span><span class="when">{r["year"]}</span></div>'
        f'<h3>{E(short(r, 58))}</h3><p>{E(r["summary"])}</p><span class="go">Write-up &rarr;</span></a>' for r in pick)
    return (f'<section class="kera"><h3 class="tier">{lo} to {hi - 1} <small>{E(name)}</small></h3>'
            f'<p class="eraline"><b>{len(rs)}</b> systems &middot; ' + ' and '.join(f'<b>{pct(fn, len(det))}%</b> {E(FAM_NAME[f].lower())}' for f in fams)
            + f' (of the {len(det)} whose kind is determined) &middot; ' + ' and '.join(f'<b>{pct(sn, sn_all)}%</b> in {E(SIGN_NAME[g].lower())}' for g in sgs)
            + f' (of {sn_all} recorded)</p>'
            f'<div class="cards">{cards}</div>'
            + '<p class="cap kcred">Images: ' + ' '.join(f'<b>{r["year"]}</b> {credit_of(r)}.' for r in pick) + '</p></section>')


STYLE = '''
.khero{max-width:var(--maxw);margin:0 auto;padding:0 1.2rem}
.khero figure{margin:0;text-align:left}
.kunits .u{stroke:none;transition:opacity .15s}
.kunits .u:hover{stroke:var(--head);stroke-width:1.4}
.vchart rect.seg.k-sym,.vchart rect.seg.k-mix,.vchart rect.seg.k-dig,.vchart rect.seg.k-let{stroke:none}
.klanes .lane{fill:var(--panel)}
.klanes .lname{fill:var(--head);font-size:12.5px;font-weight:600}.klanes .lmeta{fill:var(--muted);font-size:10.5px}
.klegend{list-style:none;padding:0;margin:.9rem 0 .2rem;display:flex;flex-wrap:wrap;gap:.4rem 1.3rem;font-size:.84rem;color:var(--muted);
 --s1:#3987e5;--s2:#d95926;--s3:#199e70;--s4:#c98500;--s5:#d55181}
:root[data-theme="light"] .klegend{--s1:#2a78d6;--s2:#eb6834;--s3:#1baf7a;--s4:#eda100;--s5:#e87ba4}
.klegend li{display:flex;align-items:baseline;gap:.45rem;margin:0}
.klegend b{color:var(--ink2);font-weight:500;white-space:nowrap}
.klegend.wide{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:.4rem 1.6rem}
.klegend.wide li{display:block;line-height:1.4;padding-left:1.15rem;text-indent:-1.15rem}
.klegend.wide .sw{display:inline-block;margin-right:.43rem;text-indent:0}
.klegend .sw{flex:none;width:.72rem;height:.72rem;border-radius:var(--r-xs);transform:translateY(1px)}
.klegend .sw.s1{background:var(--s1)}.klegend .sw.s2{background:var(--s2)}.klegend .sw.s3{background:var(--s3)}
.klegend .sw.s4{background:var(--s4)}.klegend .sw.s5{background:var(--s5)}
.kfinds{display:grid;grid-template-columns:repeat(auto-fit,minmax(205px,1fr));gap:1rem;margin:2.2rem 0 1rem}
.kfind{position:relative;background:var(--panel);border:1px solid var(--rule);border-radius:var(--radius);padding:1.15rem 1.2rem 1.2rem;overflow:hidden}
.kfind::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--gold)}
.kfind .n{font-family:var(--ui);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--gold)}
.kfind b{display:block;font-family:var(--display);font-weight:500;font-size:2.15rem;line-height:1.05;color:var(--head);margin:.45rem 0 .5rem;letter-spacing:-.01em;white-space:nowrap}
.kfind b i{font-style:normal;color:var(--muted);font-size:.7em;margin:0 .12em}
.kfind p{margin:0;font-size:.9rem;line-height:1.45;color:var(--ink2)}
.ksec{margin:3.6rem 0 0}
.ksec > h2{margin:0 0 .5rem}
.ksec > .lede{font-size:1.06rem;color:var(--ink2);max-width:68ch;margin:0 0 1.1rem}
.kfig{text-align:left;background:var(--panel);border:1px solid var(--rule);border-radius:var(--radius);padding:1.1rem 1.2rem 1rem;margin:1.2rem 0 .6rem}
.kfig > h4{margin:0;font-family:var(--ui);font-size:.74rem;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);font-weight:600}
.kfig .vfig{overflow-x:auto;margin:.7rem 0 0}
.kfig .vchart{width:100%;height:auto;display:block}
.kfig .vfig .vchart{min-width:600px}
.khero .kfig .vfig .vchart{min-width:0}
.kfig .cap,.ksec .cap,.khero .cap{font-size:.84rem;color:var(--muted);margin:.7rem 0 0;line-height:1.45}
.vchart rect.seg{stroke:none;transition:opacity .15s}
.kstack .col.thin{opacity:.78}
.kstack:hover .col{opacity:.5}.kstack .col:hover{opacity:1}
.vchart .nn{font-size:9.5px;fill:var(--muted)}
.kgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;margin:1.2rem 0 .6rem}
.kpanel{margin:0;text-align:left;background:var(--panel);border:1px solid var(--rule);border-radius:var(--radius);padding:1rem 1.1rem .7rem}
.kpanel h3{margin:0;font-size:1.08rem;color:var(--head)}
.kpanel .gloss{margin:.15rem 0 .5rem;font-size:.82rem;line-height:1.35;color:var(--muted);min-height:2.2em}
.kpanel .peak{margin:0 0 .2rem;display:flex;align-items:baseline;gap:.5rem;font-size:.8rem;color:var(--muted)}
.kpanel .big{font-family:var(--display);font-weight:500;font-size:1.7rem;line-height:1;color:var(--head)}
.kpanel .vchart{width:100%;height:auto;display:block}
.vchart .karea{fill:var(--s1);opacity:.13;stroke:none}
.vchart .endv{fill:var(--ink2);font-size:11px;font-family:var(--mono)}
.ksize .dim{fill:var(--muted);opacity:.09}.ksize .dimlab{fill:var(--muted);font-size:10.5px;font-style:italic}
.ksize .iqr{fill:var(--s1);opacity:.24;stroke:none}.ksize .pt:hover .iqr{opacity:.4}
.ksize .trend{opacity:.55;stroke-dasharray:1 5;stroke-linecap:round}
.ksize .medv{fill:var(--head);font-size:12px;font-family:var(--mono);font-weight:600}
.kera{margin:0 0 1.2rem}.kera .eraline{margin:-.3rem 0 0;color:var(--muted);font-size:.92rem}.kera .eraline b{color:var(--head);font-weight:600}
.kera .cards{grid-template-columns:repeat(auto-fit,minmax(250px,1fr));margin:1rem 0 0}
.kera .card h3{font-size:1.08rem;line-height:1.25}.kera .card p{font-size:.88rem}
.kera .card .thumb{aspect-ratio:16/8}
.ktable{font-size:.8rem;font-variant-numeric:tabular-nums;min-width:920px;margin:.4rem 0}
.ktable th,.ktable td{padding:.42rem .55rem;text-align:right;white-space:nowrap}
.ktable thead th{white-space:normal;vertical-align:bottom;line-height:1.25;font-size:.68rem;letter-spacing:.06em}
.ktable tbody th{text-align:left;background:none;color:var(--ink2);text-transform:none;letter-spacing:0;font-family:var(--mono);font-size:.78rem}
.ktable.left td,.ktable.left th{text-align:left}
.ktable small{color:var(--muted);font-size:.72rem}.ktable .thin,.ktable .na{color:var(--muted)}
.ktable.heat td[style]{background:color-mix(in srgb,var(--gold) calc(var(--h) * .34%),transparent)}
#ktip{position:fixed;z-index:80;pointer-events:none;max-width:300px;padding:.5rem .7rem;border-radius:var(--r-sm);background:var(--panel3);border:1px solid color-mix(in srgb,var(--gold) 45%,transparent);
 box-shadow:var(--shadow);color:var(--ink);font:400 .8rem/1.4 var(--ui);white-space:pre-line;opacity:0;transition:opacity .12s}
#ktip.on{opacity:1}#ktip::first-line{color:var(--head);font-weight:600}
.kfig .vchart,.kpanel .vchart{--s1:var(--ink2)}
.kunits .kq{stroke:var(--bg);stroke-width:1.2;opacity:1}.kunits rect.kq{stroke:none;opacity:.85}
.kunits .kqt{fill:var(--ink2);font-size:10.5px}.kunits .kqy{fill:var(--muted);font-family:var(--mono);font-size:9.5px}
.kunits .kqh{fill:var(--muted);font-size:8.5px;letter-spacing:.14em}
.kunits .hit{fill:transparent}.klegend li[hidden]{display:none}
.kfinds{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin:2.4rem 0 1.4rem;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.kfind{background:none;border:0;border-left:1px solid var(--rule);border-radius:0;padding:1.3rem 1.3rem 1.4rem}
.kfind:first-child{border-left:0;padding-left:0}.kfind::before{display:none}
.kfind b{font-size:2.5rem;margin:.5rem 0 .55rem}.kfind b i{color:var(--gold);font-size:.6em;margin:0 .18em;vertical-align:.12em}
.kfind p{font-size:.88rem;color:var(--muted)}
.ksec{margin:3.4rem 0 0;padding-top:2.4rem;border-top:1px solid var(--rule)}
.ksec > h2{font-size:1.85rem;line-height:1.15;gap:.9rem}
.ksec > h2 .num{font-family:var(--display);font-size:1rem;letter-spacing:.04em;color:var(--gold);opacity:.9}
.ksec > .lede{font-size:1.1rem;line-height:1.55;max-width:64ch}
.kfig{padding:1.3rem 1.4rem 1.1rem;background:linear-gradient(180deg,var(--panel),transparent 140%)}
.klegend .kf{cursor:pointer;padding:.16rem .6rem .16rem .5rem;margin:0 -.2rem;border-radius:var(--r-pill);border:1px solid transparent;transition:border-color .15s,opacity .15s,background .15s;user-select:none}
.klegend .kf:hover,.klegend .kf:focus-visible{border-color:var(--rule);outline:none;background:var(--panel)}
.klegend.wide .kf{border-radius:var(--radius);padding-left:1.6rem}
.kfig[data-only] .klegend .kf{opacity:.45}
.kfig[data-only] .klegend .kf.on{opacity:1;border-color:color-mix(in srgb,var(--gold) 55%,transparent);background:var(--panel)}
.kfig[data-only] .kstack:hover .col{opacity:1}
.krows{margin:1rem 0 0}
.krow{display:grid;grid-template-columns:minmax(150px,220px) 1fr;gap:0 1.4rem;align-items:end;padding:.55rem 0 0}
.krow + .krow{border-top:1px dashed var(--rule)}
.krow .kl{padding-bottom:.45rem}
.krow .kl b{display:block;color:var(--head);font-weight:600;font-size:.98rem;line-height:1.25}
.krow .kl span{display:block;color:var(--muted);font-size:.8rem;line-height:1.35;margin-top:.15rem}
.krow.kaxis{border-top:0;padding-top:.3rem;align-items:start}.krow.kaxis .kl{padding:0}.krow.kaxis .kl span{font-size:.72rem;margin:0}
.krowsvg{width:100%;height:auto;display:block;overflow:visible}
.krowsvg .rb{fill:var(--ink2);opacity:.62}.krowsvg .rb.thin{opacity:.36}.krowsvg .rb.pk{fill:var(--gold);opacity:1}
.krowsvg .rv{fill:var(--muted);font-size:10px;font-family:var(--mono)}.krowsvg .rv.pk{fill:var(--head);font-weight:600;font-size:11px}
.krowsvg .hit{fill:transparent}.krowsvg .hit:hover{fill:var(--panel2)}
.kpanel .pkdot{fill:var(--gold);stroke:var(--bg);stroke-width:1.5}
.kpanel .kn{margin:.5rem 0 0;padding-top:.55rem;border-top:1px solid var(--rule);font-size:.74rem;color:var(--muted);position:relative}
.kpanel .kn i{position:absolute;left:0;top:-1px;height:2px;width:var(--w);background:var(--gold);opacity:.8}
.kpanel .big{font-size:1.9rem}
.ksize .trend{stroke:var(--gold);opacity:.8}
.kera{margin:0 0 2rem}
.kera .kcred{font-size:.74rem;line-height:1.5}.kera .kcred b{color:var(--ink2);font-weight:600;font-family:var(--mono)}
@media (max-width:760px){.kfinds{grid-template-columns:1fr 1fr}.kfind{padding:1.1rem 1rem}.kfind:nth-child(odd){border-left:0;padding-left:0}.kfind:nth-child(n+3){border-top:1px solid var(--rule)}
 .krow{grid-template-columns:1fr;gap:.1rem}.krow .kl{padding-bottom:0}.krow.kaxis .kl{display:none}}
@media (max-width:640px){.khero .kfig .vfig .vchart{min-width:560px}.kfig{padding:1rem .9rem .9rem}.kfind b{font-size:1.8rem}}
'''

SCRIPT = '''<script>
(function(){var tip=document.createElement('div');tip.id='ktip';document.body.appendChild(tip);
function show(e){var el=e.target.closest&&e.target.closest('[data-tip]');if(!el){tip.classList.remove('on');return}
 tip.textContent=el.dataset.tip;tip.classList.add('on');var w=tip.offsetWidth,h=tip.offsetHeight,x=e.clientX+14,y=e.clientY+16;
 if(x+w>innerWidth-8)x=e.clientX-w-12;if(y+h>innerHeight-8)y=e.clientY-h-12;tip.style.left=Math.max(6,x)+'px';tip.style.top=Math.max(6,y)+'px'}
document.addEventListener('mousemove',show);document.addEventListener('click',show);
document.addEventListener('scroll',function(){tip.classList.remove('on')},{passive:true})})();
</script>'''


def build():
    rows, n_targets = load()
    thumbs = sorted(p.name for p in (ROOT / 'docs' / 'thumbs').glob('*-480.webp')) if (ROOT / 'docs' / 'thumbs').exists() else []
    for r in rows:
        mine = [t for t in thumbs if t.startswith(r['target'] + '_')]
        r['thumb'] = next((t for t in mine if 'key' in t or 'cipher' in t), mine[0] if mine else None)
        r['power'] = power_of(r)
    T = tabulate(rows)
    dated = [r for r in rows if r['year'] is not None and START <= r['year'] < END]
    out_of_range = sum(1 for r in rows if r['year'] is not None and not START <= r['year'] < END)
    undated = sum(1 for r in rows if r['year'] is None)
    undet = sum(1 for r in dated if r['fam'] == 'undet')
    web = json.loads((ROOT / 'docs' / 'keys.json').read_text(encoding='utf-8'))
    lean = [n for n, _ in C(r['power'] for r in dated if r['power'] != 'Elsewhere').most_common(3)]
    lean = [n if n.startswith(('France', 'Spain', 'England')) else 'the ' + n for n in lean]

    def share(b0, b1, field, key, nfield):        # pooled share over the bins b0..b1 (inclusive starts)
        bs = [b for b in BINS if b0 <= b <= b1]
        return pct(sum(T[b][field][key] for b in bs), sum(T[b][nfield] for b in bs))

    def feat(b0, b1, k):
        bs = [b for b in BINS if b0 <= b <= b1]
        return pct(sum(T[b][k][0] for b in bs), sum(T[b][k][1] for b in bs))

    def med(b):
        return f'{T[b]["size"][1]:,.0f}' if T[b]['size'] else '?'

    nom_all = share(1400, 1750, 'fam', 'nomen', 'det')
    nom_min = min(pct(T[b]['fam']['nomen'], T[b]['det']) for b in BINS if b < 1800)
    sym15, sym18 = share(1400, 1450, 'signs', 'symbols', 'signs_n'), share(1700, 1750, 'signs', 'symbols', 'signs_n')
    dig = [share(c, c + 50, 'signs', 'digits', 'signs_n') for c in (1400, 1500, 1600, 1700)]
    code_early, code_1800 = share(1400, 1700, 'fam', 'code', 'det'), pct(T[1800]['fam']['code'], T[1800]['det'])
    key_no = [share(a, z, 'how', 'o-no', 'how_n') for a, z in ((1400, 1650), (1700, 1900))]
    key_yes = [share(a, z, 'how', 'o-key', 'how_n') for a, z in ((1400, 1650), (1700, 1900))]
    A = KA.Arabic(ROOT / 'docs', ROOT)
    early = [r for r in rows if r['year'] is not None and WIDE0 <= r['year'] < START and r['target'] not in BOOK | UNDATED]
    strip = early + dated
    heat, heat_top = A.heat()
    scat, scat_out = A.scatter()
    n_top = sum(A.top.values())
    alif = A.top['ا']
    g1 = A.shapes[0]
    g1_l = sum(1 for l, _ in g1['letters'] if l in KA.NAMES)
    n_big3 = sum(1 for g in A.shapes if g['ciphers'] >= 3)
    left_out = f' {scat_out} longer ciphers are left out.' if scat_out > 1 else ' One longer cipher is left out.' if scat_out else ''
    arrow = '<i>&rarr;</i>'
    penn = 'University of Pennsylvania, Kislak Center, LJS 51, via OPenn'

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>How cipher keys changed, 1330 to 1949</title>
<meta name="description" content="Six centuries of secret keys in charts: {len(A.ciphers)} ciphers from one Arabic book of about 1330 to 1361, and {len(dated)} cipher systems from {START} to {END - 1}. What they were written in, how big they grew, and how they were solved.">
<link rel="stylesheet" href="style.css">
</head>
<body id="top" class="pg-key-evolution">
<!-- site:nav -->
<section class="hero">
  <p class="kicker">Six centuries of keys</p>
  <h1>How cipher keys changed</h1>
  <p class="sub">A key is the list that says what each secret sign means. Here are {len(dated):,} cipher systems from {START} to {END - 1}, plus {len(A.ciphers)} ciphers from one Arabic book that is older than all of them.</p>
</section>
<div class="khero">
<figure class="kfig kmain" data-mode="k">
<div class="khead"><h4>Every square is one cipher system</h4>{controls()}</div>
{legends()}
<div class="vfig">{hero_strip(strip, A)}</div>
<div class="vfig krwrap"><p class="kqh">When each was most common: the bar covers the middle half of the squares</p>{ranges(dated)}</div>
<p class="cap">Click a square to open its write-up. Click a colour to pick it out. A tall column means we worked on many ciphers from those years, not that more were written. The Arabic block covers the years the book is dated to; its ciphers have no dates of their own.</p>
</figure>
</div>
<main>
<div class="kfinds">
<a class="kfind" href="#arabic"><span class="n">A new alphabet for most ciphers</span><b>{A.n_signs:,}</b><p>signs in the alphabets of one Arabic book. Most ciphers have an alphabet of their own.</p></a>
<a class="kfind" href="#families"><span class="n">Word lists rule</span><b>{nom_all}%</b><p>of systems from 1400 to 1799 add a list of names and words to an alphabet.</p></a>
<a class="kfind" href="#signs"><span class="n">Signs become numbers</span><b>{sym15}%{arrow}{sym18}%</b><p>written in invented signs, the 1400s against the 1700s.</p></a>
<a class="kfind" href="#size"><span class="n">Keys grow until 1800</span><b>{med(1400)}{arrow}{med(1750)}</b><p>signs in a middle-sized key, 1400&ndash;49 ({T[1400]['size'][3]} keys) against 1750&ndash;99 ({T[1750]['size'][3]}).</p></a>
</div>
<nav class="toc"><span>On this page</span><a href="#arabic">The Arabic book</a><a href="#versus">Arabic and European</a><a href="#families">Kinds</a><a href="#signs">Signs</a><a href="#powers">Countries</a><a href="#devices">Tricks</a><a href="#size">Size</a><a href="#solved">How solved</a><a href="#periods">Examples</a><a href="#method">Method</a></nav>

<section class="ksec" id="arabic">
<h2><span class="num">01</span>One Arabic book, about two hundred alphabets</h2>
<p class="lede">Penn LJS 51 is a casebook of ciphers that scholars in Egypt and Syria sent each other, about {Y0A}&ndash;{Y1A}; the copy we have is probably from the 1400s. Its author is very probably the cipher expert Ibn al-Durayhim. We rebuilt the alphabets, mostly by lining up each cipher with the answer he copied beside it.</p>
<div class="stats">
<div class="stat"><b>{len(A.ciphers)}</b><span>ciphers in the sign list</span></div>
<div class="stat"><b>{A.n_signs:,}</b><span>signs in their alphabets</span></div>
<div class="stat"><b>{A.n_occ:,}</b><span>times a sign is written</span></div>
<div class="stat"><b>{num(A.size[1])}</b><span>signs in a typical alphabet (smallest {A.size[3]}, largest {A.size[4]})</span></div>
</div>
<figure class="kfig" data-credit="{penn}.">
<h4>One whole alphabet: the cipher on leaf 4r</h4>
{A.alphabet()}
<p class="cap">Each sign stands for the Arabic letter under it. The most used come first. <a href="ljs51-cipher-4r-9.html">See this cipher</a>. Image: {penn}.</p>
</figure>

<h3>The same drawing can mean almost any letter</h3>
<p>The writers drew from a stock of simple shapes: rings, hooks, zigzags, numerals. But they usually gave them new meanings. The ring is drawn in {g1['ciphers']} ciphers and stands for {g1_l} different letters.</p>
<figure class="kfig" data-credit="{penn}.">
<h4>Six shapes, and some of the letters they stand for</h4>
{A.same_shape()}
<p class="cap">Six of the 13 most common shapes, chosen because they are easy to see. Click one to see every place it is written, or <a href="ljs51-signs/shapes.html">browse all the shapes</a>. Image: {penn}.</p>
</figure>
<figure class="kfig">
<h4>Which letter does each shape stand for? The 24 most common shapes</h4>
{heat}
<p class="cap">One row per shape, one column per Arabic letter. Brighter gold means more ciphers use the shape for that letter (the most is {heat_top}). If a shape kept its letter, its row would have one bright square. Instead the gold is spread out, and the last column counts the letters. A computer grouped the shapes and people checked them by eye, so a few signs may be in the wrong row.</p>
</figure>

<h3>Were the letters handed out at random? Almost</h3>
<p>Take two ciphers that use the same shape. They give it the same letter {100 * A.same:.1f}% of the time. Pure luck would give {100 * A.rand[1]:.1f}%. So there is a small habit, but knowing one alphabet usually helps little with the next. Some signs copy the plain letter they stand for, which may explain the habit. We have not tested that.</p>
<figure class="kfig">
<h4>Same shape, same letter: how often?</h4>
{A.chance_chart()}
<p class="cap">The grey band is luck: we shuffled the letters inside every cipher {A.rand[3]} times and counted again. The count uses the {n_big3} shapes found in three or more ciphers. It depends on how the shapes were grouped, which is not perfect: in a check, 65 of 117 pairs known to match were put together. A few alphabets are also used again, such as 100r.8, 100v.6 and 101r.2, which pushes the number up.</p>
</figure>

<h3>The weak spot: you can still count letters</h3>
<p>A new alphabet hides which letter is which. It does not hide how often each one appears. Alif is the most common letter in Arabic, and in {alif} of {n_top} ciphers ({pct(alif, n_top)}%) the most used sign is alif. That gives a solver a way in.</p>
<div class="kduo">
<figure class="kfig"><h4>What the most used sign stands for</h4>{A.top_letters()}<p class="cap">Number of ciphers. If signs tie, the one written first counts.</p></figure>
<figure class="kfig"><h4>Longer messages use more of the alphabet</h4>{scat}<p class="cap">One dot per cipher; up the side is how many different signs it uses. Alphabets look small mainly because a short verse does not need every letter.{left_out}</p></figure>
</div>

<h3>Most are simple; a few are very strange</h3>
<figure class="kfig">
<h4>How the {len(A.typ)} ciphers work</h4>
{A.systems()}
<p class="cap">Sorted by <a href="contributors.html">Brice Dudout</a>, 30 November 2026. Four of the {A.by_system['NO_KEY']} without a key were read in the next few days: <a href="ljs51-cipher-3v-12-49r-1.html">3v.12</a>, <a href="ljs51-cipher-12v-8.html">12v.8</a>, <a href="ljs51-cipher-12v-11.html">12v.11</a> and <a href="ljs51-cipher-30v-7.html">30v.7</a>. Half of a fifth, <a href="ljs51-cipher-1r-2.html">1r.2</a>, was read too. This list and the sign list were made separately and do not hold quite the same ciphers.</p>
</figure>
<figure class="kfig">
<h4>The tree script: count the branches</h4>
<p class="ktxt">Arabic letters have an old fixed order, learned as eight made-up words. <b class="kright">Right branches</b> tell you which word. <b class="kleft">Left branches</b> tell you which letter of that word. So alif, the first letter of the first word, has one branch on each side.</p>
{A.trees()}
<p class="cap">Drawn by us from the rule. The numbers are left | right branches. This is the usual order of the letters. On leaf 63v, 76 of the 79 trees match it, by the count on <a href="ljs51-tree-script.html">the tree-script page</a>. The others are the two trees for ṣād, which have one left branch instead of four, and a torn one. Ibn al-Durayhim explains the rule in his <i>Miftāḥ al-kunūz</i>. Lisa Fagin Davis first linked this page to an older book that shows the tree alphabet, the <i>Shawq al-mustahām</i>. <a href="ljs51-tree-script.html">Read the full story of the tree script</a>.</p>
</figure>
<p><a href="ljs51corpus.html">Read about the whole book</a>, or <a href="ljs51-signs/index.html">see every sign</a>.</p>
</section>

<section class="ksec" id="versus">
<h2><span class="num">02</span>Arabic and European: two ways to make a key</h2>
<p class="lede">The Arabic ciphers change the alphabet from message to message. The early European systems make one key richer, with spare signs for a letter and a word list.</p>
<figure class="kfig">
<h4>The Arabic book beside the European systems of 1400&ndash;49</h4>
{versus(T, A)}
<p class="cap">This is not a fair race. The Arabic ciphers are short texts swapped between experts, partly as a game. The European ones are working letters and key sheets, and there are few of them. Arabic sizes count the signs a message uses; European sizes count the whole key where it survives, and otherwise only the signs seen, so the true sizes are often larger. &ldquo;Spare signs&rdquo; in the Arabic book follows Brice Dudout&rsquo;s sorting, and some may be slips.</p>
</figure>
</section>

<section class="ksec" id="families">
<h2><span class="num">03</span>Alphabet plus word list: the winner for four centuries</h2>
<p class="lede">From 1400 to 1799, at least {nom_min}% of the systems in every half-century add a word list to an alphabet. This is called a nomenclator. Codes are {code_early}% before 1750 and {code_1800}% in 1800&ndash;49.</p>
<figure class="kfig">
<h4>Kinds of key: share of each half-century</h4>
{rows_chart(T, FAMILIES, 'fam', 'det', 'systems')}
<p class="cap">Every row uses the same scale. Gold marks the highest bar in each row. Paler bars rest on fewer than 25 systems. A system that mixes kinds counts once.</p>
</figure>
<p>Systems that shift or shuffle letters are {share(1400, 1700, 'fam', 'poly', 'det')}% before 1750 and {share(1850, 1900, 'fam', 'poly', 'det')}% from 1850 on. Simple alphabets are {share(1400, 1750, 'fam', 'mono', 'det')}% before 1800 and {share(1800, 1900, 'fam', 'mono', 'det')}% after.</p>
</section>

<section class="ksec" id="signs">
<h2><span class="num">04</span>Invented signs give way to numbers</h2>
<p class="lede">Ciphers written only in numbers are {dig[0]}% of systems in the 1400s, {dig[1]}% in the 1500s, {dig[2]}% in the 1600s and {dig[3]}% in the 1700s. From 1850, {share(1850, 1900, 'signs', 'letters', 'signs_n')}% are in letters.</p>
<figure class="kfig">
<h4>What the cipher is written in: share of each half-century</h4>
{stacked(T, SIGNS, 'signs', 'signs_n', 'What the cipher is written in, by half-century', SIGN_CLASS)}
<p class="cap">Only systems where this is recorded.</p>
</figure>
</section>

<section class="ksec" id="powers">
<h2><span class="num">05</span>Each country changed at its own time</h2>
<p class="lede">Read along a row and watch for where the gold runs out.</p>
<figure class="kfig">
<h4>The systems of each country, by year</h4>
{sign_legend()}
<div class="vfig">{lanes(dated)}</div>
<p class="cap">The country is the one recorded for most of a target&rsquo;s documents. It is usually the owner of the cipher, but not always. The dates are for the systems we hold, not for first or last use anywhere.</p>
</figure>
<details class="fold"><summary>First and last cases by country</summary>
{powers_table(dated)}
<p class="cap">Use these as starting points. Some cases are filed under a country that did not own the cipher, and some are unread.</p>
</details>
</section>

<section class="ksec" id="devices">
<h2><span class="num">06</span>Tricks that come and go</h2>
<p class="lede">From 1400 to 1649, {feat(1400, 1600, 'homophones')}% of systems have spare signs for a letter. From 1800 it is {feat(1800, 1900, 'homophones')}%. Dummy signs that mean nothing fall from {feat(1400, 1600, 'nulls')}% to {feat(1800, 1900, 'nulls')}%.</p>
{multiples(T)}
<p class="cap">Each panel is the share of systems that use the trick, out of those where we know either way. A hollow point rests on fewer than {MIN_N} systems. Syllable signs count as absent when nobody noted them, so the real share may be higher. A key partly in alphabetical order does not count as scrambled.</p>
</section>

<section class="ksec" id="size">
<h2><span class="num">07</span>Keys grow in the 1700s</h2>
<p class="lede">A middle-sized key has {med(1400)} different signs in 1400&ndash;49 and {med(1650)} in 1650&ndash;99. Then it jumps to {med(1700)}, and to {med(1750)} in 1750&ndash;99. After that it falls, partly because of how later codes are counted.</p>
<figure class="kfig">
<h4>How many different signs each key has</h4>
{sizes(T, strip, A)}
<p class="cap">One dot per system. The gold line and number mark the middle value. Each grid line is about three times the one below. When only a short letter survives, the count is a minimum, because the letter uses a small part of the key. Arabic dots are spread in page order across the book&rsquo;s years.</p>
</figure>
</section>

<section class="ksec" id="solved">
<h2><span class="num">08</span>How they were solved</h2>
<p class="lede">For systems from before 1700, {key_yes[0]}% had their key worked out and {key_no[0]}% are still not solved. From 1700 on, it is {key_yes[1]}% worked out and {key_no[1]}% not solved.</p>
<figure class="kfig">
<h4>How each system was solved: share of each half-century</h4>
{stacked(T, OUT_FAM, 'how', 'how_n', 'How each system was solved, by half-century', dict((k, k) for k, _, _ in OUT_FAM))}
<p class="cap">This follows what we chose to work on, so it does not show how hard each century&rsquo;s ciphers were. Some &ldquo;worked out&rdquo; keys were found by other scholars. <a href="glossary.html">What the outcomes mean</a>.</p>
</figure>
</section>

<section class="ksec" id="periods">
<h2><span class="num">09</span>Examples by period</h2>
{era(dated, 1400, 1500)}
{era(dated, 1500, 1650)}
{era(dated, 1650, 1800)}
{era(dated, 1800, 1950)}
</section>

<section class="ksec" id="method">
<h2><span class="num">10</span>What is counted</h2>
<div class="callout amber"><p><b>This is what we worked on, not a fair sample of history.</b> It leans towards {lean[0]}, {lean[1]} and {lean[2]}, towards 1500 to 1650, and towards archives that are online.</p></div>
<div class="stats">
<div class="stat"><b>{len(dated)}</b><span>systems, {START}&ndash;{END - 1}</span></div>
<div class="stat"><b>{n_targets}</b><span>project records counted</span></div>
<div class="stat"><b>{len(web["keys"])}</b><span>keys in the key web</span></div>
<div class="stat"><b>{len(A.ciphers)}</b><span>ciphers in the Arabic book, counted apart</span></div>
</div>
<p><b>One key counts once.</b> Letters that share a key in the <a href="keys.html">key web</a> count as one system, at the earliest date. That gives {len(rows)} systems from {n_targets} records. Of these, {len(dated)} are dated {START}&ndash;{END - 1}, {undated} have no year, and {out_of_range} fall outside those years. Another {len(SKIPPED)} records turned out not to be ciphers.</p>
<p><b>Unknowns are left out.</b> For {undet} of the {len(dated)} systems we do not know the kind of key. They are missing from that chart but stay in the others.</p>
<p><b>The Arabic book is counted apart.</b> Its {len(A.ciphers)} ciphers are on the first chart, in the size chart and in sections 01 and 02, and in no other number. Otherwise one book would outweigh a whole century. {len(early)} other systems from {WIDE0}&ndash;{START - 1} are on the first chart, and on the size chart where their size is known. No Arabic specialist has reviewed our readings of the book as a whole.</p>
<details class="fold"><summary>The numbers behind the charts</summary>
{data_table(T)}
<p class="cap">Shares are of the systems where the field is recorded; hover a cell for the count. Shares on fewer than {MIN_N} systems are greyed. The small number is how many systems the middle value rests on.</p>
</details>
</section>
</main>
{SCRIPT}
{KS.SCRIPT}
</body>
</html>
"""
    return page, T, rows


def build_html():
    page, T, rows = build()
    css = STYLE.strip() + '\n' + KS.STYLE.strip() + '\n'
    if not CSS.exists() or CSS.read_text(encoding='utf-8') != css:
        CSS.write_text(css, encoding='utf-8', newline='\n')
    OUT.write_text(page, encoding='utf-8', newline='\n')
    return len(rows)


if __name__ == '__main__':
    if '--table' in sys.argv:
        page, T, rows = build()
        for b in BINS:
            r = T[b]
            print(label(b), 'n', r['n'], 'det', r['det'], dict(r['fam']), '| signs', dict(r['signs']), '|',
                  {k: r[k] for k, _, _ in FEATURES}, '| size', r['size'], '| entries', r['entries'])
    else:
        print(f'wrote {OUT}: {build_html()} systems, counted from {ROOT}')
