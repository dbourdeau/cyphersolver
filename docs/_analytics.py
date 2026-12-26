"""Contributor analytics: the tiered badge cabinet, the activity calendar, the contribution mix, the century timeline and
the community dashboard on contributors.html.  Pure functions of the credits (_credits.py), the people-page context
(_people_pages.context) and the write-up pages; everything here is computed at build time and drawn as inline SVG/HTML.
One small shared script (TIP_JS) gives every mark with a data-tip attribute a hover/focus read-out.

Called by _people_pages.one_page (a person's page), _contributors_page.page (the dashboard, the table's mix, sparkline
and medal cells) and _contributors_page.leaderboard (the landing page's medal cells).  Added 9 Dec 2026.
"""
import html, collections, datetime, re
import _credits as CR
import _methods as M

e = lambda s: html.escape(str(s), quote=True)
START = '2026-09-01'                       # the work began in September 2026 (_contributors_page.START)
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def fd(d, year=False):
    try: dt = datetime.date.fromisoformat(d[:10])
    except (TypeError, ValueError): return ''
    return f'{dt.day} {MONTHS[dt.month - 1]}' + (f' {dt.year}' if year else '')


# ---- the contribution mix ----------------------------------------------------------------------------------------------
# Six groups of roles, in a fixed order; the colours are the .vchart slots, ordered so that no two neighbours are close
# (validated with the dataviz validator for both themes, 9 Dec 2026: green, orange, blue, amber, pink, then grey).
MIX = [('solve', 'Solutions', ('solution', 'new cipher with solution')),
       ('find', 'New ciphers', ('new cipher',)),
       ('check', 'Checks and key corrections', ('verification', 'key corrected')),
       ('scribe', 'Transcriptions, identifications, research', ('transcription', 'identification', 'historical research')),
       ('point', 'Pointers', ('pointer',)),
       ('built', 'Keys and earlier solutions used', ('key or decipherment used', 'prior solution'))]


def mix_counts(ent):
    """{group: number of targets with a credit of that group}."""
    per = collections.defaultdict(set)
    for f, c in ent['items']:
        for k, _, roles in MIX:
            if c['role'] in roles: per[k].add(f)
    return {k: len(per[k]) for k, _, _ in MIX}


def mix_bar(mc, cls='mixbar', legend=True, total_label='credits'):
    tot = sum(mc.values())
    if not tot: return ''
    segs = ''.join(f'<i class="mx-{k}" style="flex-grow:{mc[k]}" data-tip="{e(lab)}: {mc[k]:,}"></i>' for k, lab, _ in MIX if mc[k])
    leg = ''
    if legend:
        leg = '<ul class="mixleg">' + ''.join(f'<li><i class="mx-{k}"></i>{e(lab)} <b>{mc[k]:,}</b></li>' for k, lab, _ in MIX if mc[k]) + '</ul>'
    aria = '; '.join(f'{lab} {mc[k]}' for k, lab, _ in MIX if mc[k])
    return f'<div class="{cls}" role="img" aria-label="Contribution mix: {e(aria)}">{segs}</div>{leg}'


def mix_ring(mc, inner):
    """The contribution mix as a ring round the portrait: the same groups, order and colours as mix_bar."""
    tot = sum(mc.values())
    segs, at = [], 0.0
    if tot:
        # a sliver still has to be seen: every group present gets at least 1.6% of the ring
        ws = {k: max(1.6, 100 * mc[k] / tot) for k, _, _ in MIX if mc[k]}
        scale = 100 / sum(ws.values()); gap = 1.1 if len(ws) > 1 else 0
        for k, lab, _ in MIX:
            if not mc[k]: continue
            w = ws[k] * scale
            segs.append(f'<circle class="mx-{k}" cx="60" cy="60" r="56" pathLength="100" stroke-dasharray="{max(.4, w - gap):.2f} 100" '
                        f'stroke-dashoffset="{-at:.2f}" data-tip="{e(lab)}: {mc[k]:,}"/>')
            at += w
    aria = '; '.join(f'{lab} {mc[k]}' for k, lab, _ in MIX if mc[k])
    return (f'<div class="pring an"><svg viewBox="0 0 120 120" role="img" aria-label="Contribution mix: {e(aria) or "no credits yet"}">'
            f'<circle class="base" cx="60" cy="60" r="56"/>{"".join(segs)}</svg>{inner}</div>')


# ---- per-person figures ------------------------------------------------------------------------------------------------
def dated(p):
    """A page with a real year: an "undated" label carries a placeholder sort year, never a date to show."""
    y = (p or {}).get('y')
    return isinstance(y, (int, float)) and 0 < y < 2000 and 'undated' not in str((p or {}).get('year', '')).lower()


def century_of(y):
    return (int(y) - 1) // 100 + 1


def ordinal(n):
    return f'{n}{"th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")}'


def family(method):
    if method in M.KEY_RECOVERED: return 'key'
    if method in (M.EXT_KEY, M.KNOWN, M.DECIPH): return 'ext'
    if method == M.NOT: return 'no'
    return 'na'


