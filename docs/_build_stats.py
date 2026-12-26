"""Scoreboard for index.html, computed from the results ledger, ../results.json (read through _results.py).

Run  python _build_stats.py  from docs/ (then _build_site.py as usual). Idempotent: rewrites the block between
<!-- stats:start --> and <!-- stats:end -->, inserting it after <main> the first time, and adds the jump link.

Categories are the ledger's own sections, one per outcome method (docs/_methods.py, George Lasry's categories):
  ct, extpt, adjpt   the key recovered here: ciphertext-only, from external plaintext, from adjacent plaintext
  extkey, known      an existing key applied: one matched here from elsewhere, or one already identified
  deciph             an existing complete decipherment transcribed and checked
  notsolved, na      attempted without result; not a cipher or not reachable
  active             ### In progress
Every number on the page is derived here, nothing is typed in. The unit is the ledger entry; _counts.py holds the units
and says how much of each entry was read.
Overrides: rows whose target text matches OVERRIDE are moved (none at present).
"""
import json, re, pathlib, html, datetime, hashlib
from bisect import bisect_right

HERE = pathlib.Path(__file__).parent
INDEX = HERE / 'index.html'
YEAR_NOW = datetime.date.today().year

import sys; sys.path.insert(0, str(HERE))
import _methods as M
SECTIONS = [(M.KEY[m], M.SECTION[m]) for m in M.METHODS] + [('active', '### In progress')]
# Rows whose date carries no year but can be bracketed: placed at the latest possible year. Egmond: to the grand maître (Montmorency, from 1526); Charles died June 1538.
YEAR_BRACKET = {'Charles of Egmond': 1537}
OFF_TIMELINE = ('Kaliningrad bottle post',)  # counted in the ledger, not drawn on the timeline (BC/BCE rows are left off by parse_year)
OVERRIDE = {}  # ledger row text -> category, for rows filed in a table that does not match their outcome
LABEL = {M.KEY[m]: M.LABEL[m] for m in M.METHODS}
LABEL.update(na='not a cipher or not reachable', active='in progress')
COLOR = {  # CSS variables from style.css
    # one hue per family (key recovered, existing key or decipherment, not solved), a step of it per method: --m-* in style.css
    'ct': 'var(--m-ct)', 'extpt': 'var(--m-extpt)', 'adjpt': 'var(--m-adjpt)',
    'extkey': 'var(--m-extkey)', 'known': 'var(--m-known)', 'deciph': 'var(--m-deciph)',
    'notsolved': 'var(--m-notsolved)', 'na': 'var(--m-na)', 'active': 'var(--m-active)',
}

def parse_year(s):
    """The year a Date cell puts an entry at on the timeline, or None. A number that is not the document's year is passed
    over: a shelfmark ("Arabe 2702: 16th century"), the year a thing was found, a year of publication in brackets."""
    s = s.strip()
    if re.search(r'\bBC(E)?\b', s):
        return None                                       # Linear A, Indus: off the 1400-2000 timeline
    s = re.sub(r'\bfound (in )?\d{4}\b', '', s)
    if re.search(r'\d{2}th c', s):                         # a century is given: a shelfmark or a citation is not the date
        s = re.sub(r'\b[A-Z][\w.-]* \d{4}\b(?=:|\))|\b\d{3,4} A?H\b', '', s)
    century = re.search(r'(\d{2})th c', s)
    m = re.search(r'(\d{4})', s)
    if m and int(m.group(1)) <= YEAR_NOW and not (century and century.start() < m.start() and ':' in s[:century.start()]):
        y = int(m.group(1))
        return y + 5 if re.search(r'\d{4}s', s) else y     # "c.1950s" -> 1955
    if century:
        return (int(century.group(1)) - 1) * 100 + 50     # "17th c." -> 1650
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
    import _counts as CN
    items = []
    rows = CN.entries()
    for cat, head in SECTIONS:
        for r in rows:
            if r['key'] != cat:
                continue
            cols, cells = r['columns'], r['cells']
            name, date = strip_md(cells[0]), cells[1]
            c = cat
            for key, dest in OVERRIDE.items():
                if key in name:
                    c = dest
            m = re.search(r'write-up\]\((?:https://(?:cyphersolver\.com|dbourdeau\.github\.io/cyphersolver)/)?([\w.-]+\.html)\)', cells[-1])   # either address of the site
            note = strip_md(cells[-2]) if len(cells) >= 4 else ''
            head2 = cols[-2] if len(cols) >= 4 else ''
            when = strip_md(cells[2]) if len(cells) >= 5 else ''
            folders = r['folders']
            items.append(dict(key=r['key'], read=r['read'], name=name, folders=folders, outside=outside(folders), date=date.strip(), year=parse_year(date) or next((y for k, y in YEAR_BRACKET.items() if name.startswith(k)), None), cat=c, note=note,
                              notehead=head2, when=when, whenhead=cols[2] if len(cols) >= 5 else '',
                              href=m.group(1) if m else ''))
    return items

