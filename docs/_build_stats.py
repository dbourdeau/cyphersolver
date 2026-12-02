"""Scoreboard for index.html, computed from the result tables in ../README.md.

Run  python _build_stats.py  from docs/ (then _build_site.py as usual). Idempotent: rewrites the block between
<!-- stats:start --> and <!-- stats:end -->, inserting it after <main> the first time, and adds the jump link.

Categories are the README's own sections, one per outcome method (docs/_methods.py, George Lasry's categories):
  ct, extpt, adjpt   the key recovered here: ciphertext-only, from external plaintext, from adjacent plaintext
  extkey, known      an existing key applied: one matched here from elsewhere, or one already identified
  deciph             an existing complete decipherment transcribed and checked
  notsolved, na      attempted without result; not a cipher or not reachable
  active             ### In progress
Every number on the page is derived here, nothing is typed in. The Extent column (complete / partial) is counted too.
Overrides: rows whose target text matches OVERRIDE are moved (none at present).
"""
import json, re, pathlib, html, datetime, hashlib
from bisect import bisect_right

HERE = pathlib.Path(__file__).parent
README = HERE.parent / 'README.md'
INDEX = HERE / 'index.html'
YEAR_NOW = datetime.date.today().year

import sys; sys.path.insert(0, str(HERE))
import _methods as M
SECTIONS = [(M.KEY[m], M.SECTION[m]) for m in M.METHODS] + [('active', '### In progress')]
# Rows whose date carries no year but can be bracketed: placed at the latest possible year. Egmond: to the grand maître (Montmorency, from 1526); Charles died June 1538.
YEAR_BRACKET = {'Charles of Egmond': 1537}
OFF_TIMELINE = ('Kaliningrad bottle post',)  # counted in the ledger, not drawn on the timeline (BC/BCE rows are left off by parse_year)
OVERRIDE = {}  # README row text -> category, for rows filed in a table that does not match their outcome
LABEL = {M.KEY[m]: M.LABEL[m] for m in M.METHODS}
LABEL.update(na='not a cipher or not reachable', active='in progress')
COLOR = {  # CSS variables from style.css
    # one hue per family (key recovered, existing key or decipherment, not solved), a step of it per method: --m-* in style.css
    'ct': 'var(--m-ct)', 'extpt': 'var(--m-extpt)', 'adjpt': 'var(--m-adjpt)',
    'extkey': 'var(--m-extkey)', 'known': 'var(--m-known)', 'deciph': 'var(--m-deciph)',
    'notsolved': 'var(--m-notsolved)', 'na': 'var(--m-na)', 'active': 'var(--m-active)',
}

def parse_year(s):
    s = s.strip()
    if re.search(r'\bBC(E)?\b', s):
        return None                                       # Linear A, Indus: off the 1400-2000 timeline
    m = re.search(r'(\d{4})', s)
    if m:
        y = int(m.group(1))
        return y + 5 if re.search(r'\d{4}s', s) else y     # "c.1950s" -> 1955
    m = re.search(r'(\d{2})th c', s)
    if m:
        return (int(m.group(1)) - 1) * 100 + 50           # "17th c." -> 1650
    return None

import _credits as CR
_PROFILES = CR.load_all()
def outside(folders):
    """True when an outside contributor produced the row's result (profile outcome.provenance contributed or mixed)."""
    return any(CR.provenance_of(_PROFILES.get(f.lower())) in ('contributed', 'mixed') for f in folders)

def checked(folders):
    """True when a person is on record as having checked a passage of the row's reading: outcome.human_check (a passage
    read against the image without AI help), or a reading_review whose reader is only a person's name (docs/_reader_kind.py;
    the record does not always say whether a model helped). The checks cover single signs, digits or lines, not whole readings.
    'independent verification' in outcome.verification is not counted: the records use it loosely (16 Nov 2026)."""
    import _reader_kind as RK
    for f in folders:
        o = (_PROFILES.get(f.lower()) or {}).get('outcome') or {}
        if o.get('human_check'):
            return True
        if any(isinstance(t.get('reading_review'), dict) and RK.kind_of(t['reading_review']) == 'person' for t in o.get('texts') or []):
            return True
    return False

def strip_md(s):
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'[`*]', '', s)
    return html.unescape(s).strip()