FAMILY_LABEL = {'key': 'Key recovered here', 'ext': 'Existing key or decipherment applied', 'no': 'Not solved', 'na': 'Other'}


def weeks_of(days):
    """Sorted Monday dates of the weeks the days fall in."""
    return sorted({(datetime.date.fromisoformat(d) - datetime.timedelta(datetime.date.fromisoformat(d).weekday())).isoformat() for d in days})


def longest_streak(weeks):
    best = run = 0; prev = None
    for w in weeks:
        d = datetime.date.fromisoformat(w)
        run = run + 1 if prev and (d - prev).days == 7 else 1
        best = max(best, run); prev = d
    return best


def stats(w, ent, ctx, n_sol, n_new, n_chk, n_key, n_tr, n_ct, days, sol_targets=None):
    """The figures the badges and charts need for one person (or the lead). Languages and centuries count only the
    targets they solved (sol_targets), not every target they are credited on."""
    import _people_pages as PP
    profiles, pbf = ctx['profiles'], ctx['pages_by_folder']
    n_pt = sum(1 for f in ent['targets'] if any(c['role'] == 'pointer' for ff, c in ent['items'] if ff == f))
    langs = collections.Counter(l for f in (ent['targets'] if sol_targets is None else sol_targets) if (l := PP.lang_of(profiles.get(f) or {})))
    cents = collections.Counter(century_of(pbf[f]['y']) for f in (ent['targets'] if sol_targets is None else sol_targets) if dated(pbf.get(f)))
    weeks = weeks_of(days)
    return dict(pts=0, sol=n_sol, new=n_new, chk=n_chk, key=n_key, scribe=n_tr, ct=n_ct, pt=n_pt, langs=langs, cents=cents,
                n_lang=len(langs), n_cent=len(cents), weeks=len(weeks), streak=longest_streak(weeks), days=days,
                first=days[0] if days else None, targets=len(ent['targets']))


# ---- badges ------------------------------------------------------------------------------------------------------------
TIERS = ['Bronze', 'Silver', 'Gold', 'Diamond', 'Master']
NT = len(TIERS)
# (key, name, stat, unit singular/plural, thresholds for the five tiers, what it is for, glyph)
TRACKS = [
    ('scorer', 'High scorer', 'pts', ('point', 'points'), (10_000, 50_000, 100_000, 250_000, 500_000), 'leaderboard points: full solves weighted by method and ranking score, plus checks, new ciphers and other credits'),
    ('solver', 'Solver', 'sol', ('solution', 'solutions'), (1, 10, 50, 150, 400), 'targets with a solution credit'),
    ('breaker', 'Codebreaker', 'ct', ('key recovered', 'keys recovered'), (1, 5, 20, 50, 100), 'keys recovered by cryptanalysis (from the ciphertext alone, from adjacent plaintext or from external plaintext), on results they authored'),
    ('checker', 'Checker', 'chk', ('check', 'checks'), (1, 10, 50, 120, 300), 'independent checks of readings already here'),
    ('finder', 'Discoverer', 'new', ('new cipher', 'new ciphers'), (1, 5, 25, 60, 150), 'ciphers brought to the ledger'),
    ('smith', 'Keysmith', 'key', ('key correction', 'key corrections'), (1, 3, 10, 20, 40), 'values fixed in a key already published here'),
    ('scribe', 'Scribe', 'scribe', ('transcription or identification', 'transcriptions and identifications'), (1, 10, 50, 120, 300), 'transcriptions, and senders or dates identified'),
    ('scout', 'Pathfinder', 'pt', ('pointer', 'pointers'), (1, 5, 20, 40, 100), 'pointers to a source, a key or an edition'),
    ('polyglot', 'Polyglot', 'n_lang', ('language', 'languages'), (2, 3, 5, 8, 12), 'plaintext languages of the ciphers they solved'),
    ('chrono', 'Time traveller', 'n_cent', ('century', 'centuries'), (2, 3, 5, 7, 10), 'centuries of the dated ciphers they solved'),
    ('regular', 'Regular', 'weeks', ('active week', 'active weeks'), (2, 4, 8, 12, 26), 'weeks with at least one direct contribution'),
]
# 24x24 line glyphs, drawn in the medal's ink
GLYPH = {
    'scorer': '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4"/><path d="M12 13v4M8.5 20h7M10 17h4"/>',
    'solver': '<circle cx="8" cy="12" r="3.6"/><path d="M11.6 12H20M17 12v3M20 12v2.4"/>',
    'breaker': '<rect x="5.5" y="11" width="13" height="9" rx="1.6"/><path d="M8.5 11V8a3.5 3.5 0 0 1 6.8-1.2"/><path d="M12 14.6v2"/>',
    'checker': '<path d="M5 12.5l4.2 4.2L19 7"/>',
    'finder': '<circle cx="10.5" cy="10.5" r="5.5"/><path d="M14.6 14.6L20 20"/><path d="M10.5 8v5M8 10.5h5"/>',
    'smith': '<path d="M14.5 5.5a4 4 0 0 0 4.9 5L13 17a2.1 2.1 0 0 1-3-3l6.5-6.4a4 4 0 0 0-2-2.1z"/><path d="M9.5 14.5L5 19"/>',
    'scribe': '<path d="M19 5c-6 0-10 4-12 12l-1.5 2.5"/><path d="M19 5c0 5-3 8-8.5 9"/><path d="M5 20h8"/>',
    'scout': '<circle cx="12" cy="12" r="8"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    'polyglot': '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c2.6 2.4 2.6 13.6 0 16M12 4c-2.6 2.4-2.6 13.6 0 16"/>',
    'chrono': '<path d="M7 4h10M7 20h10M8 4c0 5 8 6 8 16M16 4c0 5-8 6-8 16"/>',
    'regular': '<path d="M12 3.5c3 3.6 6 6 6 10a6 6 0 0 1-12 0c0-2.6 1.4-4 2.6-6.2.9 1.6 1.9 2.6 3 2.7.4-2 .4-4-.6-6.5z"/>',
    # honours
    'top': '<path d="M12 4l2.4 5 5.4.6-4 3.7 1.1 5.3L12 16l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6z"/>',
    'pioneer': '<path d="M6 21V4M6 4h11l-2.5 4L17 12H6"/>',
    'oldest': '<path d="M5 20h14M6 20V9M18 20V9M10 20V9M14 20V9M4 9l8-5 8 5z"/>',
    'streak': '<path d="M13 3L6 13h5l-1 8 7-10h-5z"/>',
}


