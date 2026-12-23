"""docs/people/<id>.html: one page per contributor, from the credits in every profile.json (outcome.credits, _credits.py)
and the registry ../contributors.json.  Also the helpers contributors.html and credits.html share: the model names a
person's credits mention (models_of), their last credit date, their avatar, and the checkers' ranking.

Run by _build_site.py after contributors.html is built: each page takes the nav, footer and scripts from it, as the
solve/ and further/ pages do from theirs.  A person who leaves the registry or loses every credit loses the page.
"""
import html, collections, datetime, hashlib, re, json, urllib.parse
import _credits as CR
import _points as P
import _methods as M
from _check_writeup import FAMOUS

HERE = CR.HERE
SITE = 'https://cyphersolver.com/'
REPO = 'https://github.com/dbourdeau/cyphersolver'
e = lambda s: html.escape(str(s), quote=True)
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()

BIO_MAX = 200


def short_desc(c):
    """The one line shown under a contributor's name: their bio (contributors.json), or the note when it is already short.
    The note is the full credit log and grows with every contribution; a long note with no bio falls back to its first
    sentence, clipped (python docs/_people_pages.py --missing-bios lists the entries that need a bio written)."""
    if c.get('bio'): return c['bio']
    note = (c.get('note') or '').strip()
    if len(note) <= BIO_MAX: return note
    first = re.split(r'(?<=[a-z0-9)])\. (?=[A-Z])', note, maxsplit=1)[0].rstrip('.')
    return first if len(first) <= BIO_MAX else first[:BIO_MAX - 1].rsplit(' ', 1)[0] + '…'


def missing_bios(reg):
    return sorted(w for w, c in reg.items() if not c.get('bio') and len((c.get('note') or '').strip()) > BIO_MAX)


def day(d, year=True):
    """'2026-11-03' -> '3 Nov 2026' (or '3 Nov')."""
    try: y, m, dd = int(d[:4]), int(d[5:7]), int(d[8:10])
    except (TypeError, ValueError): return ''
    return f'{dd} {MONTHS[m - 1]}' + (f' {y}' if year else '')


# ---- the models a credit names ---------------------------------------------------------------------------------------
# Profiles and credit notes name models in free text ("claude-opus-5-5", "Claude Opus 5.5 (Anthropic), agents run by
# ...", "OpenAI Codex (gpt-6.2-astra, adversarial audit)").  Each rule turns one spelling into one label; a versioned label
# hides the bare family name found in the same text ("Claude Opus 5.5" is not also counted as "Claude").
MODEL_RULES = [
    ('Claude Opus 5.5', r'opus[\s-]*5[.\-]5'), ('Claude Opus 5', r'opus[\s-]*5(?![.\-]?\d)'), ('Claude Opus', r'\bopus\b'),
    ('Claude Fable 5.2', r'fable[\s-]*5[.\-]2'), ('Claude Fable 5.1', r'fable[\s-]*5[.\-]1'), ('Claude Fable', r'\bfable\b'),
    ('Claude Sonnet 5.5', r'sonnet[\s-]*5[.\-]5'), ('Claude Sonnet', r'\bsonnet\b'), ('Claude Haiku', r'\bhaiku\b'),
    ('GPT-6.2 Astra', r'gpt[\s-]*6[.\-]2[\s-]*astra'), ('GPT-6.2 Sol', r'gpt[\s-]*6[.\-]2[\s-]*sol\b'),
    ('GPT-6.1 Sol', r'gpt[\s-]*6[.\-]1[\s-]*sol\b'), ('GPT-6.1 Terra', r'gpt[\s-]*6[.\-]1[\s-]*terra'),
    ('GPT-6 Astra', r'chatgpt[\s-]*astra[\s-]*6|gpt[\s-]*6[\s-]*astra|\bastra\b'), ('GPT-6', r'gpt[\s-]*6'), ('GPT-5', r'gpt[\s-]*5'),
    ('OpenAI Codex', r'\bcodex\b'), ('ChatGPT', r'chatgpt|\bgpt\b'),
    ('Gemini 4 Carbon', r'gemini[\s-]*4[\s-]*carbon'), ('Gemini 4 Neon', r'gemini[\s-]*4[\s-]*neon|\bneon\b'),
    ('Gemini 4 Hydrogen', r'gemini[\s-]*4[\s-]*hydrogen|\bhydrogen\b'), ('Gemini 4 Argon', r'gemini[\s-]*4[\s-]*argon'),
    ('Gemini', r'\bgemini\b'), ('Grok 4.7', r'grok[\s-]*4[.\-]7'), ('Grok', r'\bgrok\b'),
    ('Claude', r'\bclaude\b'),
]
FAMILY = {'Claude': 'Claude', 'GPT': 'OpenAI', 'OpenAI': 'OpenAI', 'ChatGPT': 'OpenAI', 'Gemini': 'Gemini', 'Grok': 'Grok'}
BARE = {'Claude', 'Claude Opus', 'Claude Fable', 'Claude Sonnet', 'ChatGPT', 'OpenAI Codex', 'Gemini', 'Grok'}
# a part of a note about the project's own check of the work is not the contributor's tool
NOT_THEIRS = re.compile(r'maintainer|for the project|project check|this project|for daniel bourdeau|project, ', re.I)


def family(label):
    return FAMILY.get(label.split()[0].split('-')[0], label)


def models_in(text):
    """The model labels a piece of free text names, versioned ones only where a version is given."""
    s, found = ' ' + str(text) + ' ', []
    for label, pat in MODEL_RULES:
        rx = re.compile(pat, re.I)
        if rx.search(s):
            found.append(label)
            s = rx.sub(' ', s)
    fams = {family(l) for l in found if l not in BARE}
    return [l for l in found if l not in BARE or family(l) not in fams]