def load():
    text = README.read_text(encoding='utf-8')
    items = []
    for cat, head in SECTIONS:
        i = text.find(head)
        if i < 0:
            continue
        j = text.find('\n### ', i + 1); j = len(text) if j < 0 else j
        k = text.find('\n## ', i + 1)
        if 0 <= k < j: j = k
        cols = []
        for line in text[i:j].splitlines():
            if line.startswith('| Target'):
                cols = [c.strip() for c in line.strip().strip('|').split('|')]
                continue
            if not line.startswith('| ') or line.startswith('|---'):
                continue
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells) < 2:
                continue
            name, date = strip_md(cells[0]), cells[1]
            c = cat
            for key, dest in OVERRIDE.items():
                if key in name:
                    c = dest
            m = re.search(r'write-up\]\((?:https://(?:cyphersolver\.com|dbourdeau\.github\.io/cyphersolver)/)?([\w.-]+\.html)\)', cells[-1])   # either address of the site
            note = strip_md(cells[-2]) if len(cells) >= 4 else ''
            head2 = cols[-2] if len(cols) >= 4 else ''
            when = strip_md(cells[2]) if len(cells) >= 5 else ''
            ext = strip_md(cells[cols.index('Extent')]) if 'Extent' in cols and len(cells) == len(cols) else ''
            folders = re.findall(r'targets/([\w.-]+)/', cells[-1])
            items.append(dict(ext=ext, name=name, folders=folders, outside=outside(folders), date=date.strip(), year=parse_year(date) or next((y for k, y in YEAR_BRACKET.items() if name.startswith(k)), None), cat=c, note=note,
                              notehead=head2, when=when, whenhead=cols[2] if len(cols) >= 5 else '',
                              href=m.group(1) if m else ''))
    return items