METAL = {1: ('#f0b98a', '#c8834f', '#7a3f18'), 2: ('#ffffff', '#cfd6dc', '#7f8a94'),
         3: ('#fff1b8', '#f2c45a', '#a87214'), 4: ('#f2fdff', '#8fdcf2', '#3a8fb4'), 5: ('#f3e3ff', '#a56bdc', '#4a1d86')}


def tier_of(v, th):
    return sum(v >= t for t in th)      # 0 = locked, 1..5


def medal(track, tier, size=56, cls='md'):
    """An SVG medal: a hexagon in the tier's metal (or a dashed outline when locked), the track's glyph and tier pips."""
    pips = ''.join(f'<circle cx="{32 - 6 * (tier - 1) / 2 + 6 * i:.1f}" cy="56.5" r="1.9"/>' for i in range(tier)) if tier else ''
    return (f'<svg class="{cls} t{tier}" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true">'
            + (f'<defs><linearGradient id="mdg{tier}" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="{METAL[tier][0]}"/>'
               f'<stop offset=".55" stop-color="{METAL[tier][1]}"/><stop offset="1" stop-color="{METAL[tier][2]}"/></linearGradient></defs>' if tier else '')
            + f'<path class="mo" d="M32 3l25 14.5v29L32 61 7 46.5v-29z"/><path class="mi" d="M32 9.5l19.4 11.2v22.6L32 54.5 12.6 43.3V20.7z"/>'
            f'<g class="mg" transform="translate(18 17) scale(1.17)">{GLYPH[track]}</g><g class="mp">{pips}</g></svg>')


def badges(st):
    """[(track, name, tier, value, unit, next threshold or None, thresholds, tip)] for every track."""
    out = []
    for key, name, stat, unit, th, tip in TRACKS:
        v = st.get(stat) or 0
        t = tier_of(v, th)
        out.append((key, name, t, v, unit, th[t] if t < NT else None, th, tip))
    return out


def cabinet_html(st, honours=()):
    """The badge cabinet: earned tracks first (highest tier first), then the locked ones, then the honours."""
    bs = badges(st)
    earned = sorted([b for b in bs if b[2]], key=lambda b: (-b[2], TRACKS.index(next(t for t in TRACKS if t[0] == b[0]))))
    locked = [b for b in bs if not b[2]]
    lis = []
    for key, name, t, v, unit, nxt, th, tip in earned:
        u = unit[0] if v == 1 else unit[1]
        if t == NT:
            pb, nx = 100, f'Top tier. Master from {th[NT - 2]:,}'
        else:
            lo = th[t - 1] if t else 0
            pb = round(100 * (v - lo) / max(1, nxt - lo))
            nx = f'{nxt - v:,} more for {TIERS[t]}' if t else f'{nxt:,} {unit[0] if nxt == 1 else unit[1]} to unlock'
        tier_lab = TIERS[t - 1] if t else 'Locked'
        lis.append(f'<li class="bd t{t}" tabindex="0" data-tip="{e(name)}: {e(tip)}. Tiers at {", ".join(f"{x:,}" for x in th)}.">'
                   f'{medal(key, t)}<div><p class="bn">{e(name)} <span class="btier">{tier_lab}</span></p>'
                   f'<p class="bv">{v:,} {e(u)}</p><p class="bp"><i style="width:{max(0, min(100, pb))}%"></i></p><p class="bx">{e(nx)}</p></div></li>')
    hon = ''.join(f'<li class="hn" tabindex="0" data-tip="{e(tip)}">{medal(g, 3, 40, "md hm-" + g)}<div><p class="bn">{t}</p><p class="bv">{s}</p></div></li>'
                  for g, t, s, tip in honours)
    lock = ''.join(f'<li tabindex="0" data-tip="{e(name)}: {e(tip)}. Tiers at {", ".join(f"{x:,}" for x in th)}.">{medal(key, 0, 30)}'
                   f'<span><b>{e(name)}</b> {nxt:,} {e(unit[0] if nxt == 1 else unit[1])}</span></li>' for key, name, t, v, unit, nxt, th, tip in locked)
    n = len(earned); pts = sum(b[2] for b in earned)
    head = (f'<div class="cab-h"><p><b>{n}</b> of {len(TRACKS)} badges earned <span class="cmuted">&middot; {pts} of {NT * len(TRACKS)} tiers</span></p>'
            f'<p class="cab-leg">' + ''.join(f'<span>{medal("top", i + 1, 18, "md")}{TIERS[i]}</span>' for i in range(NT)) + '</p></div>')
    return (head + (f'<ul class="honours">{hon}</ul>' if hon else '') + (f'<ul class="cabinet">{"".join(lis)}</ul>' if lis else '')
            + (f'<details class="lock-h"><summary>Still to earn</summary><ul class="locked">{lock}</ul></details>' if lock else ''))