def their_text(text):
    return ' ; '.join(part for part in re.split(r'[;\n]', str(text)) if not NOT_THEIRS.search(part))


MODEL_ROLES = {'solution', 'new cipher with solution', 'new cipher', 'verification', 'key corrected', 'transcription', 'identification'}


def models_of(w, ent, profiles):
    """Counter(label -> targets) of the models named for person w: in the notes of their own credits, and in the
    profile's conditions.models when the whole result is theirs (provenance "contributed"). Not when someone else's
    solution credit is older: the folder's models are then the first solver's (bonde1675code246 showed Brice Dudout's
    Claude models on Viktor Kvant's page, issue #1562)."""
    per = collections.defaultdict(set)
    for f, c in ent['items']:
        if c['role'] not in MODEL_ROLES: continue
        texts = [their_text(c.get('note', ''))]
        p = profiles.get(f) or {}
        earlier = any(isinstance(x, dict) and x.get('who') != w and x.get('role') in ('solution', 'new cipher with solution')
                      and str(x.get('date') or '9') < str(c.get('date') or '0')
                      for x in ((p.get('outcome') or {}).get('credits') or []))
        if CR.provenance_of(p) == 'contributed' and c['role'] in ('solution', 'new cipher with solution') and not earlier:
            texts += [their_text(m) for m in ((p.get('conditions') or {}).get('models') or []) if isinstance(m, str)]
        for t in texts:
            for l in models_in(t): per[l].add(f)
    return collections.Counter({l: len(fs) for l, fs in per.items()})


def project_models(profiles, own):
    per = collections.defaultdict(set)
    for f in own:
        for m in ((profiles[f].get('conditions') or {}).get('models') or []):
            if isinstance(m, str):
                for l in models_in(m): per[l].add(f)
    return collections.Counter({l: len(fs) for l, fs in per.items()})


def models_short(cnt, n=2):
    c = collections.Counter(cnt or {})
    fams = {family(l) for l in c if l not in BARE}
    return ', '.join(l for l, _ in [(l, v) for l, v in c.most_common() if l not in BARE or family(l) not in fams][:n])


# ---- dates, avatars -----------------------------------------------------------------------------------------------------
def credit_dates(ent, dates, pages_by_folder, direct=True):
    """Every date of a direct credit (its own date, else the day its write-up was first posted)."""
    out = []
    for f, c in ent['items']:
        if direct and c['role'] not in CR.DIRECT: continue
        d = c.get('date') or (dates.get(pages_by_folder[f]['slug'], {}).get('first') if f in pages_by_folder else '')
        if isinstance(d, str) and len(d) >= 10 and d[:4] >= '2026': out.append(d[:10])
    return sorted(out)


def avatar(c, size=40, cls='av'):
    """The person's GitHub picture, or their initials on a disc."""
    gh = (c.get('github') or [None])[0]
    if gh:
        return (f'<img class="{cls}" src="https://github.com/{e(gh)}.png?size={size * 2}" width="{size}" height="{size}" '
                f'alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer">')
    ini = ''.join(w[0] for w in re.findall(r'[A-Za-zÀ-ÿ0-9]+', c['name'])[:2]).upper() or '?'
    return f'<span class="{cls} ini" aria-hidden="true" style="width:{size}px;height:{size}px">{e(ini)}</span>'


def href(w):
    return f'people/{w}.html'


# ---- checkers ----------------------------------------------------------------------------------------------------------
CHECK_ROLES = ('verification', 'key corrected')


def checkers(ranked):
    """People with at least one check (verification) or key correction, most checks first."""
    rows = []
    for w, ent in ranked:
        v = len({f for f, c in ent['items'] if c['role'] == 'verification'})
        k = len({f for f, c in ent['items'] if c['role'] == 'key corrected'})
        if v or k: rows.append((w, ent, v, k))
    return sorted(rows, key=lambda r: (-r[2], -r[3], r[0]))


# ---- one page --------------------------------------------------------------------------------------------------------
# Canonical language names. Profiles write the language freely ("fr", "Scots English", "Low Saxon / Middle Dutch",
# "Italian (Ferrara chancery)"), so the first word alone counts one language several times and keeps fragments such as
# "Low" or "Old". LANG_ALIASES maps ISO codes and multi-word names to one name; LANG_NAMES are names kept as written.
LANG_NAMES = ('Arabic', 'Catalan', 'Chinese', 'Danish', 'Dutch', 'Egyptian', 'English', 'French', 'German', 'Greek',
              'Hebrew', 'Hungarian', 'Italian', 'Japanese', 'Latin', 'Polish', 'Portuguese', 'Russian', 'Scots',
              'Serbian', 'Spanish', 'Swedish', 'Castilian', 'Ottoman Turkish', 'Turkish', 'Persian', 'Czech',
              'Croatian', 'Romanian', 'Norwegian', 'Finnish', 'Irish', 'Welsh', 'Armenian', 'Syriac', 'Coptic')
LANG_ALIASES = {
    'ar': 'Arabic', 'ca': 'Catalan', 'zh': 'Chinese', 'da': 'Danish', 'nl': 'Dutch', 'en': 'English', 'fr': 'French',
    'de': 'German', 'el': 'Greek', 'he': 'Hebrew', 'hu': 'Hungarian', 'it': 'Italian', 'ja': 'Japanese', 'la': 'Latin',
    'pl': 'Polish', 'pt': 'Portuguese', 'ru': 'Russian', 'sco': 'Scots', 'sr': 'Serbian', 'es': 'Spanish',
    'sv': 'Swedish', 'tr': 'Turkish', 'fa': 'Persian', 'cs': 'Czech',
    'castilian': 'Spanish', 'scots english': 'Scots', 'low german': 'Low German', 'low saxon': 'Low German',
    'middle dutch': 'Dutch', 'old east norse': 'Old Norse', 'old west norse': 'Old Norse', 'old norse': 'Old Norse',
    'old french': 'French', 'old swedish': 'Swedish', 'judeo-arabic': 'Judaeo-Arabic', 'judaeo-arabic': 'Judaeo-Arabic',
    'ottoman turkish': 'Ottoman Turkish', 'ottoman': 'Ottoman Turkish',
}
_LANG_FIND = re.compile(r'\b(' + '|'.join(sorted(map(re.escape, LANG_NAMES), key=len, reverse=True)) + r')\b')


