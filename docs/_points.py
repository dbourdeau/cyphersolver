"""Leaderboard points (15 Dec 2026), from the credits in every profile.json and the SOLVED_RANKING.md scores.

A solution credit is worth

    BASE x method x completeness x rank

  method        outcome.method: ciphertext-only counts most, a reading taken from an existing decipherment least
  completeness  1 when the target is read (class "read", or fraction_read >= 0.95); a partial reading earns
                fraction_read ** PARTIAL_EXP of it (15 Dec 2026: a scale on the share read, the fourth power, so
                90% read earns 0.66 of a full solve, 75% earns 0.32, 50% earns 0.06)
  rank          2 ** (score - 3), the target's SOLVED_RANKING composite (_ranking.py); a target with no ranked row takes
                DEFAULT_SCORE for its method

A solution counts in full on a result the person authored (_people_pages.authored_by: no earlier solution by someone
else, not a re-solve of the project's own result); a later independent re-solve earns RESOLVE of it.  Every other
direct credit earns a flat amount, once per target.  Credits for a key or decipherment used, or an earlier solution,
record sources and earn nothing.  Everything is computed at build time; nothing is stored.
"""
import collections, html
import _methods as M
import _ranking as RK

BASE = 10_000
METHOD = {M.CT: 3.0, M.ADJ_PT: 2.0, M.EXT_PT: 2.0, M.EXT_KEY: 1.25, M.KNOWN: 0.75, M.DECIPH: 0.25}
DEFAULT_SCORE = {M.CT: 3.4, M.ADJ_PT: 3.1, M.EXT_PT: 3.1, M.EXT_KEY: 2.9, M.KNOWN: 2.6, M.DECIPH: 2.2}
PARTIAL_EXP = 4
PARTIAL_UNMEASURED = 0.5       # share assumed when a partial reading has no fraction_read
READ_BAR = 0.95
RESOLVE = 0.25
NEW_WITH_SOLUTION_BONUS = 1_500
FLAT = {'new cipher': 1_500, 'verification': 2_000, 'key corrected': 1_500, 'transcription': 800,
        'identification': 500, 'pointer': 250}
SOLUTION_ROLES = ('solution', 'new cipher with solution')
# labels for the breakdown, in display order
KIND_LABEL = [('full', 'Full solves'), ('partial', 'Partial solves'), ('resolve', 'Re-solves'), ('new cipher', 'New ciphers'),
              ('verification', 'Checks'), ('key corrected', 'Key corrections'), ('transcription', 'Transcriptions'),
              ('identification', 'Identifications'), ('pointer', 'Pointers')]
TIERS = (10_000, 50_000, 100_000, 250_000, 500_000)    # the Points badge (_analytics TRACKS)

_scores = None


def scores():
    global _scores
    if _scores is None: _scores = RK.scores()
    return _scores


def is_full(p):
    o = (p or {}).get('outcome') or {}
    fr = o.get('fraction_read')
    return o.get('class') == 'read' or (isinstance(fr, (int, float)) and fr >= READ_BAR)


def share_of(p):
    """The share read, 0-1: fraction_read, else 1 for a read target and PARTIAL_UNMEASURED for a partial one."""
    o = (p or {}).get('outcome') or {}
    fr = o.get('fraction_read')
    if isinstance(fr, (int, float)): return max(0.0, min(1.0, fr))
    return 1.0 if is_full(p) else PARTIAL_UNMEASURED if o.get('class') == 'read in part' else 0.0


def completeness(p):
    """The completeness factor: 1 for a full read, share ** PARTIAL_EXP for a partial one, 0 for a text not read."""
    o = (p or {}).get('outcome') or {}
    if is_full(p): return 1.0
    return share_of(p) ** PARTIAL_EXP if o.get('class') == 'read in part' else 0.0


def solve_value(folder, p):
    """(points, full, score, scored) for a solution of this target, before the re-solve discount."""
    o = (p or {}).get('outcome') or {}
    m = o.get('method')
    if m not in METHOD: return 0, False, None, False
    full = is_full(p)
    comp = completeness(p)              # 0 when the key was obtained but the text not read
    sc = scores().get(folder)
    s = sc if sc is not None else DEFAULT_SCORE[m]
    return BASE * METHOD[m] * comp * 2 ** (s - 3), full, s, sc is not None


