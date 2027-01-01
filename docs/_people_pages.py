"""docs/people/<id>.html: one page per contributor, from the credits in every profile.json (outcome.credits, _credits.py)
and the registry ../contributors.json (bio, and the fields a contributor chooses: highlights, orcid, affiliation, publications).
Four layouts, by how much they are credited on and for what (layout_of).  Also the helpers contributors.html and credits.html share: the model names a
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


# ---- which page a person gets ----------------------------------------------------------------------------------------
# One template does not suit someone credited once and someone credited 700 times (26 Dec 2026).  Four layouts:
#   scholar  every credit is for work the project builds on (a key or decipherment used, an earlier solution): no rank, points or badges
#   small    1-3 targets: a card for each, saying what they did and why it mattered; no rank, badges or charts
#   medium   4-30 targets: highlights, the list, one chart, then points and badges
#   large    more than 30 (and the lead): the same with the whole "At a glance" panel and filters over the list
SMALL, MEDIUM = 3, 30
SHOWN = 25              # rows of the list in the page itself; the rest are in people/all/<id>.html, fetched when asked for
HIGHLIGHTS = 3


def layout_of(c, ent):
    if c.get('kind') == 'lead': return 'large'
    if not any(cr['role'] in CR.DIRECT for _, cr in ent['items']): return 'scholar'
    n = len(ent['targets'])
    return 'small' if n <= SMALL else 'medium' if n <= MEDIUM else 'large'


def orcid_of(c):
    """'0000-0002-1825-0097' from the registry's orcid field, or from a url that is an ORCID record."""
    m = re.search(r'\b(\d{4}-\d{4}-\d{4}-\d{3}[\dX])\b', str(c.get('orcid') or (c.get('url') if 'orcid.org/' in str(c.get('url')) else '') or ''))
    return m.group(1) if m else ''


