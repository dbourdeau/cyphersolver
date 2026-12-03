"""The Arabic part of key-evolution.html: the sign alphabets of Penn LJS 51, counted from the reviewed sign list.

Sources, all in the repository: docs/ljs51-signs/catalogue.json (every lettered sign of every cipher, and the tree rule),
docs/ljs51-signs/shapes.json (signs grouped by shape across ciphers), targets/ljs51corpus/dudout/typology/typology.tsv
(Brice Dudout's coding of each cipher) and docs/_key_evolution_glyphs.json (which sign is in which tile of the sprite).
Nothing is typed in. 20r.8 and 47r.1 are two halves of one cipher and are counted as one, as on ljs51-signs/story.html.
"""
import collections, html, json, math, pathlib, random, re, statistics

C = collections.Counter
E = html.escape
LETTERS = 'ابجدهوزحطيكلمنسعفصقرشتثخذضظغ'
NAMES = dict(zip(LETTERS, 'alif ba jim dal ha waw zay ḥa ṭa ya kaf lam mim nun sin ayn fa ṣad qaf ra shin ta tha kha dhal ḍad ẓa ghayn'.split()))
HALVES = {'47r.1': '20r.8+47r.1'}
HALF_LABEL = {('47r.1', 'B'): 'Bh'}
OWN = {'48r.8': 'ljs51f48r', '106v.6': 'qaysarani1350', '63v.trees': 'ljs51-tree-script'}
Y0, Y1 = 1330, 1361                 # the years the casebook's text is dated to
TILE_PX = 44


def tip(t):
    return f' data-tip="{E(t, quote=True)}"'


def pct(a, n):
    return round(100 * a / n) if n else 0


def page_of(c):
    return (OWN.get(c) or 'ljs51-cipher-' + re.sub(r'[^a-z0-9]+', '-', c.lower()).strip('-')) + '.html'