def canon_lang(l):
    """One canonical name for a profile's free-text language, or None when it names no language ("none (nulls
    only)"). The first named language counts: "Italian, address Latin" is Italian."""
    if not isinstance(l, str) or not l.strip() or l.strip().lower() == 'unknown': return None
    head = re.split(r'\s*(?:[,;(/]|\band\b|\bwith\b)\s*', l.strip(), maxsplit=1)[0].strip()
    if head.lower() in LANG_ALIASES: return LANG_ALIASES[head.lower()]
    if head in LANG_NAMES: return LANG_ALIASES.get(head.lower(), head)
    m = _LANG_FIND.search(l)
    return LANG_ALIASES.get(m.group(1).lower(), m.group(1)) if m else None


def lang_of(p):
    for d in p.get('documents') or []:
        l = d.get('language') if isinstance(d, dict) else None
        if isinstance(l, str) and l and l != 'unknown':
            return canon_lang(l)
    return None


def century(y):
    if not isinstance(y, (int, float)) or y <= 0: return None
    c = (int(y) - 1) // 100 + 1
    return f'{c}{"th" if 10 <= c % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(c % 10, "th")} century'


def summary(ent, profiles, pages_by_folder, counts):
    bits = []
    for label, n in counts:
        if n: bits.append(f'{n:,} {label if n != 1 else label.rstrip("s")}')
    langs = collections.Counter(l for f in ent['targets'] if (l := lang_of(profiles.get(f) or {})))
    cents = collections.Counter(c for f in ent['targets'] if (c := century(pages_by_folder.get(f, {}).get('y'))))
    tail = ''
    if langs and cents:
        (l, ln), (c, cn) = langs.most_common(1)[0], cents.most_common(1)[0]
        if ln * 3 >= len(ent['targets']) and cn * 3 >= len(ent['targets']):
            tail = f', mostly {e(l)} ciphers of the {c}'
        elif ln * 3 >= len(ent['targets']):
            tail = f', mostly {e(l)} ciphers'
    nt = len(ent['targets'])
    return (' · '.join(bits) or f'{nt} target{"s" if nt != 1 else ""}') + tail


def badges_html(bs):
    return '<ul class="pbadges">' + ''.join(f'<li class="{cls}" title="{e(tip)}"><i aria-hidden="true">{ic}</i><b>{t}</b><span>{s}</span></li>'
                                           for ic, t, s, tip, cls in bs) + '</ul>'


def months_html(ds):
    m = collections.Counter(d[:7] for d in ds)
    if not m: return ''
    top = max(m.values())
    first, last = min(m), max(m)
    y, mo = int(first[:4]), int(first[5:7])
    cells = []
    while f'{y:04d}-{mo:02d}' <= last:
        k = f'{y:04d}-{mo:02d}'; n = m.get(k, 0)
        cells.append(f'<div><span class="bar" style="height:{max(3, round(64 * n / top)) if n else 2}px" title="{n}"></span><b>{n or ""}</b>'
                     f'<i>{MONTHS[mo - 1]} {y}</i></div>')
        mo += 1
        if mo > 12: y, mo = y + 1, 1
    return '<div class="cmonths">' + ''.join(cells) + '</div>'


def plain_link(f, pages_by_folder, profiles):
    """A target's title linked to its write-up, or to its notes when it has none."""
    p = pages_by_folder.get(f)
    if p: return f'<a href="{p["slug"]}.html">{p["title"]}</a>'
    return f'<a href="{REPO}/tree/main/targets/{e(f)}" rel="noopener">{e((profiles.get(f) or {}).get("title") or f)}</a> <span class="cmuted">notes</span>'


def target_li(f, crs, pages_by_folder, profiles):
    p = pages_by_folder.get(f)
    roles = []
    for c in crs:
        lab = 'unpublished earlier solution' if c['role'] == 'prior solution' and c.get('published') is False else CR.ROLE_LABEL[c['role']]
        if lab not in roles: roles.append(lab)
    rl = ', '.join(roles)
    if p:
        return (f'<li><a href="{p["slug"]}.html"><span class="st {p["st"]}">{p["stt"]}</span><span class="t">{p["title"]}</span>'
                f'<span class="yr">{p["year"]}</span><span class="b">{e(rl)}</span></a></li>')
    t = e((profiles.get(f) or {}).get('title') or f)
    return (f'<li><a href="{REPO}/tree/main/targets/{e(f)}" rel="noopener"><span class="st na">notes only</span><span class="t">{t}</span>'
            f'<span class="yr"></span><span class="b">{e(rl)}</span></a></li>')