def orcid_ok(o):
    """The ISO 7064 check digit of an ORCID iD."""
    t = 0
    for d in o.replace('-', '')[:15]: t = (t + int(d)) * 2
    return re.fullmatch(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', o) is not None and 'X0123456789'.index(o[-1]) == ((12 - t % 11) % 11 + 1) % 11


def pins_of(c):
    """[(folder, why or '')] from the registry's highlights: a target folder, or {"target": folder, "why": one sentence}."""
    out = []
    for h in c.get('highlights') or []:
        if isinstance(h, str): out.append((h, ''))
        elif isinstance(h, dict) and h.get('target'): out.append((h['target'], h.get('why') or ''))
    return out


def registry_problems(reg, credited):
    """Mistakes in the fields a contributor chooses: highlights, orcid, affiliation, publications.
    credited: {id: set of target folders}."""
    out = []
    for w, c in reg.items():
        hs = c.get('highlights') or []
        if len(hs) > HIGHLIGHTS: out.append(f'{w}: {len(hs)} highlights, at most {HIGHLIGHTS} are shown')
        if len(pins_of(c)) != len(hs): out.append(f'{w}: a highlight is a target folder or {{"target": ..., "why": ...}}')
        for f, why in pins_of(c):
            if f not in credited.get(w, ()): out.append(f'{w}: highlight {f} is not a target they are credited on')
            if len(why) > WHY_MAX: out.append(f'{w}: the "why" of highlight {f} is {len(why)} characters, at most {WHY_MAX}')
        if c.get('orcid') and not orcid_ok(str(c['orcid'])): out.append(f'{w}: orcid {c["orcid"]!r} is not a valid ORCID iD (0000-0000-0000-0000)')
        if 'affiliation' in c and not (isinstance(c['affiliation'], str) and c['affiliation'].strip()): out.append(f'{w}: affiliation is not text')
        for p in c.get('publications') or []:
            if not (isinstance(p, dict) and p.get('title') and str(p.get('url', '')).startswith('http')): out.append(f'{w}: a publication needs a title and an http(s) url')
    return out


# ---- one target ------------------------------------------------------------------------------------------------------
def by_folder_of(ent, lead=False):
    by = collections.defaultdict(list)
    for f, c in ent['items']: by[f].append(c)
    if lead:
        for f in ent['targets']: by.setdefault(f, [])
    return by


def outcome_of(f, ctx):
    """(method or None, extent, share, what the share measures) of a target, from its page as everywhere else on the site, or from
    its own part when the page reports several targets, or from its profile when it has no page."""
    p, prof = ctx['pages_by_folder'].get(f), ctx['profiles'].get(f) or {}
    o = prof.get('outcome') or {}
    m, ext, frac, unit = (p or {}).get('method'), (p or {}).get('extent'), (p or {}).get('frac'), ''
    for part in (p or {}).get('parts') or []:
        if part[0] == f: m, ext, frac = part[1], part[2], o.get('fraction_read')
    if m not in M.METHODS:
        m = o.get('method') if o.get('method') in M.METHODS else None
        ext, frac = (M.extent(prof), o.get('fraction_read')) if m else (None, None)
    if not isinstance(frac, (int, float)): frac = None
    if p and p.get('frac_src') == 'coherent': unit = 'of the cipher coherent by tokens or lines'
    else: unit = 'of cipher words sure' if o.get('fraction_read_unit') == 'words' else 'of cipher tokens valued'
    return m, ext, frac, unit


def extent_html(m, ext, frac, unit):
    """How much of the text is out. A share is given for a partial reading, and for a complete one
    under 95%, and never rounds up to the 75% bar or to 100%."""
    if m in (None, M.NOT, M.NA) or ext in (None, 'n/a'): return ''
    if ext == 'none' or M.key_only(m, ext): return 'text not read'
    if ext == 'complete' and not (frac and frac < 0.95): return 'complete'
    if not frac: return 'partial'
    pct = 100 * frac
    s = f'{pct:.1f}' if (round(pct) >= 75 > pct or round(pct) == 100 > pct) else str(round(pct))
    return f'<span title="{s}% {unit}">{ext}, {s}%</span>'


def method_label(m): return M.LABEL[m] if m else 'not yet classified'


def method_text(f, m, ctx):
    """The method as a label; a target it does not apply to says why, as its badge does ("not a cipher")."""
    p = ctx['pages_by_folder'].get(f)
    return strip_tags(p['stt']) if m == M.NA and p else method_label(m)


def method_key(m): return M.KEY[m] if m else 'other'


def role_label(cr):
    return 'unpublished earlier solution' if cr['role'] == 'prior solution' and cr.get('published') is False else CR.ROLE_LABEL[cr['role']]


def roles_of(crs, lead=False):
    return list(dict.fromkeys(role_label(c) for c in crs)) or (['project target'] if lead else [])


def title_year_url(f, ctx):
    p = ctx['pages_by_folder'].get(f)
    if p: return p['title'], str(p['year']), f'{p["slug"]}.html'
    prof = ctx['profiles'].get(f) or {}
    ys = [d.get('year') for d in prof.get('documents') or [] if isinstance(d, dict) and isinstance(d.get('year'), int)]
    return e(prof.get('title') or f), str(min(ys)) if ys else '', f'{REPO}/tree/main/targets/{e(f)}'


def year_of(f, ctx):
    p = ctx['pages_by_folder'].get(f)
    if p: return p['y'] if isinstance(p.get('y'), (int, float)) and 'undated' not in str(p['year']).lower() else None
    y = title_year_url(f, ctx)[1]
    return int(y) if y else None


def credit_lines(crs):
    """Each credit on a target: what it is for, the note and the source."""
    out = []
    for c in crs:
        cov = f' for {e(c["covers"])}' if c.get('covers') else ''
        note = f': {e(c["note"])}' if c.get('note') else ''
        src = f' <a class="src" href="{e(c["source"])}" rel="noopener">source</a>' if str(c.get('source', '')).startswith('http') else ''
        when = f' <span class="cmuted">{day(c["date"])}</span>' if day(c.get('date')) else ''
        out.append(f'<p><b>{role_label(c)[:1].upper() + role_label(c)[1:]}{cov}</b>{note}{src}{when}</p>')
    return ''.join(out)


# ---- highlights --------------------------------------------------------------------------------------------------------
WHY_MAX = 240
strip_tags = lambda s: html.unescape(re.sub(r'<[^>]+>', '', str(s or ''))).strip()


def first_sentences(text, room=WHY_MAX):
    """The opening sentences of a write-up's card text that fit, whole ones where possible."""
    out, at = '', 0
    for m in re.finditer(r'(?<=[a-z0-9)”’%]{2})[.!?][”’)]?\s+(?=[“‘(]?[A-Z])', text):
        if re.search(r'\b(?:no|nos|fr|ms|mss|vol|ed|St|Mr|Dr|cat|bd|ff?|pp?|lat|ital|esp)$', text[:m.start()], re.I): continue
        if m.end() > room: break
        out, at = text[:m.end()].strip(), m.end()
    if len(text) <= room: return text
    return out if len(out) >= 50 else text[:room - 1].rsplit(' ', 1)[0].rstrip(' ,;:(') + '…'


def picture(f, ctx):
    """(html, credit): the cipher as it was written, or where no image may be shown, the ciphertext itself set in type."""
    import _manifest as MF, _images as IM, _openings as OP
    p = ctx['pages_by_folder'].get(f)
    if not p: return '', ''
    im = MF.IMAGES.get(p['slug'])
    if im and im[0].lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
        src = next((IM.COPIES[im[0]][w] for w in (800, 960, 480) if w in IM.COPIES.get(im[0], {})), im[0])
        return (f'<img src="{e(src)}" alt="{e(strip_tags(im[1]))}" loading="lazy" decoding="async">',
                f'Image: {strip_tags(im[2]).rstrip(".")}.' if len(im) > 2 and im[2] else '')
    t = OP.tokens(p['slug'], 210)
    return (f'<p translate="no" dir="auto">{t}</p>', 'From the ciphertext, as transcribed.') if t else ('', '')


def plaintext_line(f, ctx):
    """The line of the text the write-up opens with, and its English."""
    import _openings as OP
    p = ctx['pages_by_folder'].get(f)
    q = OP.quote(p, '') if p else ''
    if not q: return ''
    en = OP.english(p['slug'])
    if en and en.lower() in OP.text(q).lower(): en = ''
    if not re.search(r'[“”"«»„‘]', OP.text(q)): q = f'&ldquo;{q}&rdquo;'
    clear = ' <small>These words were written in clear.</small>' if OP.LINES.get(p['slug'], {}).get('note') == 'clear text' else ''
    return (f'<blockquote class="hq"><p dir="auto" translate="no">{q}</p>'
            + (f'<p class="hen" lang="en">&ldquo;{e(en)}&rdquo;</p>' if en else '') + f'{clear}</blockquote>')


def pick_highlights(c, ent, pr, ctx):
    """[(folder, why, pinned)]: the ones they chose first, then their best-scoring solves, then what else can be shown."""
    out = [(f, why, True) for f, why in pins_of(c) if f in ent['targets']][:HIGHLIGHTS]
    has = lambda f: f in ctx['pages_by_folder']
    rest = [f for _, f, _ in pr['solves'] if has(f)]
    by = by_folder_of(ent)
    rest += sorted((f for f in by if has(f)), key=lambda f: (min(CR.ROLES.index(x['role']) for x in by[f]), not picture(f, ctx)[0], not plaintext_line(f, ctx), f))
    # three telegrams of one series say less than three different ciphers: a second one waits until the others are placed
    series = lambda f: ' '.join(strip_tags(title_year_url(f, ctx)[0]).split()[:2])
    for repeats in (False, True):
        for f in rest:
            if len(out) >= HIGHLIGHTS: break
            if f not in {x[0] for x in out} and (repeats or series(f) not in {series(x[0]) for x in out}): out.append((f, '', False))
    return out


def highlight(f, crs, ctx, why='', full=False, lead=False):
    """One target as a card: the cipher, a line of what it says, why it matters, and what this person did. full: every credit
    with its note and source (the small and scholar pages, which have no list under the cards)."""
    p = ctx['pages_by_folder'].get(f)
    title, year, url = title_year_url(f, ctx)
    m, ext, frac, unit = outcome_of(f, ctx)
    pic, cred = picture(f, ctx)
    why = e(why) if why else e(first_sentences(strip_tags(p.get('blurb')))) if p else ''
    exh = extent_html(m, ext, frac, unit)
    meta = ' &middot; '.join(x for x in (year, f'<i class="mm-{method_key(m)}"></i>{e(method_text(f, m, ctx))}', exh) if x)
    did = credit_lines(crs) if full else f'<p><b>Their part:</b> {e(", ".join(roles_of(crs, lead)))}</p>' if crs else ''
    ext_link = '' if p else ' rel="noopener"'
    return (f'<article class="hcard{"" if pic else " nopic"}">'
            + (f'<figure{' class="op-cover"' if pic.startswith("<p") else ""}><a href="{url}" tabindex="-1" aria-hidden="true">{pic}</a>{f"<figcaption>{e(cred)}</figcaption>" if cred else ""}</figure>' if pic else '')
            + f'<div class="hbody"><p class="hmeta">{meta}</p><h3><a href="{url}"{ext_link}>{title}</a></h3>'
            + plaintext_line(f, ctx) + (f'<p class="hwhy">{why}</p>' if why else '') + (f'<div class="hdid">{did}</div>' if did else '')
            + f'<p class="hgo"><a href="{url}"{ext_link}>{"The write-up" if p else "The working notes"} &rarr;</a></p></div></article>')


# ---- the list ------------------------------------------------------------------------------------------------------------
def rows(ent, pr, ctx, lead=False):
    """Every target once: the row says what it is, how its text was obtained, how much is out and what the credit is for; opened,
    the row gives each credit's note and source. Oldest cipher first. Returns [(attributes, html)]."""
    by = by_folder_of(ent, lead)
    pts = {f: v for v, f, _ in pr['solves']}
    out = []
    for f in sorted(by, key=lambda f: (year_of(f, ctx) is None, year_of(f, ctx) or 0, f)):
        crs, p = by[f], ctx['pages_by_folder'].get(f)
        title, year, url = title_year_url(f, ctx)
        m, ext, frac, unit = outcome_of(f, ctx)
        y, lang = year_of(f, ctx), lang_of(ctx['profiles'].get(f) or {})
        rl = roles_of(crs, lead)
        last = max((str(c.get('date'))[:10] for c in crs if re.match(r'\d{4}-\d\d-\d\d', str(c.get('date')))), default='')
        if not last and p: last = ctx['dates'].get(p['slug'], {}).get('first', '')
        cent = century(y) if y and y > 0 else 'undated'
        at = dict(r='|'.join(rl), m=method_key(m), c=cent or 'undated', l=lang or 'not recorded', d=last, p=round(pts.get(f, 0)))
        attrs = ''.join(f' data-{k}="{e(v)}"' for k, v in at.items())
        ext_link = '' if p else ' rel="noopener"'
        tail = f'<a href="{url}"{ext_link}>{"The write-up" if p else "The working notes"} &rarr;</a>'
        if pts.get(f): tail += f' <span class="cmuted">{P.fmt(pts[f])} points</span>'
        out.append((at, f'<li{attrs}><details><summary><span class="wl-y">{e(short_year(year, y))}</span>'
                    f'<span class="wl-t"><a href="{url}"{ext_link}>{title}</a><small>{e(", ".join(rl))}</small></span>'
                    f'<span class="wl-m"><i class="mm-{method_key(m)}"></i>{e(method_text(f, m, ctx))}</span>'
                    f'<span class="wl-e">{extent_html(m, ext, frac, unit)}</span></summary>'
                    f'<div class="wl-d">{credit_lines(crs)}<p>{tail}</p></div></details></li>'))
    return out


def filters(rs, w):
    """The filters over the list, with a count for each choice. person.js runs them; without it the full list is a link away."""
    lab = {method_key(m): method_label(m) for m in [*M.METHODS, None]}
    order = {method_key(m): i for i, m in enumerate([*M.METHODS, None])}
    roles = collections.Counter(r for a, _ in rs for r in a['r'].split('|') if r)
    sel = []
    for key, name, cnt, show, sort in (
            ('r', 'Role', roles, lambda v: v, lambda kv: (-kv[1], kv[0])),
            ('m', 'Method', collections.Counter(a['m'] for a, _ in rs), lambda v: lab[v], lambda kv: order[kv[0]]),
            ('c', 'Century', collections.Counter(a['c'] for a, _ in rs), lambda v: v, lambda kv: (kv[0] == 'undated', int(re.match(r'\d*', kv[0]).group(0) or 0))),
            ('l', 'Language', collections.Counter(a['l'] for a, _ in rs), lambda v: v, lambda kv: (kv[0] == 'not recorded', -kv[1], kv[0]))):
        if len(cnt) < 2: continue
        sel.append(f'<label>{name}<select data-k="{key}"><option value="">All</option>'
                   + ''.join(f'<option value="{e(v)}">{e(show(v)[:1].upper() + show(v)[1:])} ({n:,})</option>' for v, n in sorted(cnt.items(), key=sort)) + '</select></label>')
    srt = [('', 'Oldest cipher first'), ('d', 'Latest credit first')] + ([('p', 'Most points first')] if any(a['p'] for a, _ in rs) else [])
    sel.append('<label>Order<select data-k="sort">' + ''.join(f'<option value="{k}">{v}</option>' for k, v in srt) + '</select></label>')
    return f'<form class="wfilt" hidden aria-label="Filter the list">{"".join(sel)}<button type="reset" hidden>Clear</button></form>'


def list_html(w, rs):
    """The list as the page carries it: the first rows, the filters, and the way to the rest."""
    n = len(rs)
    more = n > SHOWN
    all_url = f'people/all/{w}.html'
    return (f'<div class="wbox" data-n="{n}" data-step="{SHOWN}"{f""" data-all="{all_url}" """.rstrip() if more else ""}>'
            + (filters(rs, w) if n > SMALL else '')
            + f'<p class="wcount" role="status">{f"The first {SHOWN} of {n:,}" if more else f"{n:,} target{chr(115) if n != 1 else str()}"}</p>'
            + '<ul class="wlist">' + ''.join(h for _, h in rs[:SHOWN]) + '</ul>'
            + (f'<p class="wmore"><a class="btn alt" href="{all_url}">All {n:,} on one page</a></p>' if more else '') + '</div>')


def all_page(w, c, rs, css):
    """people/all/<id>.html: every row, opened by hand or fetched by person.js. Not for search engines: the person's page is."""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<base href="../../">
<title>{e(c["name"])}: every credit</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}{href(w)}">
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="pg-person.css?v={css}">
</head>
<body class="pg-person pg-all">
<main>
<p class="kicker"><a href="{href(w)}">&larr; {e(c["name"])}</a></p>
<h1>Every credit</h1>
<p>{len(rs):,} targets, oldest cipher first. Open a row for what the credit is for and its source.</p>
<ul class="wlist">
{chr(10).join(h for _, h in rs)}
</ul>
</main>
</body>
</html>
'''


# ---- the opening sentence ---------------------------------------------------------------------------------------------
def and_list(xs):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1] if xs else ''


def lede(c, ent, fg, ctx):
    """What this person did, in a sentence or two, counted from their credits: solutions first, then whatever they did most of."""
    word = lambda n: 'no one two three four five six seven eight nine'.split()[n] if n < 10 else f'{n:,}'
    n_of = lambda n, one, many=None: f'{word(n)} {one if n == 1 else many or one + "s"}'
    has = lambda *roles: {f for f, cr in ent['items'] if cr['role'] in roles}
    lead, nt = c.get('kind') == 'lead', len(ent['targets'])
    meth = lambda f: outcome_of(f, ctx)[0]
    allsol = has('solution', 'new cipher with solution')
    sol = set(fg['sol_targets']) & allsol           # the same targets as the "solutions" figure, less the re-solves
    key = {f for f in sol if meth(f) in M.KEY_RECOVERED}
    # a target whose text was not read is not "deciphered", and one read in part says so
    ext = {f: outcome_of(f, ctx)[1] for f in sol if meth(f) in (M.EXT_KEY, M.KNOWN, M.DECIPH) and outcome_of(f, ctx)[1] in ('complete', 'partial')}
    part = 'partial' in ext.values()
    extent = '' if not part else ' in part' if 'complete' not in ext.values() else ' in full or in part'
    first = []
    if lead: first.append(f'worked on {n_of(nt, "target")}')
    if key: first.append(f'recovered the key{"s" if len(key) > 1 else ""} of {n_of(len(key), "cipher")}')
    if ext: first.append(f'deciphered {f"{word(len(ext))} more" if key else n_of(len(ext), "cipher")}{extent} with an existing key or decipherment')
    used, prior, redone = has('key or decipherment used'), has('prior solution'), set() if lead else allsol - sol
    rest = [(len(redone), f're-solved {n_of(len(redone), "cipher")}'),
            (len(prior), f'is credited with an earlier solution of {n_of(len(prior), "cipher")}'),
            (len(used), f'is the source of a key or decipherment used on {n_of(len(used), "target")}'),
            (fg['n_new'], f'brought {n_of(fg["n_new"], "new cipher")} to the ledger'),
            (fg['n_chk'], f'checked {n_of(fg["n_chk"], "reading")}'),
            (fg['n_key'], f'corrected {n_of(fg["n_key"], "key")}'),
            (fg['n_tr'], f'transcribed or identified {n_of(fg["n_tr"], "document")}'),
            (len(has('historical research')), f'researched the history of {n_of(len(has("historical research")), "cipher")}'),
            (len(has('pointer')), f'pointed to sources for {n_of(len(has("pointer")), "target")}')]
    rest = [t for n, t in sorted((x for x in rest if x[0]), key=lambda x: -x[0])]
    if not lead and not first and sol: rest.insert(0, f'is credited with a solution on {n_of(len(sol), "target")}')
    s = and_list((first + rest)[:3])
    if not s: return ''
    s = re.sub(r'^is (?:the )?', '', s)
    s = s[0].upper() + s[1:] + '.'
    if nt > SMALL:
        ys = sorted(y for f in ent['targets'] if (y := year_of(f, ctx)) is not None and y < 2000)
        langs = collections.Counter(l for f in ent['targets'] if (l := lang_of(ctx['profiles'].get(f) or {})))
        l, ln = langs.most_common(1)[0] if langs else ('', 0)
        mostly = '' if ln * 2 <= nt else f'{"all" if ln == nt else "mostly"} in {l}'
        span = f'date from {year_word(ys[0])} to {year_word(ys[-1])}' if len(ys) * 2 > nt and int(ys[0]) != int(ys[-1]) else ''
        if span or mostly: s += f' The texts {span + (" and are " if mostly else "") if span else "are "}{mostly}.'
    return s


def year_word(y):
    return f'{-int(y)} BC' if y < 0 else str(int(y))


def short_year(year, y):
    """A date for the narrow column of the list: '11 – 20 February 1666' is 1666, '21 September 1638 – 25 August 1640' 1638–1640."""
    t = strip_tags(year)
    if re.fullmatch(r'-\d+', t): return year_word(int(t))
    if len(t) <= 12: return t or 'undated'
    ys = list(dict.fromkeys(re.findall(r'(?<!\d)(\d{3,4})(?!\d)', t)))
    about = 'c. ' if re.match(r'(?:c\.|ca\.|about|probably|perhaps|circa)', t, re.I) and ys else ''
    return about + (ys[0] if len(ys) == 1 else f'{ys[0]}–{ys[-1]}') if ys else t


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


def asset(name):
    return hashlib.sha1((HERE / name).read_bytes().replace(b'\r\n', b'\n')).hexdigest()[:8]


PERSON_CSS, PERSON_JS = asset('pg-person.css'), asset('person.js')


def honours_of(w, ent, fg, ctx):
    """One-off distinctions beside the tiered badges (_analytics.cabinet_html), and the oldest cipher whose key they recovered."""
    import _analytics as A
    pages_by_folder, r, st = ctx['pages_by_folder'], ctx['ranks'].get(w), fg['st']
    first = fg['ds'][0] if fg['ds'] else None
    hon, oldest = [], None
    if r:
        if r['points'] <= 10: hon.append(('top', 'Top 10 &middot; points', f'#{r["points"]} of {ctx["n_ranked"]}', 'Ranked by leaderboard points'))
        if r['targets'] <= 10: hon.append(('top', 'Top 10 &middot; targets', f'#{r["targets"]} of {ctx["n_ranked"]}', 'Ranked by targets credited'))
        if r.get('sol') and r['sol'] <= 10: hon.append(('top', 'Top 10 &middot; solutions', f'#{r["sol"]} of {ctx["n_sol"]}', 'Ranked by targets with a solution credit'))
        if r.get('chk') and r['chk'] <= 10: hon.append(('top', 'Top 10 &middot; checks', f'#{r["chk"]} of {ctx["n_chk"]}', 'Ranked by independent checks of readings'))
    pio = ctx.get('pioneers', {}).get(w)
    if pio: hon.append(('pioneer', 'Pioneer', f'#{pio} to be credited', f'Among the first ten contributors, by the date of their first direct contribution ({day(first)})'))
    # Oldest key recovered counts cryptanalysis only: a key recovered here (M.KEY_RECOVERED), not a text read with an existing
    # key or from an existing decipherment (9 Dec 2026, bdd9f4cb53b; lost in the badge-cabinet rewrite, restored 10 Dec).
    ys = [(pages_by_folder[f]['y'], f) for f in fg['sol_targets'] if A.dated(pages_by_folder.get(f, {})) and outcome_of(f, ctx)[0] in M.KEY_RECOVERED]
    if ys:
        oldest = min(ys)[1]
        hon.append(('oldest', 'Oldest key recovered', pages_by_folder[oldest]['year'],   # the page's year is HTML already (c. 1325&ndash;60)
                    'The oldest cipher whose key they recovered by cryptanalysis, whether or not its text is read: ' + plain_title(pages_by_folder[oldest])))
    if st['streak'] >= 3: hon.append(('streak', 'Streak', f'{st["streak"]} weeks running', 'Their longest run of consecutive weeks with a direct contribution'))
    return hon, oldest


def rank_line(w, pr, ctx, lead):
    """Rank and points in one line. Nobody is told how far behind they are."""
    how = f'<a href="{href(w)}#points">How points work</a>'
    if lead: return f'<p class="rkline">Project lead, not ranked &middot; {P.fmt(pr["total"])} points &middot; {how}</p>'
    r = ctx['ranks'].get(w)
    if not r or not pr['total']: return ''
    return f'<p class="rkline"><b>#{r["points"]}</b> of {ctx["n_ranked"]} by points &middot; {P.fmt(pr["total"])} points &middot; {how}</p>'


def glance_panel(w, ent, fg, ctx, oldest, whole):
    """One panel for when they work, what centuries and languages, and what they add. whole=False: the one chart that says most."""
    import _analytics as A
    pbf, st, ds = ctx['pages_by_folder'], fg['st'], fg['ds']
    tl = A.timeline(ent['targets'], pbf)
    langs = collections.Counter(l for f in ent['targets'] if (l := lang_of(ctx['profiles'].get(f) or {})))
    mix = A.mix_counts(ent)
    if not whole:
        if tl: return f'<div class="atg an"><div class="atg-w"><h3>Their ciphers by date</h3>{tl}</div></div>'
        if len(langs) > 1: return f'<div class="atg an"><div class="atg-w"><h3>Languages</h3>{A.hbars(langs.most_common(8), "targets")}</div></div>'
        return f'<div class="atg an"><div class="atg-w" id="mix"><h3>What they add</h3>{A.mix_bar(mix, "mixbar big")}</div></div>'
    facts = []
    if ds: facts += [('First credit', day(ds[0])), ('Latest credit', day(ds[-1])), ('Active weeks', f'{st["weeks"]}')]
    if oldest: facts.append(('Oldest key recovered', f'<a href="{pbf[oldest]["slug"]}.html">{pbf[oldest]["year"]}</a>'))
    models = ctx['models'].get(w) or {}
    if models:
        facts.append(('Models named in their credits', ', '.join(f'{e(l)} ({n:,})' for l, n in collections.Counter(models).most_common(5))))
    out = ''
    if facts: out += '<dl class="atg-f">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts) + '</dl>'
    if tl: out += f'<div class="atg-w"><h3>Their ciphers by date</h3>{tl}</div>'
    if ds: out += f'<div><h3>Days with a contribution</h3>{A.heatmap(ds, ctx["today"], big=True)}</div>'
    out += f'<div id="mix"><h3>What they add</h3>{A.mix_bar(mix, "mixbar big")}</div>'
    if len(langs) > 1: out += f'<div class="atg-w atg-l"><h3>Languages</h3>{A.hbars(langs.most_common(8), "targets")}</div>'
    return f'<div class="atg an">{out}</div>'


def publications(c, ent):
    """[(title, url)]: what they published, from the registry (publications, else their own link) and the sources of their credits."""
    out, seen = [], set()
    def add(title, url):
        k = re.sub(r'^https?://(www\.)?', '', url).rstrip('/').split('#')[0]
        if k not in seen: seen.add(k); out.append((title or (k if len(k) <= 70 else k[:68] + '…'), url))
    for p in c.get('publications') or []: add(p['title'], p['url'])
    u = str(c.get('url') or '')
    if u.startswith('http') and not re.match(r'https?://(github\.com|orcid\.org)/', u): add('', u)
    for _, cr in ent['items']:
        s = str(cr.get('source') or '')
        if s.startswith('http') and REPO not in s: add('', s)
    return out


def cite_box(w, c, ent, fg):
    """Cite this contributor's work: the words and the BibTeX (site.js copies them), like 'Cite this page' on a write-up."""
    names = c.get('citation_names') or [c['name']]
    n, ds, url = len(ent['targets']), fg['ds'], SITE + href(w)
    who = names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1]
    when = (f'first credit {day(ds[0])}' + (f', latest {day(ds[-1])}' if ds[-1] != ds[0] else '') + ', ') if ds else ''
    text = f'{who}, “Contributions to Cyphersolver” ({n:,} target{"s" if n != 1 else ""}), Cyphersolver, {when}{url}.'
    orc = orcid_of(c)
    bib = (f'@misc{{cyphersolver-{w},\n  author = {{{" and ".join("{" + x + "}" for x in names)}}},\n  title = {{Contributions to Cyphersolver}},\n'
           + (f'  year = {{{ds[-1][:4]}}},\n' if ds else '') + f'  howpublished = {{Cyphersolver}},\n  note = {{{n:,} target{"s" if n != 1 else ""}'
           + (f'; ORCID {orc}' if orc else '') + f'}},\n  url = {{{url}}}\n}}')
    return (f'<details class="cite" id="cite"><summary>Cite this contributor&rsquo;s work</summary><p class="citetext">{e(text)}</p>'
            f'<p class="citebtns"><button type="button" data-copy="{e(text)}">Copy citation</button><button type="button" data-copy="{e(bib)}">Copy BibTeX</button></p>'
            f'<p class="cmuted">To cite one reading, use &ldquo;Cite this page&rdquo; on its write-up.</p></details>')


def one_page(w, c, ent, ctx, shell):
    """(the page, the page of every row or None)."""
    import _analytics as A
    profiles, pages_by_folder = ctx['profiles'], ctx['pages_by_folder']
    lead, kind = c.get('kind') == 'lead', layout_of(c, ent)
    fg = figures(w, c, ent, ctx)
    st, ds, nt = fg['st'], fg['ds'], len(ent['targets'])
    url, gh, by = SITE + href(w), c.get('github') or [], by_folder_of(ent, lead)
    pr = ctx['points'].get(w) or ctx['lead_points'].get(w) or P.points(ent, profiles)
    said = lede(c, ent, fg, ctx)
    rs = rows(ent, pr, ctx, lead)
    # the sections, in order: (id, short name for the contents strip, heading, html); an empty one is left out
    secs = []
    add = lambda sid, short, head, h: secs.append((sid, short, head, h)) if h else None
    order = sorted(by, key=lambda f: (year_of(f, ctx) is None, year_of(f, ctx) or 0, f))
    if kind == 'small' or (kind == 'scholar' and nt <= SMALL):
        pins = dict((f, why) for f, why in pins_of(c))
        cards = '<div class="hcards">' + ''.join(highlight(f, by[f], ctx, pins.get(f, ''), full=True) for f in order) + '</div>'
        # #work and #credits are linked from contributors.html and from older links
        head = 'Work this project builds on' if kind == 'scholar' else 'What they contributed'
        add('work', 'Their work', head, '<span id="credits"></span>' + cards)
    else:
        hi = pick_highlights(c, ent, pr, ctx)
        if hi:
            intro = 'Chosen by them.' if all(x[2] for x in hi) else ''
            add('best', 'Highlights', 'Highlights', (f'<p>{intro}</p>' if intro else '') + '<div class="hcards">'
                + ''.join(highlight(f, by.get(f, []), ctx, why, lead=lead) for f, why, _ in hi) + '</div>')
        note = ('An earlier solution that was never published is marked as unpublished and is credited only with the solver&rsquo;s agreement.'
                if any(cr.get('published') is False for _, cr in ent['items']) else '')
        head = 'Work this project builds on' if kind == 'scholar' else 'The project&rsquo;s targets' if lead else 'Everything they are credited on'
        log = (f'<details class="plog"><summary>Full credit record</summary><p>{e(c["note"])}</p></details>' if (c.get('note') or '').strip() not in ('', short_desc(c)) else '')
        add('work', 'Targets', head, f'<span id="credits"></span><p>Open a row for what the credit is for and its source. The <a href="glossary.html">methods</a> say how each text was obtained. {note}</p>'
            + list_html(w, rs) + log)
    if kind == 'scholar':
        pubs = publications(c, ent)
        if pubs: add('publications', 'Publications', 'Published work', '<p>Where the keys, editions and solutions credited here were published.</p><ul class="pubs">'
                     + ''.join(f'<li><a href="{e(u)}" rel="noopener">{e(t)}</a></li>' for t, u in pubs) + '</ul>')
    if kind in ('medium', 'large'):
        hon, oldest = honours_of(w, ent, fg, ctx)
        add('activity', 'At a glance', 'At a glance', glance_panel(w, ent, fg, ctx, oldest, kind == 'large') + '<div id="web"></div>')
        label = lambda f: plain_title(pages_by_folder[f]) if f in pages_by_folder else ((profiles.get(f) or {}).get('title') or f)
        pts = (f'<div class="an pcols{"" if pr.get("curve") else " solo"}"><div>{P.breakdown_html(pr)}'
               f'<details class="phow"><summary>How points are worked out</summary><p>{P.EXPLAIN} <a href="contributors.html#points">The scoring in full &rarr;</a></p></details></div>'
               + (P.curve_svg(pr, label) if pr.get('curve') else '') + '</div>') if pr['total'] else ''
        cab = (f'<h3 class="listhead" id="badges">Badges</h3><p>Eleven badges in five tiers each, earned from the credits above. Honours are one-off distinctions. '
               f'<a href="contributors.html#badges">Who holds what &rarr;</a></p><div class="an">{A.cabinet_html(st, hon)}</div>') if any(b[2] for b in A.badges(st)) or hon else ''
        add('points', 'Points and badges' if pts and cab else 'Points' if pts else 'Badges', 'Points and badges' if pts and cab else 'Points' if pts else 'Badges', pts + cab)
    want = '\n'.join(['What should change:', '', '', 'Optional, for the page itself:', '- ORCID iD: ', '- Affiliation: ',
                      f'- Up to {HIGHLIGHTS} targets to show first, each with a sentence on why it matters: ', '- Publications (title and link): '])
    issue = f'{REPO}/issues/new?' + urllib.parse.urlencode({'title': f'Contributor page: {c["name"]}', 'body': f'Page: {url}\n\n{want}\n'})
    add('correct', 'Is this you?', 'Is this you?', f'<p>You can choose the {"three " if nt > SMALL else ""}readings shown first, and add your ORCID iD, affiliation and publications. '
        f'If a credit is missing or wrong, or you want your name, link or picture shown differently, say so too: '
        f'<a href="{e(issue)}" rel="noopener">open an issue</a> or write through <a href="contribute.html#email">the contact address</a>. '
        f'Your picture is your GitHub avatar, shown only when your GitHub login is on record.</p>')

    # ---- the hero
    orc = orcid_of(c)
    links = ''.join(f'<a href="https://github.com/{e(g)}" rel="noopener">github.com/{e(g)}</a>' for g in gh)
    if c.get('url') and not re.match(r'https://(github\.com|orcid\.org)/', str(c['url'])):
        shown = re.sub(r'^https?://(www\.)?', '', c['url']).rstrip('/')
        links += f'<a href="{e(c["url"])}" rel="noopener">{e(shown if len(shown) <= 60 else shown.split("/")[0])}</a>'
    if orc: links += f'<a href="https://orcid.org/{orc}" rel="noopener">ORCID {orc}</a>'
    aff = f'<p class="paff">{e(c["affiliation"])}</p>' if c.get('affiliation') else ''
    ribbon = '' if kind in ('small', 'scholar') else '<ul class="ribbon">' + ''.join(
        f'<li><a href="{href(w)}#{to}"><b>{n:,}</b><span>{one if n == 1 else many}</span></a></li>' for n, one, many, to in (
            (nt, 'target', 'targets', 'work'), (pr['n_full'], 'full solve', 'full solves', 'work'), (fg['n_sol'], 'solution', 'solutions', 'work'),
            (fg['n_new'], 'new cipher', 'new ciphers', 'work'), (fg['n_chk'], 'check', 'checks', 'work'), (fg['n_key'], 'key correction', 'key corrections', 'work'),
            (fg['n_tr'], 'transcription or identification', 'transcriptions and identifications', 'work')) if n) + '</ul>'
    if ribbon.count('<li>') < 2: ribbon = ''          # one figure on its own says nothing the opening sentence has not
    share = 'https://x.com/intent/post?' + urllib.parse.urlencode({'text': f'{c["name"]} on Cyphersolver, the open ledger of historical ciphers', 'url': url})
    pages = any(f in pages_by_folder for f in ent['targets'])
    kicker = 'Project lead' if lead else 'Earlier scholarship' if kind == 'scholar' else 'Contributor'
    first = f' &middot; first credit {day(ds[0])}' if ds else ''
    # pg-person.css sizes the disc, smaller on a phone; an inline size on the initials would beat it and cover the name
    face = avatar(c, 116, 'pav').replace(' loading="lazy"', '').replace(' style="width:116px;height:116px"', '')
    # <base href="../"> makes a bare #id point at the site root, so in-page links carry the page's own path
    toc = ('<nav class="toc" aria-label="On this page"><span>On this page</span>' + ''.join(f'<a href="{href(w)}#{i}">{s}</a>' for i, s, _, _ in secs) + '</nav>') if len(secs) > 3 else ''
    sections = '\n'.join(f'<h2 id="{i}">{"" if kind in ("small", "scholar") else f"""<span class="num">{n:02d}</span> """}{h}</h2>\n{x}' for n, (i, _, h, x) in enumerate(secs, 1))
    body = f'''<section class="hero phero p-{kind}">
  <p class="kicker"><a href="contributors.html">Contributors</a> &middot; {kicker}{first}</p>
  <div class="pid">{A.mix_ring(A.mix_counts(ent), face) if kind in ("medium", "large") else f'<div class="pring">{face}</div>'}<div><h1>{e(c["name"])}</h1>{aff}<p class="plinks">{links}</p></div></div>
  {f'<p class="plede">{e(said)}</p>' if said else ''}
  {f'<p class="sub pbio">{e(short_desc(c))}</p>' if short_desc(c) else ''}
  {rank_line(w, pr, ctx, lead) if kind in ("medium", "large") else ''}
  <div class="pshare">{f'<a class="btn alt" href="writeups.html#by={w}">Their write-ups, filtered</a>' if pages and nt > SMALL else ''}<button type="button" class="btn alt" data-copy="{url}">Copy link</button><a class="btn alt" href="{e(share)}" rel="noopener">Share on X</a></div>
  {cite_box(w, c, ent, fg) if kind != 'scholar' else ''}
  {ribbon}