# The three lanes of the chart and the three columns of its key: (key, methods in stacking order from the axis, name)
FAMILIES = [('key', ('ct', 'extpt', 'adjpt'), 'Key recovered'),
            ('ext', ('extkey', 'known', 'deciph'), 'Existing key or decipherment used'),
            ('no', ('notsolved', 'active', 'na'), 'Not solved, open or not a cipher')]
ORDER = [c for _, cats, _ in FAMILIES for c in cats]
LANE = {c: k for k, cats, _ in FAMILIES for c in cats}
SCALE0 = 1400                     # decades are drawn to scale from here; the few earlier entries share one panel

def on_timeline(items):
    return [it for it in items if it['year'] and not it['name'].startswith(OFF_TIMELINE)]

def loosely_dated(it):
    """The year was read off a century or a decade ("16th century", "c.1950s"), so the entry sits at its middle."""
    return str(it['year']) not in it['date'] and not any(it['name'].startswith(k) for k in YEAR_BRACKET)

def timeline_svg(items):
    """One dot per entry on an even time axis. Every decade is a stack two dots wide: keys recovered rise from the axis,
    entries that used an existing key or decipherment hang below it, the rest stand in a strip of their own underneath.
    Within a stack the methods run in ORDER from the axis outward, so each forms one block of its colour."""
    dated = on_timeline(items)
    companions = {'ljs51-tree-script.html': '63v.trees', 'ljs51f48r.html': '48r.8',
                  'qaysarani1350.html': '106v.6'}
    def folio_order(item):
        folio = companions.get(item['href'], item['href'].removeprefix('ljs51-cipher-'))
        number, side, entry = re.match(r'(\d+)([rv])[.-](\d+|trees)', folio).groups()
        return int(number), side, int(entry) if entry.isdigit() else float('inf')
    is_ljs = lambda it: it['href'].startswith('ljs51-cipher-') or it['href'] in companions
    W, PITCH, R, COLS = 1200, 7.2, 3.1, 2
    LJS_COLS, EARLY_COLS = 13, 3
    x_early, x_ljs = 18, 18 + EARLY_COLS * PITCH + 13       # left edges of the two stacks in the early panel
    panel_r = x_ljs + LJS_COLS * PITCH + 10
    x0, x1 = panel_r + 34, W - 34                           # the scaled axis, SCALE0 to 2000
    dw = (x1 - x0) / ((2000 - SCALE0) / 10)
    X = lambda y: x0 + (y - SCALE0) / 10 * dw
    # bins: label -> (left edge of the stack, columns); an entry's bin is LJS 51, "before 1400" or its decade
    bins = {'early': (x_early, EARLY_COLS), 'ljs51': (x_ljs, LJS_COLS)}
    for d in range(SCALE0, 2000, 10):
        bins[f'{d}s'] = (X(d) + (dw - COLS * PITCH) / 2, COLS)
    def bin_of(it):
        return 'ljs51' if is_ljs(it) else 'early' if it['year'] < SCALE0 else f"{it['year'] // 10 * 10}s"
    stacks = {}
    for it in dated:
        stacks.setdefault((LANE[it['cat']], bin_of(it)), []).append(it)
    for (_, b), its in stacks.items():
        its.sort(key=lambda it: (ORDER.index(it['cat']), folio_order(it) if b == 'ljs51' else (it['year'],), it['name']))
    rows = lambda lane: max((-(-len(v) // bins[b][1]) for (l, b), v in stacks.items() if l == lane), default=0)
    BAND = 34                                               # the axis band between the two lanes, with the years in it
    top = 30
    base_up = top + rows('key') * PITCH + 4                 # baseline of the upper lane
    base_down = base_up + BAND
    base_no = base_down + rows('ext') * PITCH + 46 + rows('no') * PITCH
    H = round(base_no + 28)
    e = lambda v: html.escape(str(v), quote=True)
    n_lane = {k: sum(1 for it in dated if LANE[it['cat']] == k) for k, _, _ in FAMILIES}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" class="tl" viewBox="0 0 {W} {H}" role="group" preserveAspectRatio="xMidYMid meet" '
           f'aria-label="{len(dated)} entries by decade: {n_lane["key"]} with the key recovered above the axis, {n_lane["ext"]} that used an existing key or decipherment below it, '
           f'{n_lane["no"]} others in a strip underneath. Arrow keys move between entries, Enter opens one.">']
    # the panel for everything before the scaled axis starts
    out.append(f'<rect class="early" x="6" y="{top - 22}" width="{panel_r - 6:.1f}" height="{H - top + 14}" rx="8"/>')
    out.append(f'<text class="cap" x="16" y="{top - 3}">Before {SCALE0}</text>')
    # count lines: each row of a decade is two entries
    for lane, base, sign in (('key', base_up, -1), ('ext', base_down, 1)):
        most = max(len(v) for (l, b), v in stacks.items() if l == lane and b not in ('early', 'ljs51'))
        for k in range(20, most + 1, 20):
            y = base + sign * (k / COLS * PITCH + .5)
            out.append(f'<line class="grid" x1="{x0:.1f}" y1="{y:.1f}" x2="{x1:.1f}" y2="{y:.1f}"/><text class="tick" x="{x1 + 6:.1f}" y="{y + 4:.1f}">{k}</text>')
    for c in range(SCALE0, 2001, 100):                      # centuries: a hairline through the lanes, the year in the band
        x = X(c)
        out.append(f'<line class="cent" x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{base_up + 5:.1f}"/><line class="cent" x1="{x:.1f}" y1="{base_down - 5:.1f}" x2="{x:.1f}" y2="{base_no}"/>')
        out.append(f'<text class="yr" x="{x:.1f}" y="{base_up + BAND / 2 + 5:.1f}" text-anchor="middle">{c}</text>')
    for base in (base_up, base_down, base_no):
        out.append(f'<line class="axis" x1="{x0:.1f}" y1="{base:.1f}" x2="{x1:.1f}" y2="{base:.1f}"/><line class="axis" x1="14" y1="{base:.1f}" x2="{panel_r - 8:.1f}" y2="{base:.1f}"/>')
    # lane names, in the empty early decades of each lane
    n_all = {k: sum(1 for it in items if LANE[it['cat']] == k) for k, _, _ in FAMILIES}
    name = {k: v for k, _, v in FAMILIES}
    lx = x0 + 12
    out.append(f'<text class="lane" x="{lx:.1f}" y="{top + 16}">{name["key"]}</text>')
    ext_y = base_down + rows('ext') * PITCH - 6
    out.append(f'<text class="lane" x="{lx:.1f}" y="{ext_y:.1f}">{name["ext"]}</text>')
    out.append(f'<text class="lane" x="{lx:.1f}" y="{base_no - rows("no") * PITCH - 6:.1f}">{name["no"]}</text>')
    out.append(f'<a class="cap" href="ljs51corpus.html"><text x="{x_ljs:.1f}" y="{base_up + 14.5:.1f}">LJS 51<tspan class="more"> casebook</tspan></text><text x="{x_ljs:.1f}" y="{base_up + 28.5:.1f}">c. 1330–1361</text></a>')
    # the tallest decades of each lane carry their count
    for lane, base, sign in (('key', base_up, -1), ('ext', base_down, 1)):
        dec = {b: len(v) for (l, b), v in stacks.items() if l == lane and b not in ('early', 'ljs51')}
        if not dec: continue
        most = max(dec.values())
        peaks = sorted(b for b in dec if dec[b] == most)
        depth = -(-most // COLS) * PITCH
        if lane == 'key':                                    # in words, in the empty space left of the first of them
            its = [it for b in peaks for it in stacks[lane, b]]
            lead = max(FAMILIES[0][1], key=lambda c: sum(it['cat'] == c for it in its))
            x, y = bins[peaks[0]][0] - 9, base - depth + 10
            out.append(f'<text class="peak" x="{x:.1f}" y="{y:.1f}" text-anchor="end">{" and ".join(peaks)}: {most}{" each" if len(peaks) > 1 else ""}</text>'
                       f'<text class="peak sub" x="{x:.1f}" y="{y + 17:.1f}" text-anchor="end">{sum(it["cat"] == lead for it in its)} of the {len(its)}: {LABEL[lead]}</text>')
        else:
            out.append(f'<text class="peak" x="{bins[peaks[0]][0] + COLS * PITCH / 2:.1f}" y="{base + depth + 15:.1f}" text-anchor="middle">{most}</text>')
    out.append(f'<g class="cursor" aria-hidden="true"><line class="cur-line" y1="{top - 6}" y2="{base_no}"/>'
               f'<rect class="cur-box" x="-24" y="{base_up + 7:.1f}" width="48" height="20" rx="4"/><text class="cur-yr" x="0" y="{base_up + BAND / 2 + 5:.1f}" text-anchor="middle"></text></g>')
    tip_data = []   # tooltip text, loaded by site.js from timeline.json so the drawing does not carry it per dot
    seq = {b: i for i, b in enumerate(bins)}
    for lane, base, sign in (('key', base_up, -1), ('ext', base_down, 1), ('no', base_no, -1)):
        for b in sorted((b for l, b in stacks if l == lane), key=seq.get):
            left, cols = bins[b]
            dots = []
            for i, it in enumerate(stacks[lane, b]):
                x, y = left + (i % cols + .5) * PITCH, base + sign * ((i // cols + .5) * PITCH + .5)
                n = len(tip_data)
                dot = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R}"/>'
                href = 'ljs51-tree-script.html#letter-sign-cipher' if it['href'] == 'ljs51-cipher-63v-1.html' else it['href']
                dots.append(f'<a class="pt m-{it["cat"]}" href="{e(href)}" tabindex="-1" data-i="{n}">{dot}</a>' if href
                            else f'<g class="pt m-{it["cat"]}" role="img" tabindex="-1" data-i="{n}">{dot}</g>')
                tip_data.append({'name': it['name'][:130], 'date': it['date'], 'note': it['note'][:230], 'notehead': it['notehead'], 'when': it['when'], 'whenhead': it['whenhead'],
                                 'label': LABEL[it['cat']], 'year': '1330–1361' if b == 'ljs51' else it['year'], 'read': it['read'] or ''})
            out.append(f'<g class="bin f-{lane}" data-bin="{b}" style="--i:{seq[b]}">{"".join(dots)}</g>')
    (HERE / 'timeline.json').write_text(json.dumps(tip_data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    out.append('</svg>')
    # The drawing is most of the page's weight and too small to use on a phone, so it lives in timeline.svg:
    # site.js fetches it into the wrapper on a screen wide enough to show it, and a phone gets century_mini() instead.
    svg = '\n'.join(out)
    (HERE / 'timeline.svg').write_text(svg, encoding='utf-8', newline='\n')
    stamp = hashlib.sha1(svg.encode('utf-8')).hexdigest()[:8]
    return ('<button type="button" class="tl-expand jsonly" aria-expanded="false" aria-controls="linked-timeline">Show clickable timeline</button>'
            f'<div id="linked-timeline" class="tlwrap" data-src="timeline.svg?v={stamp}"><div class="tlbox" style="aspect-ratio:{W}/{H}"></div><div class="tltip" role="tooltip" hidden></div></div>\n'
            '<noscript><style>.tlwrap{display:none}.tl-mini{display:flex}</style></noscript>')

CENTURIES = [('early', 'before 1400', '&lt;1400')] + [(f'{c}00s', f'{c}00s', f'{c}00s') for c in range(14, 20)]
century_key = lambda y: 'early' if y < 1400 else f'{y // 100}00s'

def method_key(items, attempted):
    """The chart's key, which is also its filter: one column per family, one bar per method, all bars on one scale."""
    n = {c: sum(1 for it in items if it['cat'] == c) for c in ORDER}
    top = max(n.values())
    pc = lambda k: f'{100 * k / attempted:.0f}%' if attempted else '0%'
    out = ['<div class="sb-key" role="group" aria-label="Entries by method; choose methods to filter the chart">']
    for fam, cats, name in FAMILIES:
        cats = [c for c in cats if n[c]]
        if not cats: continue
        total = sum(n[c] for c in cats)
        share = f' <small>{pc(total)}</small>' if fam != 'no' else ''
        out.append(f'<div class="kf f-{fam}"><button type="button" class="kh" data-cats="{" ".join(cats)}" aria-pressed="false"><b>{total}</b>{share}<span>{name}</span></button>')
        for c in cats:
            small = '' if c in ('active', 'na') else pc(n[c])
            out.append(f'<button type="button" class="lg m-{c}" data-cat="{c}" aria-pressed="false"><span class="nm">{LABEL[c]}</span><span class="n">{n[c]}</span><small>{small}</small>'
                       f'<i aria-hidden="true"><i style="width:{100 * n[c] / top:.1f}%"></i></i></button>')
        out.append('</div>')
    out.append('</div>')
    return '\n'.join(out)

def method_table(items):
    """The same counts as a table, century by method, for anyone the drawing does not serve."""
    drawn = {id(it) for it in on_timeline(items)}
    cols = [c for c in ORDER if any(it['cat'] == c for it in items)]
    groups = [(f'<a href="writeups.html#century={k}&amp;src=page">{name}</a>', [it for it in items if id(it) in drawn and century_key(it['year']) == k]) for k, name, _ in CENTURIES]
    groups.append(('no date, or off the axis', [it for it in items if id(it) not in drawn]))
    row = lambda head, its, tag='th': (f'<tr><th scope="row">{head}</th>' + ''.join(f'<td>{sum(1 for it in its if it["cat"] == c) or "–"}</td>' for c in cols) + f'<td><b>{len(its)}</b></td></tr>')
    return ('<details class="sb-table"><summary>The numbers as a table</summary><div class="sb-scroll" tabindex="0" role="region" aria-label="Entries by century and method"><table>'
            '<thead><tr><th scope="col">Century</th>' + ''.join(f'<th scope="col">{LABEL[c]}</th>' for c in cols) + '<th scope="col">all</th></tr></thead><tbody>'
            + ''.join(row(h, its) for h, its in groups if its) + '</tbody><tfoot>' + row('all entries', items) + '</tfoot></table></div></details>')

def century_mini(items):
    """The phone's stand-in for the timeline: one column per century, stacked by method, each a link to
    that century's write-ups (the keys are the Century filter's on writeups.html). The key above filters it too."""
    by = {k: [it for it in on_timeline(items) if century_key(it['year']) == k] for k, _, _ in CENTURIES}
    top = max(len(v) for v in by.values())
    out = [f'<div class="tl-mini" role="group" aria-label="Entries by century and method" data-top="{top}">']
    for k, name, label in CENTURIES:
        its = by[k]
        if not its: continue
        count = {c: sum(1 for it in its if it['cat'] == c) for c in ORDER}
        segs = ''.join(f'<i data-cat="{c}" data-n="{n}" style="flex:{n};background:{COLOR[c]}"></i>' for c, n in count.items() if n)
        said = ', '.join(f'{sum(count[c] for c in cats)} {what[0].lower() + what[1:]}' for _, cats, what in FAMILIES)
        out.append(f'<a href="writeups.html#century={k}&amp;src=page" aria-label="{name}: {len(its)} entries; {said}">'
                   f'<span class="tmb"><span class="n">{len(its)}</span><span class="col" style="--h:{100 * len(its) / top:.1f}">{segs}</span></span>'
                   f'<span class="c">{label}</span></a>')
    out.append('</div>')
    return '\n'.join(out)

def build(items):
    n = {c: sum(1 for it in items if it['cat'] == c) for c, _ in SECTIONS}
    total = len(items)
    attacked = total - n['na'] - n['active']
    unread = sum(it['read'] == 'none' for it in items)
    drawn = on_timeline(items)
    span = [it['year'] for it in drawn]
    loose = sum(map(loosely_dated, drawn))
    lines = []
    lines.append('<!-- stats:start -->')
    lines.append('<section class="scoreboard" id="scoreboard" aria-labelledby="sb-h">')
    lines.append('<h2 id="sb-h">Results so far</h2>')
    import _progress
    import _catalogue_page as C
    hero, details = _progress.render(items, _PROFILES, sum(map(C.is_open, C.DATA["entries"])))
    lines.append(details)
    lines.append('<h3 id="by-method">Results by method</h3>')
    lines.append(f'<p class="sb-lede">Of {attacked:,} entries attempted, {sum(n[c] for c in FAMILIES[0][1]):,} had their key recovered, {sum(n[c] for c in FAMILIES[1][1]):,} used an existing key or decipherment and {n["notsolved"]:,} are not solved. '
                 'The methods are defined in the <a href="glossary.html">glossary</a>. Choose any to filter the chart.</p>')
    lines.append('<div class="sb-chart">')      # a phone puts the drawing above the key
    lines.append(method_key(items, attacked))
    lines.append(f'<p class="sb-note lg-only">One dot is one entry, {min(span)}&ndash;{max(span)}, stacked by decade. Point at a dot for its story and click to read it. <button type="button" class="sb-all" hidden>Show all methods</button></p>')
    lines.append(f'<p class="sb-note sm-only">Entries by century, {min(span)}&ndash;{max(span)}. Tap a century for its write-ups. <button type="button" class="sb-all" hidden>Show all methods</button></p>')
    lines.append(timeline_svg(items))
    lines.append(century_mini(items))
    lines.append('</div>')
    lines.append(method_table(items))
    lines.append(f'<p class="sb-lede sb-count">The chart counts the {total:,} entries of the results ledger, not solves or messages: one entry can cover several messages. {n["na"]} turned out not to be ciphers or could not be reached and {n["active"]} are in progress; percentages are of the other {attacked:,}. In {unread} entries the key was recovered or matched but the text does not read. '
                 f'{total - len(drawn)} entries have no date or fall outside the axis and are not drawn, and {loose} dated only to a century or decade sit near its middle.</p>')
    lines.append(f'<p class="sb-foot">Counted from the <a href="https://github.com/dbourdeau/cyphersolver/blob/main/RESULTS.md">results tables</a> by <code>_build_stats.py</code>; regenerated {datetime.date.today():%d %B %Y}.</p>')
    lines.append('</section>')
    lines.append('<!-- stats:end -->')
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
    INDEX.write_text(s, encoding='utf-8', newline='\n')
    for c, _ in SECTIONS:
        print(f'{c:8s} {n[c]:3d}  ' + '; '.join(it['name'][:28] for it in items if it['cat'] == c))
    print('total', len(items), 'undated:', [it['name'] for it in items if not it['year']])

if __name__ == '__main__':
    main()