def worklist(ent, pages_by_folder, profiles, lead=False):
    """Their targets grouped by outcome method, in the order of the methods; targets without a page last."""
    by = collections.defaultdict(list)
    for f, c in ent['items']: by[f].append(c)
    if lead:
        for f in ent['targets']: by.setdefault(f, [])
    groups = collections.defaultdict(list)
    for f in by:
        p = pages_by_folder.get(f)
        m = (p or {}).get('method') or ((profiles.get(f) or {}).get('outcome') or {}).get('method')
        groups[m if m in M.METHODS else None].append(f)
    out = []
    for m in [*M.METHODS, None]:
        fs = groups.get(m)
        if not fs: continue
        fs.sort(key=lambda f: (pages_by_folder.get(f, {}).get('y', 9999), f))
        lab = M.LABEL[m] if m else 'not yet classified'
        lis = ''.join(target_li(f, by[f] or ([{'role': 'solution'}] if lead else []), pages_by_folder, profiles) for f in fs)
        out.append(f'<h3 class="listhead" id="m-{M.KEY[m] if m else "other"}">{e(lab[:1].upper() + lab[1:])} <span class="cmuted">{len(fs)}</span></h3>\n'
                   f'<ul class="list wl cqueue">{lis}</ul>')
    return '\n'.join(out)


def method_nav(ent, pages_by_folder, profiles):
    """A strip of the outcome methods over the worklist: the share of each as a bar, and a link to its group."""
    n = collections.Counter()
    for f in ent['targets']:
        m = (pages_by_folder.get(f) or {}).get('method') or ((profiles.get(f) or {}).get('outcome') or {}).get('method')
        n[m if m in M.METHODS else None] += 1
    ms = [m for m in [*M.METHODS, None] if n[m]]
    if len(ms) < 2: return ''
    k = lambda m: M.KEY[m] if m else 'other'
    lab = lambda m: (l := M.LABEL[m] if m else 'not yet classified')[:1].upper() + l[1:]
    bar = ''.join(f'<i class="mm-{k(m)}" style="flex-grow:{n[m]}" data-tip="{e(lab(m))}: {n[m]:,}"></i>' for m in ms)
    return (f'<div class="mnav"><div class="mixbar big" aria-hidden="true">{bar}</div><ul>'
            + ''.join(f'<li><a href="{{page}}#m-{k(m)}"><i class="mm-{k(m)}"></i>{e(lab(m))} <b>{n[m]:,}</b></a></li>' for m in ms) + '</ul></div>')


GALLERY = 6


OLDEST = 3


def gallery(solves, pages_by_folder, profiles, by_age=False):
    """Their best-scoring solves as cards with the cipher page itself (the write-up's lead image, credited to its
    source); a solve with no image shows its year. The next few follow as a list. by_age: the chip on each card is the year, not the points."""
    import _manifest as MF, _images as IM
    copies = IM.COPIES
    txt = lambda s: e(html.unescape(re.sub(r"<[^>]+>", "", s)))      # captions and credits may already be HTML
    cards = []
    for v, f, full in solves[:GALLERY]:
        p = pages_by_folder.get(f)
        im = MF.IMAGES.get(p['slug']) if p else None
        url = f'{p["slug"]}.html' if p else f'{REPO}/tree/main/targets/{e(f)}'
        t = p['title'] if p else e((profiles.get(f) or {}).get('title') or f)
        m = (p or {}).get('method') or ((profiles.get(f) or {}).get('outcome') or {}).get('method')
        if im:
            src = (copies.get(im[0]) or {}).get(480) or im[0]
            pic = f'<img src="{e(src)}" alt="{txt(im[1])}" loading="lazy" decoding="async">'
            cred = f'<small class="gc" title="{txt(im[2])}">Image: {txt(im[2])}</small>' if len(im) > 2 and im[2] else ''
        else:
            pic, cred = f'<span class="gy" aria-hidden="true">{p["year"] if p else ""}</span>', ''
        chip = (p['year'] if im else '') if by_age else f'{P.fmt(v)} points'
        cards.append(f'<li><a href="{url}"><span class="gp">{pic}{f'<span class="gn">{chip}</span>' if chip else ""}</span>'
                     f'<b>{t}</b><span class="gm"><i class="mm-{M.KEY.get(m, "other")}"></i>{e(M.LABEL.get(m, "not yet classified"))}'
                     f'{" &middot; full solve" if full else ""}</span></a>{cred}</li>')
    rest = ''.join(f'<li>{plain_link(f, pages_by_folder, profiles)} <span class="cmuted">{P.fmt(v)}{" &middot; full solve" if full else ""}</span></li>'
                   for v, f, full in solves[GALLERY:GALLERY + 4])
    return f'<ul class="gal">{"".join(cards)}</ul>' + (f'<ol class="ptop" start="{GALLERY + 1}">{rest}</ol>' if rest else '')


def catalogue_finds():
    """Catalogue entries the project's own sweeps found: no outside contributor and no DECODE record (those were already known)."""
    es = json.loads((HERE.parent / 'catalogue.json').read_text(encoding='utf-8'))['entries']
    return sum(1 for e in es if not e.get('contributed_by') and not e.get('decode_ids'))


def authored_by(w, ent, profiles):
    """Hero badges (ciphertext-only, oldest key recovered) count only results this person authored: no earlier solution credit
    from anyone else, and not a project result they re-solved or checked (provenance "project")."""
    def authored(f):
        p = profiles.get(f) or {}
        if CR.provenance_of(p) == 'project': return False
        mine = [cr for ff, cr in ent['items'] if ff == f and cr['role'] in ('solution', 'new cipher with solution')]
        if not mine: return False
        others = [x for x in ((p.get('outcome') or {}).get('credits') or []) if isinstance(x, dict) and x.get('who') != w
                  and x.get('role') in ('solution', 'new cipher with solution')]
        return not any(str(o.get('date') or '9') < str(m.get('date') or '0') for o in others for m in mine)
    return authored