def points(ent, profiles, authored=lambda f: True):
    """{'total', 'by': Counter(kind -> points), 'n': Counter(kind -> targets), 'solves': [(pts, folder, full)], 'n_full'}"""
    by, n, solves, curve = collections.Counter(), collections.Counter(), [], []
    roles = collections.defaultdict(set)
    for f, c in ent['items']: roles[f].add(c['role'])
    for f, rs in roles.items():
        p = profiles.get(f)
        if rs & set(SOLUTION_ROLES):
            v, full, s, _ = solve_value(f, p)
            if v:
                kind = ('full' if full else 'partial') if authored(f) else 'resolve'
                if kind == 'resolve': v *= RESOLVE
                by[kind] += v; n[kind] += 1
                solves.append((v, f, full and kind != 'resolve'))
                curve.append((share_of(p), completeness(p), f, kind))
        if 'new cipher' in rs or 'new cipher with solution' in rs:
            v = FLAT['new cipher'] if 'new cipher' in rs else NEW_WITH_SOLUTION_BONUS
            by['new cipher'] += v; n['new cipher'] += 1
        for r in ('verification', 'key corrected', 'transcription', 'identification', 'pointer'):
            if r in rs: by[r] += FLAT[r]; n[r] += 1
    by = collections.Counter({k: round(v) for k, v in by.items()})
    return dict(total=sum(by.values()), by=by, n=n, solves=sorted(solves, reverse=True), n_full=n['full'], curve=curve)


def fmt(v):
    return f'{round(v):,}'


# --- HTML -------------------------------------------------------------------------------------------------------

LABEL = {M.CT: 'ciphertext-only', M.ADJ_PT: 'adjacent plaintext', M.EXT_PT: 'external plaintext',
         M.EXT_KEY: 'matched with an outside key', M.KNOWN: 'known key', M.DECIPH: 'existing decipherment'}
EXPLAIN = (f'A full solve earns {BASE:,} points times its method (ciphertext-only &times;{METHOD[M.CT]:g}) times its ranking score '
           f'(&times;2 for each point above 3 on the <a href="https://github.com/dbourdeau/cyphersolver/blob/main/SOLVED_RANKING.md">solved ranking</a>); '
           f'a partial one earns a share that scales with how much is read (the share read to the fourth power: 90% read earns 66%, 50% read earns 6%). Checks, new ciphers and other credits add a fixed amount.')


def breakdown_html(pr, link, n=10):
    """One person's points: a row per kind, then their best-scoring solves."""
    rows = ''.join(f'<tr><td>{l}</td><td class="n">{pr["n"][k]:,}</td><td class="n">{fmt(pr["by"][k])}</td></tr>'
                   for k, l in KIND_LABEL if pr['by'].get(k))
    if not rows: return '<p class="cmuted">No points yet.</p>'
    top = ''.join(f'<li>{link(f)} <span class="cmuted">{fmt(v)}{" &middot; full solve" if full else ""}</span></li>' for v, f, full in pr['solves'][:n])
    return (f'<div class="tw"><table class="ctable ptsb"><thead><tr><th>Credit</th><th class="n">Targets</th><th class="n">Points</th></tr></thead>'
            f'<tbody>{rows}</tbody><tfoot><tr><th>Total</th><th></th><th class="n">{fmt(pr["total"])}</th></tr></tfoot></table></div>'
            + (f'<h3 class="listhead">Best-scoring solves</h3><ol class="ptop">{top}</ol>' if top else ''))


def rules_html():
    """The scoring in full, for contributors.html#points."""
    meth = ''.join(f'<tr><td>{LABEL[m]}</td><td class="n">&times;{METHOD[m]:g}</td><td class="n">{DEFAULT_SCORE[m]:g}</td>'
                   f'<td class="n">{fmt(BASE * METHOD[m] * 2 ** (DEFAULT_SCORE[m] - 3))}</td></tr>' for m in METHOD)
    flat = ''.join(f'<tr><td>{l}</td><td class="n">{fmt(v)}</td></tr>' for l, v in (
        ('Check of a reading (verification)', FLAT['verification']), ('New cipher brought to the ledger', FLAT['new cipher']),
        ('New cipher, on top of its solution', NEW_WITH_SOLUTION_BONUS), ('Key correction', FLAT['key corrected']),
        ('Transcription', FLAT['transcription']), ('Identification of a sender or date', FLAT['identification']), ('Pointer to a source', FLAT['pointer'])))
    ex = BASE * METHOD[M.CT] * 2 ** (4.0 - 3)
    partial_ex = ', '.join(f'{int(f * 100)}% read earns &times;{f ** PARTIAL_EXP:.2f}' for f in (0.9, 0.75, 0.5, 0.2))
    return f'''<p>The leaderboard is ranked by points. A solution is worth <b>{BASE:,} &times; method &times; completeness &times; rank</b>:</p>
<ul>
<li><b>Method</b>, how the text was obtained (<a href="glossary.html">the methods</a>): recovering the key from the ciphertext alone counts most.</li>
<li><b>Completeness</b>: &times;1 when the target is read (95% of it reads as sense); a partial reading earns a scale on the share read, the share to the fourth power: {partial_ex}.</li>
<li><b>Rank</b>: &times;2<sup>score&nbsp;&minus;&nbsp;3</sup>, from the target&rsquo;s composite score (1&ndash;5) on the <a href="https://github.com/dbourdeau/cyphersolver/blob/main/SOLVED_RANKING.md">solved ranking</a>, which weighs difficulty, historical weight, novelty, research, profile and verification. A 4.0 doubles the points, a 2.0 halves them. A target not yet on the ranking takes the default score for its method.</li>
</ul>
<p>So a full ciphertext-only solve scored 4.0 is worth {fmt(ex)} points. A solution counts in full on a result the person authored; a later independent re-solve of something already solved earns {RESOLVE:g} of it.</p>
<div class="dgrid">
<div class="tw"><table class="ctable"><thead><tr><th>Method</th><th class="n">Multiplier</th><th class="n">Default score</th><th class="n">Full solve at default</th></tr></thead><tbody>{meth}</tbody></table></div>
<div class="tw"><table class="ctable"><thead><tr><th>Other credits, once per target</th><th class="n">Points</th></tr></thead><tbody>{flat}</tbody></table></div>
</div>
<p class="cmuted">Credits for a key or decipherment used, or for an earlier solution, record the sources a reading built on and earn no points. Points are worked out at every build from the profiles and the ranking, so a new credit or a rescored row moves the table at the next build.</p>'''