class Arabic:
    def __init__(self, docs, root):
        rd = lambda p: json.loads(p.read_text(encoding='utf-8'))
        cat = rd(docs / 'ljs51-signs' / 'catalogue.json')
        self.shapes = rd(docs / 'ljs51-signs' / 'shapes.json')['groups']
        self.rule = {k: tuple(int(x) for x in v.split('/')) for k, v in cat['rule'].items()}      # letter -> (left, right)
        g = docs / '_key_evolution_glyphs.json'
        self.glyphs = rd(g) if g.exists() and (docs / 'key-evolution-glyphs.webp').exists() else None
        self.entries = cat['chains']
        pooled = collections.OrderedDict()
        if '20r.8+47r.1' not in cat['chains'] and '20r.8' in cat['chains']:
            alias = {'47r.1': '20r.8'}
        else:
            alias = HALVES
        for c, labs in cat['chains'].items():
            d = pooled.setdefault(alias.get(c, c), collections.OrderedDict())
            for lab, inst in labs.items():
                d.setdefault(HALF_LABEL.get((c, lab), lab), []).extend(inst)
        self.ciphers = []
        for c, labs in pooled.items():
            signs = []
            for lab, inst in labs.items():
                let = C(i[3] for i in inst if i[3] in NAMES).most_common(1)
                signs.append((len(inst), let[0][0] if let else None, lab))
            self.ciphers.append(dict(id=c, n=sum(s[0] for s in signs), size=len(signs), signs=signs, page=page_of(c),
                                     exists=(docs / page_of(c)).exists()))
        self.lettered = [c for c in self.ciphers if any(s[1] for s in c['signs']) and c['id'] != '63v.trees']
        self.n_signs = sum(c['size'] for c in self.ciphers)
        self.n_occ = sum(c['n'] for c in self.ciphers)
        sizes = sorted(c['size'] for c in self.ciphers)
        self.size = (sizes[len(sizes) // 4], statistics.median(sizes), sizes[3 * len(sizes) // 4], sizes[0], sizes[-1])
        self.top = C(max((s for s in c['signs'] if s[1]), key=lambda s: s[0])[1] for c in self.lettered)
        self.letters = C(i[3] for labs in pooled.values() for inst in labs.values() for i in inst if i[3] in NAMES)
        rows = [l.rstrip('\n').split('\t') for l in (root / 'targets/ljs51corpus/dudout/typology/typology.tsv').read_text(encoding='utf-8').splitlines()]
        self.typ = [dict(zip(rows[0], r)) for r in rows[1:]]
        self.by_system = C(t['B1_system'] for t in self.typ)
        self.spare = self.by_system['HOMOPHONES']        # his judgement; a raw count of letters with two shapes includes slips
        self.dividers = sum(1 for t in self.typ if t['A7_dividers'] in ('DOTTED', 'OTHER'))
        self.keyed = sum(1 for t in self.typ if t['B1_system'] != 'NO_KEY')
        self.chance()

    def chance(self, n=300):
        """How often two ciphers that draw the same shape give it the same letter, against letters reshuffled inside each cipher."""
        by = collections.defaultdict(list)
        for i, g in enumerate(self.shapes):
            for c, _, let, *_ in g['signs']:
                if g['ciphers'] >= 3 and let in NAMES:
                    by[c].append((i, let))

        def same(by):
            G = collections.defaultdict(C)
            for v in by.values():
                for i, l in v:
                    G[i][l] += 1
            tot = sum(math.comb(sum(x.values()), 2) for x in G.values())
            return sum(math.comb(k, 2) for x in G.values() for k in x.values()) / tot
        R, out = random.Random(1330), []
        self.same = same(by)
        for _ in range(n):
            sh = {}
            for c in sorted(by):
                ls = [l for _, l in by[c]]
                R.shuffle(ls)
                sh[c] = [(i, l) for (i, _), l in zip(by[c], ls)]
            out.append(same(sh))
        self.rand = (min(out), sum(out) / n, max(out), n)
        self.big = [g for g in self.shapes if g['ciphers'] >= 10]

    # ---- figures ----
    def glyph(self, t, px=TILE_PX, cls=''):
        c, r = self.glyphs['cols'], self.glyphs['rows']
        pos = f'{-(t % c) * px}px {-(t // c) * px}px'
        return f'<i class="g {cls}" style="width:{px}px;height:{px}px;--p:{pos};--z:{c * px}px {r * px}px"></i>'

    def live_letter(self, c, lab):
        inst = self.entries.get(c, {}).get(lab, [])
        let = C(i[3] for i in inst if i[3]).most_common(1)
        return let[0][0] if let else None

    def alphabet(self):
        if not self.glyphs:
            return ''
        a = self.glyphs['alphabet']
        out = []
        for lab, let, n, t in a['signs']:
            if self.live_letter(a['cipher'], lab) == let:
                out.append(f'<a class="kg" href="ljs51-signs/index.html#{a["cipher"]}/{E(lab)}"{tip(f"{NAMES.get(let, let)}: used {n} time" + ("s" if n > 1 else "") + f" in cipher {a["cipher"]}")}>'
                           f'{self.glyph(t)}<b lang="ar" translate="no">{let}</b><small>{NAMES.get(let, "")}</small></a>')
        return f'<div class="kgs">{"".join(out)}</div>'

    def same_shape(self):
        if not self.glyphs:
            return ''
        rows, G = [], {g['id']: g for g in self.shapes}
        for s in self.glyphs['shapes']:
            g = G.get(s['id'])
            if not g:
                continue
            cells = [f'<a class="kg" href="ljs51-signs/index.html#{E(c)}/{E(lab)}"{tip(f"Cipher {c}: this shape means {NAMES.get(let, let)}")}>{self.glyph(t)}'
                     f'<b lang="ar" translate="no">{let}</b><small>{NAMES.get(let, "")}</small></a>'
                     for c, lab, let, t in s['signs'] if self.live_letter(c, lab) == let]
            rows.append(f'<div class="kgrow"><p><b>{len(g["letters"])} letters</b><span>one shape, drawn in {g["ciphers"]} ciphers</span></p><div class="kgs">{"".join(cells)}</div></div>')
        return ''.join(rows)

    def heat(self, n=24):
        G = [g for g in self.shapes[:n]]
        top = max(k for g in G for _, k in g['letters'])
        head = '<tr><th class="kh0">Shape</th>' + ''.join(f'<th lang="ar" translate="no" title="{NAMES[l]}">{l}</th>' for l in LETTERS) + '<th class="kh1">Letters</th></tr>'
        body = []
        for g in G:
            L = dict(g['letters'])
            t = self.glyphs and self.glyphs['heat'].get(str(g['id']))
            cells = ''.join(f'<td style="--h:{round(100 * L[l] / top)}"{tip(f"{NAMES[l]}: {L[l]} of the {g["ciphers"]} ciphers that draw this shape")}></td>' if L.get(l)
                            else '<td></td>' for l in LETTERS)
            body.append(f'<tr><th class="kh0">{self.glyph(t, 30) if t is not None else ""}</th>{cells}<td class="kh1">{sum(1 for l in L if l in NAMES)}</td></tr>')
        return f'<div class="vfig"><table class="kheat"><thead>{head}</thead><tbody>{"".join(body)}</tbody></table></div>', top

    def chance_chart(self):
        W, hi = 760, .08
        X = lambda v: 20 + (W - 40) * v / hi
        lo, mid, up, n = self.rand
        out = [f'<svg class="vchart kchance" viewBox="0 0 {W} 118" role="img" aria-label="Same shape, same letter: {100 * self.same:.1f}% observed against {100 * mid:.1f}% by chance">']
        for g in range(0, 9, 2):
            out.append(f'<line class="grid" x1="{X(g / 100):.1f}" x2="{X(g / 100):.1f}" y1="30" y2="84"/><text x="{X(g / 100):.1f}" y="104" text-anchor="middle">{g}%</text>')
        out.append(f'<line class="axis" x1="20" x2="{W - 20}" y1="84" y2="84"/>'
                   f'<rect class="cband" x="{X(lo):.1f}" y="46" width="{X(up) - X(lo):.1f}" height="22" rx="4"{tip(f"{n} reshuffles of the letters inside each cipher\nfrom {100 * lo:.1f}% to {100 * up:.1f}%, average {100 * mid:.1f}%")}/>'
                   f'<text class="lab2" x="{X(mid):.1f}" y="24" text-anchor="middle">by chance: {100 * mid:.1f}%</text>'
                   f'<circle class="cobs" cx="{X(self.same):.1f}" cy="57" r="8"{tip(f"In the book: {100 * self.same:.1f}%")}/>'
                   f'<text class="lab2 strong" x="{X(self.same):.1f}" y="24" text-anchor="middle">in the book: {100 * self.same:.1f}%</text></svg>')
        return f'<div class="vfig">{"".join(out)}</div>'

    def top_letters(self):
        n = sum(self.top.values())
        rows = []
        items = self.top.most_common()
        show, rest = items[:5], sum(k for _, k in items[5:])
        for l, k in show + ([('', rest)] if rest else []):
            nm = f'<b lang="ar" translate="no">{l}</b> {NAMES[l]}' if l else f'{len(items) - 5} other letters'
            rows.append(f'<div class="kbar"{tip(f"{NAMES.get(l, "other letters")}: the most used sign in {k} of {n} ciphers")}><span>{nm}</span><i style="--w:{pct(k, items[0][1])}%"{"" if l == items[0][0] else " class=\"dimb\""}></i><em>{k}</em></div>')
        return '<div class="kbars">' + ''.join(rows) + '</div>'

    def scatter(self):
        W, H, l, b = 560, 320, 46, 40
        xm, ym = 300, 40
        X = lambda v: l + (W - l - 12) * min(v, xm) / xm
        Y = lambda v: H - b - (H - b - 14) * v / ym
        out = [f'<svg class="vchart kscat" viewBox="0 0 {W} {H}" role="img" aria-label="Length of each cipher against the size of its alphabet">']
        for g in (0, 10, 20, 30, 40):
            out.append(f'<line class="{"axis" if not g else "grid"}" x1="{l}" x2="{W - 12}" y1="{Y(g):.1f}" y2="{Y(g):.1f}"/><text x="{l - 8}" y="{Y(g) + 4:.1f}" text-anchor="end">{g}</text>')
        for g in (0, 100, 200, 300):
            out.append(f'<text x="{X(g):.1f}" y="{H - b + 18}" text-anchor="middle">{g}</text>')
        out.append(f'<line class="ref" x1="{l}" x2="{W - 12}" y1="{Y(28):.1f}" y2="{Y(28):.1f}"/><text class="lab2" x="{W - 14}" y="{Y(28) - 6:.1f}" text-anchor="end">28 letters in the Arabic alphabet</text>'
                   f'<text x="{(l + W) / 2:.0f}" y="{H - 4}" text-anchor="middle">signs in the message</text>')
        pts = [c for c in self.ciphers if c['id'] != '63v.trees' and c['n'] <= xm]
        for c in pts:
            out.append(f'<circle class="dot" cx="{X(c["n"]):.1f}" cy="{Y(c["size"]):.1f}" r="4"{tip(f"Cipher {c["id"]}\n{c["n"]} signs long, {c["size"]} different signs")}'
                       + (f' data-href="{c["page"]}"' if c['exists'] else '') + '/>')
        out.append('</svg>')
        return f'<div class="vfig">{"".join(out)}</div>', len(self.ciphers) - 1 - len(pts)

    SYS = [('SIMPLE', 'One sign for each letter', 'apart from a stray slip'),
           ('HOMOPHONES', 'A few letters have a second sign', 'sometimes a slip, the writer says'),
           ('SKELETON', 'A sign shared by look-alike letters', 'letters that differ only in their dots'),
           ('OTHER', 'Other systems', 'the tree script, one that reorders the letters, and one with a sign per dotless letter form'),
           ('NO_KEY', 'No key when the list was made', '')]

    def systems(self):
        n = dict(self.by_system)
        n['OTHER'] = sum(n.get(k, 0) for k in ('TASHIFI', 'MUSHAJJAR', 'MAQLUB'))
        hi = max(n.values())
        rows = ''.join(f'<div class="kbar"{tip(f"{nm}: {n[k]} of {len(self.typ)} ciphers")}><span><b class="nm">{nm}</b>{f"<small>{gl}</small>" if gl else ""}</span>'
                       f'<i style="--w:{pct(n[k], hi)}%"{"" if k == "SIMPLE" else " class=\"dimb\""}></i><em>{n[k]}</em></div>' for k, nm, gl in self.SYS if n.get(k))
        return f'<div class="kbars wide">{rows}</div>'

    def trees(self):
        """The tree rule drawn for all 28 letters: right branches = the word, left branches = the place in it."""
        out = []
        for l in LETTERS:
            left, right = self.rule[l]
            s = [f'<svg viewBox="0 0 60 74" aria-hidden="true"><path d="M30 70V10"/>']
            for i in range(right):
                y = 14 + i * 6.2
                s.append(f'<path class="r" d="M30 {y + 9:.1f}L48 {y:.1f}"/>')
            for i in range(left):
                y = 14 + i * 6.2
                s.append(f'<path class="l" d="M30 {y + 9:.1f}L12 {y:.1f}"/>')
            s.append('</svg>')
            out.append(f'<div class="ktree"{tip(f"{NAMES[l]}: word {right}, letter {left}")}>{"".join(s)}<b lang="ar" translate="no">{l}</b><small>{left} | {right}</small></div>')
        return '<div class="ktrees">' + ''.join(out) + '</div>'