def medal_strip(st, n=4, size=22):
    """The person's highest-tier medals, small, for a table cell."""
    bs = sorted([b for b in badges(st) if b[2]], key=lambda b: -b[2])[:n]
    more = sum(1 for b in badges(st) if b[2]) - len(bs)
    return ('<span class="mstrip">' + ''.join(f'<span data-tip="{e(b[1])} &middot; {TIERS[b[2] - 1]} ({b[3]:,} {e(b[4][0] if b[3] == 1 else b[4][1])})">{medal(b[0], b[2], size, "md")}</span>' for b in bs)
            + (f'<span class="more">+{more}</span>' if more > 0 else '') + '</span>') if bs else '&middot;'


# ---- activity calendar -------------------------------------------------------------------------------------------------
def heatmap(days, today, start=START, label='direct contributions', big=False):
    """A week-by-weekday calendar of the days, Monday on top, in one hue from light to dark (five steps)."""
    cnt = collections.Counter(days)
    d0 = datetime.date.fromisoformat(start); d0 -= datetime.timedelta(d0.weekday())
    d1 = datetime.date.fromisoformat(today)
    nweeks = (d1 - d0).days // 7 + 1
    cs = 22 if big else 14; gap = 3; L, T = 30, 18
    W, H = L + nweeks * (cs + gap), T + 7 * (cs + gap) + 2
    vals = sorted(v for v in cnt.values() if v)
    q = [vals[min(len(vals) - 1, int(len(vals) * p))] for p in (.25, .5, .8)] if vals else [1, 2, 3]
    lvl = lambda v: 0 if not v else 1 + sum(v > x for x in q)
    cells, mlabs, lastm, lastwk = [], [], None, -9
    for wk in range(nweeks):
        for dw in range(7):
            d = d0 + datetime.timedelta(wk * 7 + dw)
            if d > d1: break
            iso = d.isoformat(); v = cnt.get(iso, 0)
            x, y = L + wk * (cs + gap), T + dw * (cs + gap)
            cells.append(f'<rect class="h{lvl(v)}" x="{x}" y="{y}" width="{cs}" height="{cs}" rx="3" data-tip="{fd(iso, True)}: {v or "no"} {label if v != 1 else label.rstrip("s")}"/>')
        m = (d0 + datetime.timedelta(wk * 7)).month
        if m != lastm:
            if wk - lastwk >= 3: mlabs.append(f'<text x="{L + wk * (cs + gap)}" y="11">{MONTHS[m - 1]}</text>'); lastwk = wk
            lastm = m
    wl = ''.join(f'<text x="{L - 6}" y="{T + i * (cs + gap) + cs - 3}" text-anchor="end">{n}</text>' for i, n in ((0, 'Mon'), (2, 'Wed'), (4, 'Fri')))
    tot = sum(cnt.values()); act = sum(1 for v in cnt.values() if v)
    busiest = max(cnt.items(), key=lambda kv: (kv[1], kv[0])) if cnt else None
    leg = ('<p class="hm-leg"><span>Less</span>' + ''.join(f'<i class="h{i}"></i>' for i in range(5)) + '<span>More</span></p>')
    note = (f'<p class="hm-sum"><b>{tot:,}</b> {label} on <b>{act}</b> days'
            + (f' &middot; busiest day {fd(busiest[0], True)} with <b>{busiest[1]}</b>' if busiest else '') + '</p>')
    return (f'<div class="hmap">{note}<div class="hm-scroll"><svg class="hm" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="Calendar of {label}: {tot} on {act} days">{"".join(mlabs)}{wl}{"".join(cells)}</svg></div>{leg}</div>')