def curve_svg(pr, label):
    """The solve curve: share read (x) against the share of a full solve's points it earns (y), the curve itself and one
    dot per solution of theirs.  label(folder) gives a dot's tooltip text."""
    W, H, L, R, T, B = 340, 210, 40, 14, 14, 34
    X = lambda x: L + x * (W - L - R)
    Y = lambda y: T + (1 - y) * (H - T - B)
    pts = ' '.join(f'{X(i / 100):.1f},{Y((i / 100) ** PARTIAL_EXP):.1f}' for i in range(0, int(READ_BAR * 100) + 1))
    path = f'<polyline class="sc-c" points="{pts}"/><polyline class="sc-c" points="{X(READ_BAR):.1f},{Y(READ_BAR ** PARTIAL_EXP):.1f} {X(READ_BAR):.1f},{Y(1):.1f} {X(1):.1f},{Y(1):.1f}"/>'
    grid = ''.join(f'<line class="sc-g" x1="{X(0)}" x2="{X(1):.1f}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/><text class="sc-t" x="{X(0) - 6}" y="{Y(v) + 4:.1f}" text-anchor="end">{v:g}</text>' for v in (0, .25, .5, .75, 1))
    grid += ''.join(f'<text class="sc-t" x="{X(v):.1f}" y="{H - B + 16}" text-anchor="middle">{int(v * 100)}%</text>' for v in (0, .25, .5, .75, 1))
    grid += f'<text class="sc-t" x="{X(.5):.1f}" y="{H - 3}" text-anchor="middle">share of the text read</text>'
    dots = []
    for share, comp, f, kind in sorted(pr.get('curve') or [], key=lambda d: d[3] == 'full'):
        cls = 'full' if kind == 'full' else 'resolve' if kind == 'resolve' else 'part'
        tip = html.escape(f'{label(f)}: {int(round(share * 100))}% read, earns {comp:.2f} of a full solve' + (' (a re-solve, a quarter of that)' if kind == 'resolve' else ''), quote=True)
        dots.append(f'<circle class="sc-d {cls}" cx="{X(share):.1f}" cy="{Y(comp):.1f}" r="4" data-tip="{tip}"><title>{tip}</title></circle>')
    n_full = sum(1 for d in pr.get('curve') or [] if d[3] == 'full'); n_part = sum(1 for d in pr.get('curve') or [] if d[3] == 'partial')
    return (f'<figure class="dcard scurve"><figcaption>The solve curve: what a reading earns, by how much of it is read</figcaption>'
            f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Solve curve with {n_full} full and {n_part} partial solves">'
            f'<text class="sc-t" x="10" y="{Y(.5):.1f}" transform="rotate(-90 10 {Y(.5):.1f})" text-anchor="middle">share of a full solve</text>'
            f'{grid}{path}{"".join(dots)}</svg>'
            f'<p class="sc-leg"><span><i class="sc-k full"></i>full solve ({n_full})</span><span><i class="sc-k part"></i>partial ({n_part})</span>'
            + ('<span><i class="sc-k resolve"></i>re-solve</span>' if any(d[3] == 'resolve' for d in pr.get('curve') or []) else '')
            + f'</p><p class="cmuted">Below {int(READ_BAR * 100)}% read, a reading earns the share read to the power {PARTIAL_EXP}; at {int(READ_BAR * 100)}% it counts as read and earns the full amount.</p></figure>')