def figures(w, c, ent, ctx):
    """Counts, the targets they authored a solution to, their ciphertext-only breaks, their contribution days, and the
    analytics stats (_analytics.stats), for one person or the lead."""
    import _analytics as A
    profiles, pages_by_folder, dates = ctx['profiles'], ctx['pages_by_folder'], ctx['dates']
    lead = c.get('kind') == 'lead'
    cnt = lambda roles: sum(1 for f in ent['targets'] if any(cr['role'] in roles for ff, cr in ent['items'] if ff == f))
    n_sol, n_new = cnt(('solution', 'new cipher with solution')), cnt(('new cipher', 'new cipher with solution'))
    n_chk, n_key = cnt(('verification',)), cnt(('key corrected',))
    n_tr = cnt(('transcription', 'identification'))
    if lead: n_new = catalogue_finds()
    ds = credit_dates(ent, dates, pages_by_folder)
    authored = authored_by(w, ent, profiles)
    sol_targets = [f for f in ent['targets'] if lead or authored(f)]
    if lead:
        # the lead's own solutions: a key recovered or applied here, on a result not contributed from outside and with no
        # one else's solution credit (a target someone else solved and the project checked is theirs, not the lead's)
        def own(f):
            o = (profiles.get(f) or {}).get('outcome') or {}
            if o.get('method') not in M.KEY_RECOVERED | {M.EXT_KEY, M.KNOWN} or CR.provenance_of(profiles.get(f)) == 'contributed': return False
            return not any(isinstance(x, dict) and x.get('who') != w and x.get('role') in ('solution', 'new cipher with solution')
                           for x in o.get('credits') or [])
        sol_targets = [f for f in sol_targets if own(f)]
    ct = [f for f in sol_targets if (pages_by_folder.get(f, {}).get('method') or ((profiles.get(f) or {}).get('outcome') or {}).get('method')) == M.CT]
    brk = [f for f in sol_targets if (pages_by_folder.get(f, {}).get('method') or ((profiles.get(f) or {}).get('outcome') or {}).get('method')) in M.KEY_RECOVERED]
    st = A.stats(w, ent, ctx, n_sol, n_new, n_chk, n_key, n_tr, len(brk), ds, sol_targets)
    st['pts'] = ((ctx.get('points') or {}).get(w) or (ctx.get('lead_points') or {}).get(w) or {}).get('total', 0)
    return dict(n_sol=n_sol, n_new=n_new, n_chk=n_chk, n_key=n_key, n_tr=n_tr, ds=ds, sol_targets=sol_targets, ct=ct, st=st)


PERSON_CSS = hashlib.sha1((HERE / 'pg-person.css').read_bytes().replace(b'\r\n', b'\n')).hexdigest()[:8]