def sparkline(days, today, n=12):
    """The last n weeks as tiny bars."""
    d1 = datetime.date.fromisoformat(today); d1 -= datetime.timedelta(d1.weekday())
    ws = [(d1 - datetime.timedelta(7 * i)).isoformat() for i in reversed(range(n))]
    c = collections.Counter(weeks_of_each(days))
    vs = [c.get(w, 0) for w in ws]; top = max(vs) or 1
    bars = ''.join(f'<rect x="{i * 6}" y="{18 - max(1.5, 16 * v / top) if v else 17:.1f}" width="4" height="{max(1.5, 16 * v / top) if v else 1:.1f}" rx="1" class="{"on" if v else "off"}"/>' for i, v in enumerate(vs))
    return f'<svg class="spark" viewBox="0 0 {n * 6} 18" width="{n * 6}" height="18" data-tip="Last {n} weeks: {sum(vs)} direct contributions" role="img" aria-label="Last {n} weeks: {sum(vs)} direct contributions">{bars}</svg>'


def weeks_of_each(days):
    for d in days:
        dt = datetime.date.fromisoformat(d)
        yield (dt - datetime.timedelta(dt.weekday())).isoformat()


# ---- the timeline of their ciphers -----------------------------------------------------------------------------------
MAX_STACK = 24        # dots piled higher than this make the chart taller than a screen: bars by decade instead