</section>

<main>
{toc}
{sections}
</main>
'''
    title = f'{c["name"]} — ' + ('earlier scholarship' if kind == 'scholar' else 'project lead' if lead else 'contributor')
    desc = f'{c["name"]} on Cyphersolver: {said or short_desc(c)}'
    same = [f'https://github.com/{g}' for g in gh] + ([f'https://orcid.org/{orc}'] if orc else [])
    crumbs = json.dumps({'@context': 'https://schema.org', '@type': 'ProfilePage', 'mainEntity': {
        '@type': 'Person', 'name': c['name'], **({'sameAs': same} if same else {}),
        **({'identifier': {'@type': 'PropertyValue', 'propertyID': 'ORCID', 'value': orc}} if orc else {}),
        **({'affiliation': {'@type': 'Organization', 'name': c['affiliation']}} if c.get('affiliation') else {})},
        'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': n, 'name': name, 'item': item} for n, (name, item) in enumerate(
                (('Cyphersolver', SITE), ('Contributors', SITE + 'contributors.html'), (c['name'], url)), 1)]}},
        ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    card = HERE / 'people' / 'cards' / f'{w}.jpg'
    if card.is_file(): og_img, tw = f'{SITE}people/cards/{w}.jpg', 'summary_large_image'
    else: og_img, tw = (f'https://github.com/{gh[0]}.png?size=400' if gh else f'{SITE}hero_poster.png'), 'summary'
    page = f'''<!DOCTYPE html>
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
<meta name="twitter:card" content="{tw}">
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
<script src="person.js?v={PERSON_JS}" defer></script>
<script>{A_TIP}</script>
</body>
</html>
'''
    listed = 'class="wbox"' in sections and len(rs) > SHOWN
    return page, all_page(w, c, rs, PERSON_CSS) if listed else None


def share_card(w, c, ent, ctx):
    """What the preview image of a page shows (tools/make_person_cards.py): the name, and their best solve with its picture."""
    import _manifest as MF
    pr = ctx['points'].get(w) or ctx['lead_points'].get(w) or P.points(ent, ctx['profiles'])
    hi = pick_highlights(c, ent, pr, ctx)
    pbf = ctx['pages_by_folder']
    f = next((f for f, _, _ in hi if f in pbf), None)
    im = MF.IMAGES.get(pbf[f]['slug']) if f else None
    kind = layout_of(c, ent)
    return dict(name=c['name'], kicker='Project lead' if kind == 'large' and c.get('kind') == 'lead' else 'Earlier scholarship' if kind == 'scholar' else 'Contributor',
                line=c.get('affiliation') or '', title=plain_title(pbf[f]) if f else '', year=strip_tags(pbf[f]['year']) if f else '',
                image=im[0] if im and im[0].lower().endswith(('.jpg', '.jpeg', '.png', '.webp')) else '',
                cipher='' if im or not f else cipher_text(pbf[f]['slug']))


def cipher_text(slug):
    import _openings as OP
    return strip_tags(OP.tokens(slug, 160))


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
    (out / 'all').mkdir(parents=True, exist_ok=True)
    people = [(c['id'], c, CP.lead_entry(c['id'], ctx['tally'], ctx['real'])) for c in CP.leads(reg)]
    for w, _, _ in people: ctx['models'][w] = project_models(ctx['real'], CP.own_targets(ctx['real']))
    people += [(w, reg[w], ent) for w, ent in ctx['ranked']]
    bad = registry_problems(reg, {w: set(ent['targets']) for w, _, ent in people})
    for x in bad: print('contributors.json: ' + x)
    make_cards({w: share_card(w, c, ent, ctx) for w, c, ent in people})
    keep, full = set(), set()
    for w, c, ent in people:
        page, every = one_page(w, c, ent, ctx, shell)
        (out / f'{w}.html').write_text(page, encoding='utf-8'); keep.add(f'{w}.html')
        if every: (out / 'all' / f'{w}.html').write_text(every, encoding='utf-8'); full.add(f'{w}.html')
    for folder, names in ((out, keep), (out / 'all', full)):
        for f in folder.glob('*.html'):
            if f.name not in names: f.unlink()
    return len(keep)


def make_cards(cards):
    """The preview images, where Pillow is installed (the build itself needs only the standard library; CI installs it)."""
    import sys
    tools = str(HERE.parent / 'tools')
    if tools not in sys.path: sys.path.append(tools)
    import make_person_cards
    print('person cards:', make_person_cards.make(cards))


if __name__ == '__main__':
    import sys
    if '--missing-bios' in sys.argv:
        reg = {c['id']: c for c in json.load(open(HERE.parent / 'contributors.json', encoding='utf-8'))['contributors']}
        miss = missing_bios(reg)
        for w in miss: print(w)
        print(f'result: {len(miss)} long notes without a bio')