def one_page(w, c, ent, ctx, shell):
    import _analytics as A
    import _contributors_page as CP
    profiles, pages_by_folder, dates, ranks = ctx['profiles'], ctx['pages_by_folder'], ctx['dates'], ctx['ranks']
    lead = c.get('kind') == 'lead'
    fg = figures(w, c, ent, ctx)
    n_sol, n_new, n_chk, n_key, n_tr, ds = (fg[k] for k in ('n_sol', 'n_new', 'n_chk', 'n_key', 'n_tr', 'ds'))
    sol_targets, ct, st = fg['sol_targets'], fg['ct'], fg['st']
    first = ds[0] if ds else None
    models = ctx['models'][w]
    url = SITE + href(w)
    gh = c.get('github') or []
    # honours: one-off distinctions beside the tiered badges (_analytics.cabinet_html)
    hon = []
    r = ranks.get(w)
    if r:
        if r['points'] <= 10: hon.append(('top', 'Top 10 &middot; points', f'#{r["points"]} of {ctx["n_ranked"]}', 'Ranked by leaderboard points'))
        if r['targets'] <= 10: hon.append(('top', f'Top 10 &middot; targets', f'#{r["targets"]} of {ctx["n_ranked"]}', 'Ranked by targets credited'))
        if r.get('sol') and r['sol'] <= 10: hon.append(('top', 'Top 10 &middot; solutions', f'#{r["sol"]} of {ctx["n_sol"]}', 'Ranked by targets with a solution credit'))
        if r.get('chk') and r['chk'] <= 10: hon.append(('top', 'Top 10 &middot; checks', f'#{r["chk"]} of {ctx["n_chk"]}', 'Ranked by independent checks of readings'))
    pio = ctx.get('pioneers', {}).get(w)
    if pio: hon.append(('pioneer', 'Pioneer', f'#{pio} to be credited', f'Among the first ten contributors, by the date of their first direct contribution ({day(first)})'))
    dated_p = A.dated
    # Oldest key recovered counts cryptanalysis only: a key recovered here (M.KEY_RECOVERED), not a text read with an existing
    # key or from an existing decipherment (9 Dec 2026, bdd9f4cb53b; lost in the badge-cabinet rewrite, restored 10 Dec).
    meth = lambda f: pages_by_folder.get(f, {}).get('method') or ((profiles.get(f) or {}).get('outcome') or {}).get('method')
    ys = [(pages_by_folder[f]['y'], f) for f in sol_targets if dated_p(pages_by_folder.get(f, {})) and meth(f) in M.KEY_RECOVERED]
    if ys:
        y, f = min(ys)
        hon.append(('oldest', 'Oldest key recovered', pages_by_folder[f]['year'],   # the page's year is HTML already (c. 1325&ndash;60)
                    'The oldest cipher whose key they recovered by cryptanalysis, whether or not its text is read: ' + plain_title(pages_by_folder[f])))
    if st['streak'] >= 3: hon.append(('streak', 'Streak', f'{st["streak"]} weeks running', 'Their longest run of consecutive weeks with a direct contribution'))
    # rank card: points (_points.py), 15 Dec 2026
    pr = ctx['points'].get(w) or ctx['lead_points'].get(w) or P.points(ent, profiles)
    if lead:
        rank = (f'<p class="rk-k">Project lead &middot; not ranked</p><p class="rk-n">{P.fmt(pr["total"])}</p><p class="rk-s">points, scored like everyone else from '
                f'the project&rsquo;s own targets, the ones crediting them and the outside solutions checked here. <a href="#points">How &rarr;</a></p>')
    else:
        pos = r['points']; above = ctx['ladder'][pos - 2] if pos > 1 else None
        need = (ctx['points'][above[0]]['total'] - pr['total'] + 1) if above else 0
        gap = (f'{P.fmt(need)} more point{"s" if need != 1 else ""} to pass #{pos - 1}, <a href="{href(above[0])}">{e(ctx["reg"][above[0]]["name"])}</a>.') if above else 'First on the leaderboard.'
        rank = (f'<p class="rk-k">Rank among {ctx["n_ranked"]} contributors</p><p class="rk-n">#{pos}</p>'
                f'<p class="rk-s"><b>{P.fmt(pr["total"])}</b> points. {gap} <a href="#points">How &rarr;</a></p>'
                + (f'<p class="rk-b" data-tip="{100 * pr["total"] / max(1, ctx["points"][above[0]]["total"]):.0f}% of the points of #{pos - 1}">'
                   f'<i style="width:{100 * pr["total"] / max(1, ctx["points"][above[0]]["total"]):.1f}%"></i></p>' if above and pr["total"] else ''))
    counts = [('solutions', n_sol), ('new ciphers', n_new), ('checks', n_chk), ('key corrections', n_key), ('transcriptions and identifications', n_tr),
              ('historical research contributions', len({f for f, c in ent['items'] if c['role'] == 'historical research'}))]
    summ = summary(ent, profiles, pages_by_folder, counts)
    links = ''.join(f'<a href="https://github.com/{e(g)}" rel="noopener">github.com/{e(g)}</a>' for g in gh)
    if c.get('url') and not str(c['url']).startswith('https://github.com/'):
        shown = re.sub(r'^https?://(www\.)?', '', c['url']).rstrip('/')
        links += f'<a href="{e(c["url"])}" rel="noopener">{e(shown)}</a>'
    model_rows = ''.join(f'<li><b>{e(l)}</b><span>{n} target{"s" if n != 1 else ""}</span></li>' for l, n in models.most_common(8))
    model_html = (f'<div class="dcard" id="models"><h3>Models named in their credits</h3>\n<ul class="pmodels">{model_rows}</ul>'
                  f'<p class="cmuted">The AI models their credits and work files name, with the number of targets each appears on. A target can name '
                  f'several; a credit that does not name one is not counted.</p></div>') if model_rows else ''
    # the ribbon under the hero: the figures that are not zero, each a link to the section it comes from
    nt = len(ent['targets'])
    ribbon = ''.join(f'<li><a href="{href(w)}#{to}"><b>{n:,}</b><span>{one if n == 1 else many}</span></a></li>' for n, one, many, to in (
        (nt, 'target', 'targets', 'work'), (pr['n_full'], 'full solve', 'full solves', 'points'), (n_sol, 'solution', 'solutions', 'work'),
        (n_new, 'new cipher', 'new ciphers', 'work'), (n_chk, 'check', 'checks', 'work'), (n_key, 'key correction', 'key corrections', 'work'),
        (n_tr, 'transcription or identification', 'transcriptions and identifications', 'work')) if n)
    issue = f'{REPO}/issues/new?' + urllib.parse.urlencode({'title': f'Contributor page: {c["name"]}', 'body': f'Page: {url}\n\nWhat should change:\n'})
    share = 'https://x.com/intent/post?' + urllib.parse.urlencode({'text': f'{c["name"]} on Cyphersolver, the open ledger of historical ciphers', 'url': url})
    # the sections, in order: (id, short name for the contents strip, heading, html); an empty one is left out
    secs = []
    # the oldest solves: read in full, with the key recovered here (PERF 844's key is older, but its text is not read);
    # left out when it would only repeat the cards above
    dated_full = sorted((pages_by_folder[f]['y'], v, f) for v, f, full in pr['solves'] if full and f in sol_targets
                        and dated_p(pages_by_folder.get(f, {})) and meth(f) in M.KEY_RECOVERED)[:OLDEST]
    top = {f for _, f, _ in pr['solves'][:GALLERY]}
    old_html = ''
    if len(dated_full) == OLDEST and any(f not in top for _, _, f in dated_full):
        old_html = ('\n<h3 class="listhead" id="oldest">Oldest solves</h3>\n<p>Their earliest ciphers read in full with a key recovered by cryptanalysis.</p>\n'
                    + gallery([(v, f, True) for _, v, f in dated_full], pages_by_folder, profiles, by_age=True))
    add = lambda sid, short, head, h: secs.append((sid, short, head, h)) if h else None
    if pr['solves']:
        add('best', 'Best solves', 'Best solves', '<p>Their highest-scoring readings, each with the cipher it was read from.</p>\n' + gallery(pr['solves'], pages_by_folder, profiles) + old_html)
    add('badges', 'Badges', 'Badges', '<p>Eleven badges in five tiers each, earned from the credits below; the bar under each shows the way to the next tier. '
        f'Honours are one-off distinctions. <a href="contributors.html#badges">Who holds what &rarr;</a></p>\n<div class="an">{A.cabinet_html(st, hon)}</div>')
    if pr['total']:
        label = lambda f: plain_title(pages_by_folder[f]) if f in pages_by_folder else ((profiles.get(f) or {}).get('title') or f)
        add('points', 'Points', 'Points', f'<div class="an pcols{"" if pr.get("curve") else " solo"}"><div>{P.breakdown_html(pr)}'
            f'<details class="phow"><summary>How points are worked out</summary><p>{P.EXPLAIN} <a href="contributors.html#points">The scoring in full &rarr;</a></p></details></div>'
            + (P.curve_svg(pr, label) if pr.get('curve') else '') + '</div>')
    mix = f'<div class="dcard" id="mix">{"<h3>What they add</h3>" if ds else ""}{A.mix_bar(A.mix_counts(ent), "mixbar big")}<p class="cmuted">Their targets, counted once per kind of credit.</p></div>'
    cal = (f'<div class="dcard"><h3>Day by day</h3>{A.heatmap(ds, ctx["today"], big=True)}<p class="cmuted">Days with a direct contribution, dated by the credit '
           f'or by the day its write-up went up.</p></div>') if ds else ''
    add('activity', *(('Activity',) * 2 if cal else ('What they add',) * 2), f'<div class="an pcols{"" if cal else " solo"}">{cal}{mix}</div>')
    tl = A.timeline(ent['targets'], pages_by_folder)
    langs = (f'<div class="dcard"><h3>Languages they have solved</h3>' + A.hbars([(l, n) for l, n in st['langs'].most_common(8)], 'targets') + '</div>') if len(st['langs']) > 1 else ''
    pair = f'<div class="an pcols{"" if langs and model_html else " solo"}">{langs}{model_html}</div>' if langs or model_html else ''
    if tl:
        add('coverage', 'Across the centuries', 'Across the centuries', '<p>Every dated cipher they are credited on, by year, coloured by how its text was obtained'
            + ('; a dot opens its write-up.' if '<circle' in tl else '. Hover a bar for its decade.') + f'</p>\n<div class="an">{tl}</div>{pair}')
    elif pair:
        add('coverage', 'Languages and models', 'Languages and models', pair)
    add('work', 'Targets', 'The project&rsquo;s targets' if lead else 'What they are credited on',
        f'<p>Every target {"the project took on or that credits them" if lead else "their name is on"}, grouped by how its text was obtained '
        f'(<a href="glossary.html">the methods</a>), oldest cipher first. The grey line under each says what the credit is for.</p>\n'
        f'{method_nav(ent, pages_by_folder, profiles).replace("{page}", href(w))}\n{worklist(ent, pages_by_folder, profiles, lead)}\n'
        + (f'<details class="plog"><summary>Full credit record</summary><p>{e(c["note"])}</p></details>' if (c.get('note') or '').strip() not in ('', short_desc(c)) else ''))
    if not lead:
        add('credits', 'Credits in detail', 'Credits in detail', '<p>What each credit is for, with its source. An earlier solution that was never published is marked as '
            'unpublished and is credited only with the solver&rsquo;s agreement.</p><ul class="credlist">' + ''.join(CP.credit_items(ent, pages_by_folder, profiles)) + '</ul>')
    add('correct', 'Is this you?', 'Is this you?', f'<p>Credits come from each target&rsquo;s profile. If one is missing or wrong, or you want your name, link or picture shown '
        f'differently, <a href="{e(issue)}" rel="noopener">open an issue</a> or write through <a href="contribute.html#email">the contact address</a>. '
        f'Your picture is your GitHub avatar, shown only when your GitHub login is on record.</p>')
    # <base href="../"> makes a bare #id point at the site root, so in-page links carry the page's own path
    toc = ('<nav class="toc" aria-label="On this page"><span>On this page</span>' + ''.join(f'<a href="{href(w)}#{i}">{s}</a>' for i, s, _, _ in secs) + '</nav>')
    sections = '\n'.join(f'<h2 id="{i}"><span class="num">{n:02d}</span> {h}</h2>\n{x}' for n, (i, _, h, x) in enumerate(secs, 1))
    rank = rank.replace('href="#points"', f'href="{href(w)}#points"') if pr['total'] else re.sub(r' <a href="#points">.*?</a>', '', rank)
    kicker = 'Contributor' if not lead else 'Project lead'
    n_badges = sum(1 for b in A.badges(st) if b[2])
    body = f'''<section class="hero phero">
  <p class="kicker"><a href="contributors.html">Contributors</a> &middot; {kicker}{f" &middot; first credit {day(first)}" if first else ""}</p>
  <div class="pgrid">
  <div class="pmain">
    <div class="pid">{A.mix_ring(A.mix_counts(ent), avatar(c, 116, "pav").replace(' loading="lazy"', ''))}<div><h1>{e(c["name"])}</h1><p class="plinks">{links}</p></div></div>
    {f'<p class="sub pbio">{e(short_desc(c))}</p>' if short_desc(c) else ''}
    {f'<a class="pmedals" href="{href(w)}#badges" aria-label="Their badges">{A.medal_strip(st, 6, 40)}<span class="pml">{n_badges} of {len(A.TRACKS)} badges &rarr;</span></a>' if n_badges else ''}
    <div class="pshare"><a class="btn alt" href="writeups.html#by={w}">Their write-ups, filtered</a><button type="button" class="btn alt" data-copy="{url}">Copy link</button><a class="btn alt" href="{e(share)}" rel="noopener">Share on X</a></div>
  </div>
  <aside class="prank">{rank}<p class="rk-l"><a href="contributors.html#who">The full table &rarr;</a></p></aside>
  </div>
  <ul class="ribbon">{ribbon}</ul>
</section>

<main>
{toc}
{sections}
</main>
'''
    title = f'{c["name"]} — contributor'
    desc = f'{c["name"]} on Cyphersolver: ' + re.sub(r'<[^>]+>', '', summ).replace('&middot;', '·') + '.'
    desc = html.unescape(desc)
    crumbs = json.dumps({'@context': 'https://schema.org', '@type': 'ProfilePage', 'mainEntity': {
        '@type': 'Person', 'name': c['name'], **({'sameAs': [f'https://github.com/{g}' for g in gh]} if gh else {})},
        'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': n, 'name': name, 'item': item} for n, (name, item) in enumerate(
                (('Cyphersolver', SITE), ('Contributors', SITE + 'contributors.html'), (c['name'], url)), 1)]}},
        ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    og_img = f'https://github.com/{gh[0]}.png?size=400' if gh else f'{SITE}hero_poster.png'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<base href="../">