def timeline_bars(pts, pbf, lo, hi, w=900, H0=250):
    """The timeline for someone with hundreds of targets: one stacked bar per decade (or 25 years on a long axis)."""
    L, R, T = 40, 12, 22
    # a handful of much older ciphers would leave most of the axis empty: pool them in one bar on the left
    ys, early = [y for y, _ in pts], []
    cut = int(ys[len(ys) // 50] // 100 * 100)
    if cut - lo >= 300:
        early, pts, lo = [p for p in pts if p[0] < cut], [p for p in pts if p[0] >= cut], cut
        L += 58
    bw = 10 if hi - lo <= 1000 else 25
    pw, base, L0 = w - L - R, T + H0, 40
    X = lambda y: L + pw * (y - lo) / (hi - lo)
    bins = collections.defaultdict(collections.Counter)
    for y, f in pts: bins[int(y // bw * bw)][family(pbf[f].get('method'))] += 1
    if early: bins['early'] = collections.Counter(family(pbf[f].get('method')) for _, f in early)
    top = max(sum(c.values()) for c in bins.values())
    step = next(s for s in (5, 10, 20, 25, 50, 100, 200, 500, 1000) if top / s <= 5)
    ymax = -(-top // step) * step
    U = H0 / ymax
    out = ''.join(f'<line class="grid" x1="{L0}" x2="{L + pw}" y1="{base - v * U:.1f}" y2="{base - v * U:.1f}"/>'
                  f'<text x="{L0 - 7}" y="{base - v * U + 4:.1f}" text-anchor="end">{v}</text>' for v in range(0, ymax + 1, step))
    BW = pw * bw / (hi - lo)
    for b in sorted(bins, key=lambda b: -1 if b == 'early' else b):
        c, y = bins[b], base
        x0 = L0 + 16 if b == 'early' else X(b)
        n = sum(c.values())
        tip = f'Before {lo}' if b == 'early' else f'{b}s' if bw == 10 else f'{b}\u2013{b + bw - 1}'
        tip += f': {n} cipher{"s" if n != 1 else ""} \u00b7 ' + ', '.join(f'{FAMILY_LABEL[k].lower()} {c[k]}' for k in ('key', 'ext', 'no', 'na') if c[k])
        rects = ''
        for k in ('key', 'ext', 'no', 'na'):
            if not c[k]: continue
            h = max(1.5, c[k] * U); y -= h
            rects += f'<rect class="tf-{k}" x="{x0 + .8:.1f}" y="{y:.1f}" width="{max(2, BW - 1.6):.1f}" height="{h:.1f}"/>'
        lab = f'<text class="lab" x="{x0 + BW / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle">{n}</text>' if n == top else ''
        out += f'<g class="tb" data-tip="{e(tip)}"><rect class="hit" x="{x0:.1f}" y="{T}" width="{BW:.1f}" height="{H0}"/>{rects}{lab}</g>'
    tick = 100 if hi - lo <= 1000 else 200 if hi - lo <= 1800 else 500
    out += ''.join(f'<line class="axis" x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{base}" y2="{base + 5}"/><text x="{X(v):.1f}" y="{base + 19}" text-anchor="middle">{v}</text>'
                   for v in range(int(lo), int(hi) + 1, tick))
    if early: out += f'<text x="{L0 + 16 + BW / 2:.1f}" y="{base + 19}" text-anchor="middle">earlier</text>'
    pts = early + pts
    famc = collections.Counter(family(pbf[f].get('method')) for _, f in pts)
    leg = '<ul class="mixleg">' + ''.join(f'<li><i class="tf-{k}"></i>{FAMILY_LABEL[k]} <b>{famc[k]}</b></li>' for k in ('key', 'ext', 'no', 'na') if famc[k]) + '</ul>'
    return (f'<div class="tline"><div class="hm-scroll"><svg class="tlsvg" viewBox="0 0 {w} {base + 26}" role="img" aria-label="{len(pts)} dated targets from {int(ys[0])} to {int(hi)}, by {"decade" if bw == 10 else "quarter century"}">'
            f'{out}<line class="axis" x1="{L0}" x2="{L + pw}" y1="{base}" y2="{base}"/></svg></div>{leg}</div>')


def timeline(folders, pbf, w=900):
    """Each dated target as a dot on a time axis, stacked where they crowd, coloured by how its text was obtained."""
    pts = sorted(((pbf[f]['y'], f) for f in folders if dated(pbf.get(f))), key=lambda t: t[0])
    if len(pts) < 2: return ''
    ys = [y for y, _ in pts]
    lo, hi = (min(ys) // 100) * 100, -(-max(ys) // 100) * 100
    if hi - lo < 200: hi = lo + 200
    L, R, r = 20, 20, 4.6
    pw = w - L - R
    X = lambda y: L + pw * (y - lo) / (hi - lo)
    cols = collections.defaultdict(int); dots = []
    step = 2 * r + 1.2
    for y, f in pts:
        b = round(X(y) / step)
        k = cols[b]; cols[b] += 1
        dots.append((b * step, k, f))
    top = max(k for _, k, _ in dots) + 1
    if top > MAX_STACK: return timeline_bars(pts, pbf, lo, hi, w)
    H0 = 26 + top * step
    H = H0 + 30
    base = H0
    circles = []
    for x, k, f in dots:
        p = pbf[f]; fam = family(p.get('method'))
        t = re.sub(r'<[^>]+>', '', p.get('title', f))
        circles.append(f'<a href="{p["slug"]}.html"><circle class="tf-{fam}" cx="{x:.1f}" cy="{base - r - k * step:.1f}" r="{r}" '
                       f'data-tip="{e(html.unescape(t))} &middot; {e(html.unescape(str(p.get("year", ""))))} &middot; {e(FAMILY_LABEL[fam])}"/></a>')
    ticks = ''
    span = hi - lo; tick = 100 if span <= 800 else 200 if span <= 1600 else 500
    for yv in range(int(lo), int(hi) + 1, tick):
        ticks += (f'<line class="axis" x1="{X(yv):.1f}" x2="{X(yv):.1f}" y1="{base + 2}" y2="{base + 7}"/>'
                  f'<text x="{X(yv):.1f}" y="{base + 21}" text-anchor="middle">{yv}</text>')
    famc = collections.Counter(family(pbf[f].get('method')) for _, _, f in dots)
    leg = '<ul class="mixleg">' + ''.join(f'<li><i class="tf-{k}"></i>{FAMILY_LABEL[k]} <b>{famc[k]}</b></li>' for k in ('key', 'ext', 'no', 'na') if famc[k]) + '</ul>'
    return (f'<div class="tline"><div class="hm-scroll"><svg class="tlsvg" viewBox="0 0 {w} {H}" role="img" aria-label="{len(dots)} dated targets from {int(lo)} to {int(hi)}">'
            f'<line class="axis" x1="{L}" x2="{L + pw}" y1="{base + 2}" y2="{base + 2}"/>{ticks}{"".join(circles)}</svg></div>{leg}</div>')


def hbars(rows, unit='', cls='hbars', maxn=10):
    """A single-series horizontal bar list: [(label, value, tip?)]."""
    rows = rows[:maxn]
    if not rows: return ''
    top = max(v for _, v, *_ in rows) or 1
    return (f'<ul class="{cls}">' + ''.join(
        f'<li data-tip="{e(r[2] if len(r) > 2 else f"{r[0]}: {r[1]:,} {unit}")}"><span class="hl">{e(r[0])}</span>'
        f'<span class="hb"><i style="width:{max(1.5, 100 * r[1] / top):.1f}%"></i></span><b>{r[1]:,}</b></li>' for r in rows) + '</ul>')


# ---- the community dashboard ---------------------------------------------------------------------------------------
def weekly_chart(days, firsts, today, W=520, H=250):
    """Direct contributions per week (bars), and below it a second chart of the contributors so far (one axis each)."""
    d0 = datetime.date.fromisoformat(START); d0 -= datetime.timedelta(d0.weekday())
    d1 = datetime.date.fromisoformat(today)
    ws = [(d0 + datetime.timedelta(7 * i)).isoformat() for i in range((d1 - d0).days // 7 + 1)]
    c = collections.Counter(weeks_of_each(days)); fc = collections.Counter(weeks_of_each(firsts))
    vals = [c.get(w, 0) for w in ws]
    cum, t = [], 0
    for w in ws: t += fc.get(w, 0); cum.append(t)
    n = len(ws)

    def nice(v):
        for s in (5, 10, 20, 25, 50, 100, 200, 250, 500):
            if v / s <= 5: return s, -(-v // s) * s
        return 1000, -(-v // 1000) * 1000

    def frame(top, step, L=40, R=16, T=14, B=26):
        pw, ph = W - L - R, H - T - B
        Y = lambda v: T + ph * (1 - v / top)
        g = ''.join(f'<line class="grid" x1="{L}" x2="{L + pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/><text x="{L - 7}" y="{Y(v) + 4:.1f}" text-anchor="end">{v}</text>'
                    for v in range(0, top + 1, step))
        return L, pw, ph, T, Y, g

    s1, top1 = nice(max(vals) or 1)
    L, pw, ph, T, Y, g = frame(top1, s1)
    bw = pw / n
    xl = ''.join(f'<text x="{L + bw * (i + .5):.1f}" y="{H - 8}" text-anchor="middle">{fd(ws[i])}</text>' for i in range(0, n, max(1, n // 8)))
    bars = ''.join(f'<g class="pt" data-tip="Week of {fd(ws[i], True)}: {v} direct contributions"><rect class="hit" x="{L + bw * i:.1f}" y="{T}" width="{bw:.1f}" height="{ph}"/>'
                   f'<rect class="s3" x="{L + bw * i + bw * .14:.1f}" y="{Y(v):.1f}" width="{bw * .72:.1f}" height="{max(0, ph + T - Y(v)):.1f}" rx="3"/></g>' for i, v in enumerate(vals) if v)
    best = max(range(n), key=lambda i: vals[i])
    bl = f'<text class="lab" x="{L + bw * (best + .5):.1f}" y="{Y(vals[best]) - 6:.1f}" text-anchor="middle">{vals[best]}</text>'
    svg1 = (f'<svg class="vchart wk" viewBox="0 0 {W} {H}" role="img" aria-label="Direct contributions per week; the busiest week, {fd(ws[best], True)}, had {vals[best]}">'
            f'{g}{xl}{bars}{bl}</svg>')
    s2, top2 = nice(cum[-1] or 1)
    L, pw, ph, T, Y, g = frame(top2, s2)
    X = lambda i: L + pw * i / max(1, n - 1)
    path = ' L'.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(cum))
    area = f'M{X(0):.1f},{Y(0):.1f} L{path} L{X(n - 1):.1f},{Y(0):.1f}Z'
    xl2 = ''.join(f'<text x="{X(i):.1f}" y="{H - 8}" text-anchor="middle">{fd(ws[i])}</text>' for i in range(0, n, max(1, n // 8)))
    pts = ''.join(f'<g class="pt" data-tip="By the week of {fd(ws[i], True)}: {v} contributors (+{fc.get(ws[i], 0)} new)"><rect class="hit" x="{X(i) - pw / n / 2:.1f}" y="{T}" width="{pw / n:.1f}" height="{ph}"/>'
                  f'<circle class="s1" cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4"/></g>' for i, v in enumerate(cum))
    endl = f'<text class="lab" x="{X(n - 1) - 8:.1f}" y="{Y(cum[-1]) - 10:.1f}" text-anchor="end">{cum[-1]} contributors</text>'
    svg2 = (f'<svg class="vchart wk" viewBox="0 0 {W} {H}" role="img" aria-label="Contributors so far, by week: {cum[-1]} by {fd(today, True)}">'
            f'{g}{xl2}<path class="grow-a" d="{area}"/><path class="line s1" d="M{path}" style="fill:none"/>{pts}{endl}</svg>')
    return svg1, svg2


def podium(top3, reg, sts, href, avatar):
    order = [1, 0, 2]          # second, first, third
    out = []
    for i in order:
        if i >= len(top3): continue
        w, ent = top3[i]; c = reg[w]; st = sts[w]
        mc = mix_counts(ent)
        lead = max((k for k, _, _ in MIX[:5]), key=lambda k: mc[k])
        lab = dict((k, l) for k, l, _ in MIX)[lead]
        out.append(f'<a class="pod p{i + 1}" href="{href(w)}"><span class="pr">{i + 1}</span>{avatar(c, 72 if i == 0 else 60, "pav")}'
                   f'<b>{e(c["name"])}</b><span class="pn">{st.get("pts", 0):,} points</span><span class="pm">mostly {e(lab.lower())}</span>'
                   f'{medal_strip(st, 3, 20)}<span class="pstep"></span></a>')
    return '<div class="podium">' + ''.join(out) + '</div>'


def badge_hall(sts, reg, href, avatar):
    """Per track: how many people hold each tier, and the faces at the highest tier anyone holds."""
    rows = []
    for key, name, stat, unit, th, tip in TRACKS:
        tiers = collections.Counter(tier_of(st.get(stat) or 0, th) for st in sts.values())
        hi = max((t for t in tiers if t), default=0)
        holders = sorted([w for w, st in sts.items() if tier_of(st.get(stat) or 0, th) == hi and hi], key=lambda w: -(sts[w].get(stat) or 0))
        faces = ''.join(f'<a href="{href(w)}" data-tip="{e(reg[w]["name"])}: {sts[w].get(stat):,} {e(unit[1])}">{avatar(reg[w], 26)}</a>' for w in holders[:6])
        more = f'<span class="more">+{len(holders) - 6}</span>' if len(holders) > 6 else ''
        cells = ''.join(f'<td class="n tc{t}">{tiers.get(t, 0) or "&middot;"}</td>' for t in (1, 2, 3, 4))
        rows.append(f'<tr><td class="bh-n">{medal(key, max(1, hi), 30, "md")}<span><b>{e(name)}</b><i>{e(tip)}; tiers at {", ".join(f"{x:,}" for x in th)}</i></span></td>{cells}'
                    f'<td class="bh-f">{faces}{more}</td></tr>')
    head = '<tr><th>Badge</th>' + ''.join(f'<th class="n">{medal("top", i + 1, 16, "md")} {TIERS[i]}</th>' for i in range(NT)) + '<th>Top holders</th></tr>'
    return f'<div class="tw"><table class="ctable bhall"><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table></div>'


def dashboard(ctx, sts, today, reg, href, avatar, model_counts):
    """The "At a glance" section of contributors.html."""
    ranked = ctx['ranked']
    alld = [d for w, _ in ranked for d in sts[w]['days']]
    firsts = [sts[w]['first'] for w, _ in ranked if sts[w]['first']]
    credited = {f for w, ent in ranked for f in ent['targets']}
    comm = collections.Counter()
    for w, ent in ranked:
        for k, v in mix_counts(ent).items(): comm[k] += v
    svg1, svg2 = weekly_chart(alld, firsts, today)
    models = hbars([(m, n, f'{m}: named in the credits of {n} contributor{"s" if n != 1 else ""}') for m, n in model_counts.most_common(10)], 'contributors')
    cent = collections.Counter(century_of(ctx['pages_by_folder'][f]['y']) for f in credited if dated(ctx['pages_by_folder'].get(f)))
    cents = hbars([(f'{ordinal(k)} century', cent[k], f'{ordinal(k)} century: {cent[k]} targets with a contributor') for k in sorted(cent)], 'targets', 'hbars cent', 30)
    langs = collections.Counter()
    import _people_pages as PP
    for f in credited:
        l = PP.lang_of(ctx['profiles'].get(f) or {})
        if l: langs[l] += 1
    lang_html = hbars([(l, n, f'{l}: {n} targets with a contributor') for l, n in langs.most_common(10)], 'targets')
    top3 = ranked[:3]
    return f'''<div class="an dash">
<h3 class="listhead">The podium</h3>
{podium(top3, reg, sts, href, avatar)}
<h3 class="listhead">Every day of contributions</h3>
{heatmap(alld, today, big=True)}
<div class="dgrid">
<figure class="dcard"><figcaption>Direct contributions per week</figcaption>{svg1}</figure>
<figure class="dcard"><figcaption>Contributors so far</figcaption>{svg2}</figure>
</div>
<h3 class="listhead">What the community adds</h3>
<p class="cmuted">Each person&rsquo;s targets counted once per kind of credit, added up over everyone.</p>
{mix_bar(dict(comm), 'mixbar big')}
<div class="dgrid three">
<figure class="dcard"><figcaption>Models named in contributors&rsquo; credits</figcaption>{models or '<p class="cmuted">None named yet.</p>'}</figure>
<figure class="dcard"><figcaption>Plaintext languages</figcaption>{lang_html}</figure>
<figure class="dcard"><figcaption>Centuries of the ciphers</figcaption>{cents}</figure>
</div>
<h3 class="listhead" id="badges">Badges</h3>
<p>Eleven badges, each in five tiers: <b>Bronze</b>, <b>Silver</b>, <b>Gold</b>, <b>Diamond</b> and <b>Master</b>. They come from the same credits as the table, so a new credit moves a person up at the next build. Each person&rsquo;s page shows their cabinet, with the progress to the next tier.</p>
{badge_hall(sts, reg, href, avatar)}
</div>'''


# A shared read-out for every [data-tip] inside .an (and the person page): follows the pointer, and shows on keyboard focus.
TIP_JS = r'''(()=>{if(window.__antip)return;window.__antip=1;const t=document.createElement('div');t.className='antip';t.hidden=true;document.body.appendChild(t);
const on=(el,x,y)=>{t.textContent=el.getAttribute('data-tip');t.hidden=false;const w=t.offsetWidth,h=t.offsetHeight;
 t.style.left=Math.max(6,Math.min(innerWidth-w-6,x-w/2))+'px';t.style.top=(y-h-12<6?y+18:y-h-12)+'px'};
const pick=e=>e.target.closest&&e.target.closest('[data-tip]');
document.addEventListener('pointerover',e=>{const el=pick(e);if(el)on(el,e.clientX,e.clientY)});
document.addEventListener('pointermove',e=>{const el=pick(e);if(el)on(el,e.clientX,e.clientY);else t.hidden=true});
document.addEventListener('focusin',e=>{const el=pick(e);if(!el)return;const r=el.getBoundingClientRect();on(el,r.left+r.width/2,r.top)});
document.addEventListener('focusout',()=>t.hidden=true);addEventListener('scroll',()=>t.hidden=true,{passive:true});
document.querySelectorAll('.hmap .hm-scroll').forEach(d=>d.scrollLeft=d.scrollWidth);
})();'''