def timeline_svg(items):
    dated = [it for it in items if it['year'] and not it['name'].startswith(OFF_TIMELINE)]
    companions = {'ljs51-tree-script.html': '63v.trees', 'ljs51f48r.html': '48r.8',
                  'qaysarani1350.html': '106v.6'}
    def folio_order(item):
        folio = companions.get(item['href'], item['href'].removeprefix('ljs51-cipher-'))
        number, side, entry = re.match(r'(\d+)([rv])[.-](\d+|trees)', folio).groups()
        return int(number), side, int(entry) if entry.isdigit() else float('inf')
    corpus = sorted((it for it in dated if it['href'].startswith('ljs51-cipher-')
                     or it['href'] in companions), key=folio_order)
    regular = [it for it in dated if it not in corpus]
    x0, x1 = min(1480, min(it['year'] for it in dated) // 50 * 50 - 10), 2000
    c0 = (x0 // 100 + 1) * 100          # first century line on the axis
    W, top, r = 800, 34, 4.6      # 800 units across the text column: the dots draw larger and the mounds stand taller than at 1000
    # Piecewise-linear axis: each half-century gets width in proportion to 1 + count**0.85, so the crowded
    # sixteenth century is spread out and the empty fifteenth and nineteenth are compressed. Every 50-year line is
    # drawn, so the uneven spacing stays visible.
    edges = list(range(x0 // 50 * 50, x1 + 1, 50))
    # a floor of 8 per half-century keeps the sparse early centuries wide enough to show their few dots apart from the
    # edge (the c. 1350 qaysarani1350 dot was pressed against the left end with the 13th-c. swords, 16 Nov 2026)
    wts = [max(8, 1 + sum(1 for it in regular if a <= it['year'] < a + 50) ** .85) for a in edges[:-1]]
    if corpus:
        # The range belongs to the collection. Horizontal offsets within it
        # show folio order and do not assign dates to individual ciphers.
        cuts = sorted(set(edges + [1330, 1361]))
        densities = [(wts[bisect_right(edges,a)-1] / 50) * (b-a)
                     for a,b in zip(cuts, cuts[1:])]
        ordinary = sum(w for a,w in zip(cuts,densities) if not 1330 <= a < 1361)
        wts = [(b-a)*192/31 if 1330 <= a < 1361 else w*(W-60-192)/ordinary
               for a,b,w in zip(cuts,cuts[1:],densities)]
        edges = cuts
    acc = [0.0]
    for w in wts: acc.append(acc[-1] + w)
    def X(y):
        y = min(max(y, edges[0]), edges[-1]); k = min(bisect_right(edges,y)-1, len(wts)-1)
        f = (acc[k] + (y - edges[k]) / (edges[k+1]-edges[k]) * wts[k]) / acc[-1]
        return 30 + f * (W - 60)
    # beeswarm: each dot drops to the lowest height where it clears every dot already placed (2-D distance), so
    # neighbouring stacks interlock instead of each 11-px window building its own column
    gap, placed = 2 * r + 1.2, []
    # a dot may also slide sideways (up to 3 gaps) when that keeps it lower, so a pile of same-year rows spreads
    # into a mound rather than a spike; sideways costs 1.5x height, so dots stay near their year
    def lowest(x):
        near = [(px, h0) for _, px, h0 in placed if abs(px - x) < gap]
        for cand in sorted({0.0} | {h0 + ((gap ** 2 - (px - x) ** 2) ** .5) for px, h0 in near}):
            if all((px - x) ** 2 + (h0 - cand) ** 2 >= gap ** 2 - 1e-6 for px, h0 in near):
                return cand
    band_left, band_right = X(1330), X(1361)
    for it in sorted(regular, key=lambda d: d['year']):
        x0_ = X(it['year'])
        best = min(((lowest(x0_ + d) + 1.5 * abs(d), x0_ + d) for d in (k * gap / 4 for k in range(-12, 13))
                    if 30 <= x0_ + d <= W - 30
                    and (not corpus or not band_left-r < x0_+d < band_right+r)),
                   default=None)
        if best is None:
            x = band_left-r if it['year'] < 1345 else band_right+r
            placed.append((it, x, lowest(x)))
            continue
        x = best[1]; h = lowest(x)
        placed.append((it, x, h))
    swarm_height = 0
    if corpus:
        # An uneven mound, not a lattice (29 Nov 2026): column heights follow a lumpy bump, and each dot gets a small
        # offset from a hash of its page, so the layout is the same on every build. Folio order still runs left to right.
        import math, zlib
        columns, pitch, n_all = 24, 7.5, len(corpus)
        jit = lambda it, salt: (zlib.crc32((it['href'] + salt).encode()) % 1000) / 1000 - .5     # -0.5 .. 0.5, fixed per page
        bump = [math.sin(math.pi * (c + .5) / columns) ** 1.4 * (1 + .7 * jit({'href': 'col%d' % c}, 'h')) for c in range(columns)]
        counts = [max(1, round(n_all * b / sum(bump))) for b in bump]
        counts[bump.index(max(bump))] += n_all - sum(counts)          # rounding goes to the tallest column
        n = 0
        for col, k in enumerate(counts):
            for row in range(k):
                it = corpus[n]; n += 1
                x = band_left + 7 + pitch * (col + .5) + 2.6 * jit(it, 'x') + (pitch * .25 if row % 2 else -pitch * .25)
                x = min(max(x, band_left + 4), band_right - 4)
                h = row * pitch * .8 + 1.6 * jit(it, 'y') + 1.2
                placed.append((it, x, max(h, 0)))
        swarm_height = max(h for it_, x_, h in placed[-n_all:])
    hmax = max(h for _, _, h in placed)
    base = top + hmax + 2 * r + 12
    H = round(base + 30)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" class="tl" viewBox="0 0 {W} {H}" role="group" aria-label="Timeline of linked ciphers, coloured by outcome" preserveAspectRatio="xMidYMid meet">']
    out.append('<defs><filter id="tlglow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3.2"/></filter>'
               '<linearGradient id="tlfade" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="currentColor" stop-opacity="0"/>'
               '<stop offset="1" stop-color="currentColor" stop-opacity=".07"/></linearGradient></defs>')
    for k, c in enumerate(range(c0 - 100, 2000, 100)):   # alternating century bands with a faint era label
        a, b = max(30, X(c)), X(c + 100)
        if k % 2 == 0:
            out.append(f'<rect class="band" x="{a:.1f}" y="{top-18}" width="{b-a:.1f}" height="{base-top+18}" fill="url(#tlfade)"/>')
        if b - a >= 56 and not (corpus and c == 1300):       # the manuscript range has its own label
            out.append(f'<text class="era" x="{(a+b)/2:.1f}" y="{top-6}" text-anchor="middle">{c//100+1}th c.</text>')
    for c in range(c0 - 50, 2001, 50):
        x = X(c)
        if x < 30: continue
        out.append(f'<line x1="{x:.1f}" y1="{top-2}" x2="{x:.1f}" y2="{base}" class="grid{" major" if c % 100 == 0 else ""}"/>')
    if corpus:
        band_top = base - 16 - swarm_height
        out.append(f'<g pointer-events="none"><title>LJS 51. Folio order within a shared date range.</title>'
                   f'<rect x="{band_left:.1f}" y="{band_top:.1f}" width="{band_right-band_left:.1f}" height="{base-band_top:.1f}" rx="5" fill="currentColor" opacity=".055"/>'
                   f'<text class="era" x="{(band_left+band_right)/2:.1f}" y="{band_top-6:.1f}" text-anchor="middle">LJS 51 · c. 1330–1361</text></g>')
    out.append(f'<line x1="30" y1="{base}" x2="{W-30}" y2="{base}" class="axis"/>')
    for c in range(c0, 2001, 100):
        x = X(c)
        out.append(f'<line x1="{x:.1f}" y1="{base-4}" x2="{x:.1f}" y2="{base+4}" class="axis"/>')
        if c == 2000 or X(c + 100) - x >= 34:              # a year that would run into the next one goes unlabelled
            out.append(f'<text x="{x:.1f}" y="{base+18}" class="tick" text-anchor="middle">{c}</text>')
    out.append(f'<g class="cursor" aria-hidden="true"><line class="cur-line" x1="0" x2="0" y1="{top-2}" y2="{base}"/>'
               f'<rect class="cur-box" x="-19" y="{base+5}" width="38" height="17" rx="4"/><text class="cur-yr" x="0" y="{base+17.5}" text-anchor="middle"></text></g>')
    tip_data = []   # tooltip text, loaded by site.js from timeline.json so the page does not carry it per dot
    for n, (it, x, h) in enumerate(placed):
        y = round(base - 9 - h, 1)
        e = lambda v: html.escape(v, quote=True)
        title = e(f"{it['name']} ({it['date']}): {LABEL[it['cat']]}")
        cluster = it in corpus
        radius = 3.35 if cluster else r
        year = '1330–1361' if cluster else it["year"]
        attrs = f' data-i="{n}" data-year="{year}" data-cat="{it["cat"]}"'
        if cluster:
            attrs += ' data-swarm="ljs51"'
        tip_data.append({'name': it['name'][:130], 'date': it['date'], 'note': it['note'][:230], 'notehead': it['notehead'], 'when': it['when'], 'whenhead': it['whenhead'], 'label': LABEL[it['cat']]})
        dot = (f'<circle class="halo" cx="{x:.1f}" cy="{y}" r="{radius+2.5}" fill="{COLOR[it["cat"]]}" pointer-events="none" filter="url(#tlglow)"/>'
               f'<circle class="core" cx="{x:.1f}" cy="{y}" r="{radius}" fill="{COLOR[it["cat"]]}"/>')
        style = f' style="--i:{n};--dy:{base - y}px"'
        if it['href']:
            href = 'ljs51-tree-script.html#letter-sign-cipher' if it['href'] == 'ljs51-cipher-63v-1.html' else it['href']
            out.append(f'<a class="pt {it["cat"]}" href="{href}" aria-label="{title}"{attrs}{style}>{dot}</a>')
        else:
            out.append(f'<g class="pt {it["cat"]}" tabindex="0" aria-label="{title}"{attrs}{style}>{dot}</g>')
    (pathlib.Path(__file__).parent / 'timeline.json').write_text(json.dumps(tip_data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    out.append('</svg>')
    # The drawing is most of the page's weight and too small to use on a phone, so it lives in timeline.svg:
    # site.js fetches it into the wrapper on a screen wide enough to show it, and a phone gets century_mini() instead.
    svg = '\n'.join(out)
    (pathlib.Path(__file__).parent / 'timeline.svg').write_text(svg, encoding='utf-8', newline='\n')
    stamp = hashlib.sha1(svg.encode('utf-8')).hexdigest()[:8]
    return ('<button type="button" class="tl-expand jsonly" aria-expanded="false" aria-controls="linked-timeline">Show clickable timeline</button>'
            f'<div id="linked-timeline" class="tlwrap" data-src="timeline.svg?v={stamp}" style="aspect-ratio:{W}/{H}"><div class="tltip" role="tooltip" hidden></div></div>\n'
            '<noscript><style>.tlwrap{display:none}.tl-mini{display:flex}</style></noscript>')

FAMILIES = [(('ct', 'extpt', 'adjpt'), 'var(--green)', 'keys recovered'), (('extkey', 'known', 'deciph'), 'var(--violet)', 'with an existing key or decipherment'),
            (('notsolved',), 'var(--red)', 'not solved'), (('active', 'na'), 'var(--muted)', 'in progress or not a cipher')]

def century_mini(items):
    """The phone's stand-in for the timeline: one column per century, stacked by outcome family, each a link to
    that century's write-ups (the keys are the Century filter's on writeups.html)."""
    dated = [it for it in items if it['year'] and not it['name'].startswith(OFF_TIMELINE)]
    key = lambda y: 'early' if y < 1400 else f'{y // 100}00s'
    cols = [('early', 'before 1400', '&lt;1400')] + [(f'{c}00s', f'{c}00s', f'{c}00s') for c in range(14, 20)]
    by = {k: [it for it in dated if key(it['year']) == k] for k, _, _ in cols}
    top = max(len(v) for v in by.values())
    out = ['<div class="tl-mini" role="group" aria-label="Entries by century and outcome">']
    for k, name, label in cols:
        its = by[k]
        if not its: continue
        fam = [(sum(1 for it in its if it['cat'] in cats), colour, what) for cats, colour, what in FAMILIES]
        segs = ''.join(f'<i style="flex:{n};background:{colour}"></i>' for n, colour, _ in fam if n)
        said = ', '.join(f'{n} {what}' for n, _, what in fam if n)
        out.append(f'<a href="writeups.html#century={k}&amp;src=page" aria-label="{name}: {len(its)} entries; {said}">'
                   f'<span class="tmb"><span class="n">{len(its)}</span><span class="col" style="--h:{100 * len(its) / top:.1f}">{segs}</span></span>'
                   f'<span class="c">{label}</span></a>')
    out.append('</div>')
    return '\n'.join(out)

def build(items):
    n = {c: sum(1 for it in items if it['cat'] == c) for c, _ in SECTIONS}
    total = len(items)
    broke = n['ct'] + n['extpt'] + n['adjpt']            # key recovered here by cryptanalysis
    applied = n['extkey'] + n['known'] + n['deciph']     # an existing key or decipherment applied
    got = [it for it in items if it['cat'] in ('ct', 'extpt', 'adjpt', 'extkey', 'known', 'deciph')]
    keyonly = lambda cats: sum(1 for it in got if it['cat'] in cats and it['ext'].startswith('none'))  # key, text not read (Lasry, 24 Oct 2026)
    ko_b, ko_a = keyonly(('ct', 'extpt', 'adjpt')), keyonly(('extkey', 'known', 'deciph'))
    attacked = total - n['na'] - n['active']
    read = [it for it in got if it['ext'].startswith('complete') and it['year']]
    oldest = min(read, key=lambda d: d['year'])
    span = [it['year'] for it in items if it['year'] and not it['name'].startswith(OFF_TIMELINE)]
    order = ['ct', 'extpt', 'adjpt', 'extkey', 'known', 'deciph', 'notsolved', 'active', 'na']     # three families, then the rest
    pc = lambda k, d: f'{100 * k / d:.0f}%' if d else '0%'     # share, whole percent
    share = lambda c: '' if c in ('active', 'na') else f' ({pc(n[c], attacked)})'      # every percentage is of the attempted entries
    bar = ''.join(
        f'<span class="seg {c}" style="flex:{n[c]};background:{COLOR[c]}" title="{n[c]} {LABEL[c]}{share(c)}"></span>'
        for c in order if n[c])
    legend = ''.join(
        f'<button type="button" class="lg" data-cat="{c}" aria-pressed="false"><i style="background:{COLOR[c]}"></i>{n[c]} {LABEL[c]}' + ('' if c in ('active', 'na') else f' <small>{pc(n[c], attacked)}</small>') + '</button>' for c in order if n[c])
    lines = []
    lines.append('<!-- stats:start -->')
    lines.append('<section class="scoreboard" id="scoreboard" aria-labelledby="sb-h">')
    lines.append('<h2 id="sb-h">Results so far</h2>')
    # the timeline leads; the bar and its categories are its legend; the three counts follow, smaller (the hero's strip has the headline ones)
    lines.append(f'<p class="sb-note lg-only">Every entry by date, {min(span)}&ndash;{max(span)}. Hover or tap a dot for the story; click a category under the bar to isolate it.</p>')
    lines.append(f'<p class="sb-note sm-only">Entries by century, {min(span)}&ndash;{max(span)}. Tap a century for its write-ups.</p>')
    lines.append(timeline_svg(items))
    lines.append(century_mini(items))
    lines.append(f'<div class="sb-bar" role="img" aria-label="Outcomes of {total} entries by method">{bar}</div>')
    lines.append(f'<details class="sb-methods" open><summary>All {sum(1 for c in order if n[c])} categories</summary><div class="sb-legend">{legend}</div></details>')
    lines.append('<div class="sb-grid">')
    by_contrib = sum(1 for it in items if it['cat'] in ('ct', 'extpt', 'adjpt') and it['outside'])
    who = f' {by_contrib} of them with <a href="contributors.html">outside contributors</a>.' if by_contrib else ''
    lines.append(f'<div class="sb-big fam-key"><b>{broke}</b><em>{pc(broke, attacked)} of attempts</em><span>keys recovered by cryptanalysis</span><details><summary>breakdown</summary><span>{n["ct"]} from the ciphertext alone, {n["adjpt"]} from plaintext beside the ciphertext, {n["extpt"]} from plaintext found elsewhere.{who}' + (f' In {ko_b} of them the key was recovered but the text does not yet read.' if ko_b else '') + '</span></details></div>')
    lines.append(f'<div class="sb-big fam-ext"><b>{applied}</b><em>{pc(applied, attacked)} of attempts</em><span>obtained with a key or decipherment that already existed</span><details><summary>breakdown</summary><span>{n["known"]} with a known key, {n["extkey"]} with a key matched here from another document, {n["deciph"]} from a complete existing decipherment.' + (f' In {ko_a} of them the key was applied but the text does not yet read.' if ko_a else '') + '</span></details></div>')
    lines.append(f'<div class="sb-big fam-no"><b>{n["notsolved"]}</b><em>{pc(n["notsolved"], attacked)} of attempts</em><span>closed without recovering the text; each write-up says why</span></div>')
    lines.append('</div>')
    lines.append(f'<p class="sb-lede">{total} entries<span class="lg-only">, one per row of the results tables</span>, each classed by <a href="glossary.html">how its text was obtained</a>. <span class="lg-only">{n["na"]} turned out not to be ciphers or could not be reached and {n["active"]} are in progress, which leaves {attacked} attempted; every percentage here is of those {attacked}.</span><span class="sm-only">Percentages are of the {attacked} attempted.</span></p>')
    lines.append(f'<p class="sb-foot">Counted from the results tables in the <a href="https://github.com/dbourdeau/cyphersolver#results">repository README</a> by <code>_build_stats.py</code>; regenerated {datetime.date.today():%d %B %Y}. Rows are documents, not correspondents.</p>')
    lines.append('</section>')
    lines.append('<!-- stats:end -->')
    import _catalogue_page as C
    still_open = sum(1 for e in C.DATA['entries'] if C.is_open(e))
    hero = (f'<p class="herostats"><a href="#scoreboard"><b>{broke}</b> keys recovered</a>'
            f'<a href="#scoreboard"><b>{applied}</b> <span class="lg-only">from </span>existing keys or decipherments</a><a href="catalogue.html"><b>{still_open:,}</b> ciphers still open</a></p>')
    return '\n'.join(lines), n, hero

def main():
    items = load()
    block, n, hero = build(items)
    s = INDEX.read_text(encoding='utf-8')
    if '<!-- stats:start -->' in s:
        s = re.sub(r'<!-- stats:start -->.*?<!-- stats:end -->', lambda m: block, s, flags=re.S)
    else:
        s = s.replace('<main>\n', '<main>\n\n' + block + '\n\n', 1)
    s = re.sub(r'<!-- herostats:start -->.*?<!-- herostats:end -->', lambda m: '<!-- herostats:start -->\n' + hero + '\n<!-- herostats:end -->', s, flags=re.S)
    INDEX.write_text(s, encoding='utf-8')
    for c, _ in SECTIONS:
        print(f'{c:8s} {n[c]:3d}  ' + '; '.join(it['name'][:28] for it in items if it['cat'] == c))
    print('total', len(items), 'undated:', [it['name'] for it in items if not it['year']])

if __name__ == '__main__':
    main()