<title>{e(title)}</title>
<link rel="canonical" href="{url}">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Cyphersolver">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary">
<meta name="description" content="{e(desc)}">
<script type="application/ld+json">{crumbs}</script>
{shell["head"]}
<link rel="stylesheet" href="pg-person.css?v={PERSON_CSS}">
</head>
<body id="top" class="pg-person">
{shell["nav"]}
{body}
{shell["footer"]}
{shell["scripts"]}
<script>{A_TIP}</script>
</body>
</html>
'''


def plain_title(p):
    return html.unescape(re.sub(r'<[^>]+>', '', p.get('title', '')))


def context(pages, profiles, reg, dates):
    """Everything the people pages, contributors.html and credits.html share, computed once."""
    import _contributors_page as CP
    real = {f: p for f, p in profiles.items() if f not in FAMOUS}
    t = CR.tally(real, reg)
    by_targets = CR.ranked(t, reg)
    # points (_points.py): a solution counts in full on a result they authored, as for the Codebreaker badge
    pts = {w: P.points(ent, real, authored_by(w, ent, real)) for w, ent in by_targets}
    lead_pts = {c['id']: P.points(CP.lead_entry(c['id'], t, real), real) for c in CP.leads(reg)}
    ranked = sorted(by_targets, key=lambda we: (-pts[we[0]]['total'], -len(we[1]['targets']), reg[we[0]]['name']))
    pages_by_folder = {f: p for p in pages for f in p.get('folders', [])}
    sol = sorted([(w, ent) for w, ent in ranked if any(c['role'] in ('solution', 'new cipher with solution') for f, c in ent['items'])],
                 key=lambda we: (-len({f for f, c in we[1]['items'] if c['role'] in ('solution', 'new cipher with solution')}), we[0]))
    chk = checkers(ranked)
    ranks = collections.defaultdict(dict)
    for i, (w, _) in enumerate(ranked, 1): ranks[w]['points'] = i
    for i, (w, _) in enumerate(by_targets, 1): ranks[w]['targets'] = i
    for i, (w, _) in enumerate(sol, 1): ranks[w]['sol'] = i
    for i, (w, *_) in enumerate([r for r in chk if r[2]], 1): ranks[w]['chk'] = i
    models = {w: models_of(w, ent, real) for w, ent in ranked}
    ctx = dict(profiles=real, pages_by_folder=pages_by_folder, dates=dates)
    sts = {w: figures(w, reg[w], ent, ctx)['st'] for w, ent in ranked}
    for w in sts: sts[w]['pts'] = pts[w]['total']
    firsts = sorted((st['first'], w) for w, st in sts.items() if st['first'])
    pioneers = {w: i for i, (_, w) in enumerate(firsts[:10], 1)}
    return dict(sts=sts, pioneers=pioneers, today=datetime.date.today().isoformat(), real=real, profiles=real, tally=t, ranked=ranked, ladder=ranked, by_targets=by_targets, points=pts, lead_points=lead_pts, reg=reg, pages_by_folder=pages_by_folder,
                dates=dates, ranks=ranks, models=models, n_ranked=len(ranked), n_sol=len(sol), n_chk=len([r for r in chk if r[2]]),
                checkers=chk)


A_TIP = ''


def build_pages(pages, profiles, reg, dates):
    """Run after contributors.html is processed: nav, footer and scripts are taken from it."""
    import _contributors_page as CP
    s = (HERE / 'contributors.html').read_text(encoding='utf-8')
    shell = dict(
        head='\n'.join(re.findall(r'<link rel="(?:stylesheet|icon|apple-touch-icon)"(?![^>]*href="pg-)[^>]*>', s)),
        nav=re.search(r'<header class="nav">.*?</header>\n<div class="search" id="search".*?</div>\n</div>', s, re.S).group(0),
        footer=re.search(r'<footer>.*?</footer>', s, re.S).group(0),
        scripts='\n'.join(re.findall(r'<script src="[^"]+"></script>', s)))
    ctx = context(pages, profiles, reg, dates)
    global A_TIP
    import _analytics as A
    A_TIP = A.TIP_JS
    out = HERE / 'people'
    out.mkdir(exist_ok=True)
    keep = set()
    for c in CP.leads(reg):
        ent = CP.lead_entry(c['id'], ctx['tally'], ctx['real'])
        ctx['models'][c['id']] = project_models(ctx['real'], CP.own_targets(ctx['real']))
        f = out / f'{c["id"]}.html'; keep.add(f.name)
        f.write_text(one_page(c['id'], c, ent, ctx, shell), encoding='utf-8')
    for w, ent in ctx['ranked']:
        f = out / f'{w}.html'; keep.add(f.name)
        f.write_text(one_page(w, reg[w], ent, ctx, shell), encoding='utf-8')
    for f in out.glob('*.html'):
        if f.name not in keep: f.unlink()
    return len(keep)


if __name__ == '__main__':
    import sys
    if '--missing-bios' in sys.argv:
        reg = {c['id']: c for c in json.load(open(HERE.parent / 'contributors.json', encoding='utf-8'))['contributors']}
        miss = missing_bios(reg)
        for w in miss: print(w)
        print(f'result: {len(miss)} long notes without a bio')
