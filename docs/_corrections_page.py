"""corrections.html: the public log of corrections, built from docs/corrections.json (16 Nov 2026).

Each entry: date (ISO), pages (write-up slugs), what changed, reported_by, why. Newest first. A published claim,
count or reading that is corrected or withdrawn gets an entry here as well as its dated note on the page.
Key credits and corrected image checks from the profiles appear below the curated log.
"""
import json, html, pathlib, datetime, re

import _credits as CR
import _methods as M

HERE = pathlib.Path(__file__).parent


REPO = 'https://github.com/dbourdeau/cyphersolver'
MONTHS = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'June', 'July', 'Aug', 'Sept', 'Oct', 'Nov', 'Dec')
KIND = {
    'credit': 'key corrected or extended',
    'check': 'checked on the image by a person',
    'blind': 'checked blind on the image by a person',
}


def esc(t):
    return html.escape(str(t))


def fmt(d):
    """YYYY, YYYY-MM or YYYY-MM-DD, as the site writes dates."""
    parts = (d or '').split('-')
    if len(parts) == 3:
        try:
            stamp = datetime.date.fromisoformat(d)
            return f'{stamp.day} {MONTHS[stamp.month - 1]} {stamp.year}'
        except ValueError:
            return esc(d)
    if len(parts) == 2 and all(x.isdecimal() for x in parts) and 1 <= int(parts[1]) <= 12:
        return f'{MONTHS[int(parts[1]) - 1]} {parts[0]}'
    return esc(d or 'undated')


def checks_of(prof):
    hc = ((prof or {}).get('outcome') or {}).get('human_check')
    return [h for h in (hc if isinstance(hc, list) else [hc] if hc else []) if isinstance(h, dict)]


def entries(profiles):
    out = []
    for folder, prof in profiles.items():
        for c in CR.credits_of(prof):
            if c.get('role') == 'key corrected' and c.get('published') is not False:
                out.append(dict(folder=folder, kind='credit', date=c.get('date') or '', who=c.get('who'),
                                what=c.get('note') or '', source=c.get('source') or ''))
        for h in checks_of(prof):
            if h.get('result') == 'corrected':
                what = '. '.join(x for x in (h.get('passage'), h.get('note')) if x)
                blind = re.search(r'\bblind(?:ly)?\b', what, re.I) and not re.search(
                    r"\b(?:not|non|no)[ -]blind\b|\bwithout blind\b", what, re.I)
                kind = 'blind' if blind else 'check'
                out.append(dict(folder=folder, kind=kind, date=h.get('date') or '', by=h.get('by') or '',
                                what=what, source=''))
    out.sort(key=lambda e: (e['date'], e['folder']), reverse=True)
    return out


def link_html(e):
    src = e['source']
    m = re.match(r'https://github\.com/dbourdeau/cyphersolver/(issues|pull)/(\d+)(?:[/?#]|$)', src)
    if m: return f'<a href="{esc(src)}" rel="noopener">{"issue" if m.group(1) == "issues" else "PR"} #{m.group(2)}</a>'
    if src.startswith(('http://', 'https://')): return f'<a href="{esc(src)}" rel="noopener">source &#8599;</a>'
    label = r'(issue|pull request|PR)\s+#(\d+)'
    mention = re.search(label, src, re.I) or re.search(label, e['what'], re.I)
    if mention:
        section = 'issues' if mention[1].lower() == 'issue' else 'pull'
        return f'<a href="{REPO}/{section}/{mention[2]}" rel="noopener">#{mention[2]}</a>'
    if re.fullmatch(r'(targets|research)/[\w./-]+', src) and '..' not in src.split('/'):
        return f'<a href="{REPO}/blob/main/{esc(src)}" rel="noopener">file &#8599;</a>'
    return esc(src) if src else '&ndash;'


def target_html(e, folder_page, paths):
    p = folder_page.get(e['folder'])
    if p: return f'<a href="{esc(p["slug"])}.html">{p["label"]}</a> <span class="yr">{p["year"]}</span>'
    path = paths.get(e['folder'])
    rel = path.parent.relative_to(M.ROOT).as_posix() if path else f'targets/{e["folder"]}'
    return f'<a href="{REPO}/tree/main/{esc(rel)}" rel="noopener">{esc(e["folder"])}</a>'


def who_html(e, contrib):
    if e['kind'] != 'credit': return esc(e['by'])
    c = contrib.get(e['who'])
    return f'<a href="contributors.html#{esc(e["who"])}">{esc(c["name"])}</a>' if c else esc(e['who'] or '')


def profile_section(folder_page, profiles, contrib):
    paths = M.profile_paths()
    records = entries(profiles)
    body = ''.join(
        f'<tr><td class="date"><time datetime="{esc(e["date"])}">{fmt(e["date"])}</time></td>'
        f'<td>{target_html(e, folder_page, paths)}</td><td>{KIND[e["kind"]]}</td>'
        f'<td>{esc(e["what"])}</td><td>{who_html(e, contrib)}</td><td>{link_html(e)}</td></tr>\n'
        for e in records)
    return (
        '<section aria-labelledby="profile-corrections">\n'
        '<h2 id="profile-corrections">Corrections recorded in the profiles</h2>\n'
        '<p>These entries record keys corrected or extended and readings corrected after a person checked the image.</p>\n'
        '<div class="tw"><table><thead><tr><th>Date</th><th>Target</th><th>Kind</th>'
        '<th>Note in the profile</th><th>By</th><th>Source</th></tr></thead>\n'
        f'<tbody>\n{body}</tbody></table></div>\n</section>\n'
    ) if records else ''


def build_html(version='', *, folder_page=None, profiles=None, contrib=None,
               author='Daniel Bourdeau, Brice Dudout, George Lasry and contributors'):
    data = json.loads((HERE / 'corrections.json').read_text(encoding='utf-8'))
    rows = sorted(data['corrections'], key=lambda c: c['date'], reverse=True)
    e = lambda s: html.escape(s, quote=False)
    def when(iso):
        d = datetime.date.fromisoformat(iso)
        return f'{d.day} {d:%B %Y}'
    def pages(ps):
        out = []
        for p in ps:
            out.append(f'<a href="{p}.html">{p}</a>' if (HERE / f'{p}.html').exists() else f'<span translate="no">{p}</span>')
        return ', '.join(out)
    items = ''.join(
        f'<article class="corr" id="c{i}">\n<h3><time datetime="{c["date"]}">{when(c["date"])}</time></h3>\n'
        f'<p>{e(c["what"])}</p>\n<dl class="gloss">\n' + (f'<dt>Pages</dt><dd>{pages(c["pages"])}</dd>\n' if c["pages"] else '') +
        f'<dt>Reported by</dt><dd>{e(c["reported_by"])}</dd>\n<dt>Why it was wrong</dt><dd>{e(c["why"])}</dd>\n</dl>\n</article>\n'
        for i, c in enumerate(rows, 1))
    section = profile_section(
        folder_page or {}, CR.load_all() if profiles is None else profiles,
        CR.registry() if contrib is None else contrib)
    page = (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>Corrections &mdash; published changes and keys corrected or extended</title>\n'
        '<meta name="description" content="The log of corrections to readings, counts and claims published on Cyphersolver: '
        'date, pages, what changed, who reported it and why it was wrong.">\n'
        f'<link rel="stylesheet" href="style.css?v={version}">\n</head>\n<body id="top">\n<!-- site:nav -->\n\n'
        '<section class="hero">\n  <p class="kicker">Reference &middot; corrections</p>\n  <h1>Corrections</h1>\n'
        '  <p class="sub">What this site has published and then had to correct or withdraw: the date, the pages, what '
        'changed, who reported it and why it was wrong. Newest first. A reading here stays open to correction; '
        'every page footer has a &ldquo;Contest or verify this reading&rdquo; link. The profiles also record keys corrected or extended.</p>\n'
        f'  <p class="meta">{esc(author)}</p>\n</section>\n\n<main>\n\n'
        f'<p>{len(rows)} entries. The log starts on 16 November 2026; earlier entries were gathered from the dated notes '
        'already on the pages and in the repository, and are not complete before that date. The full history of every '
        'file is in the <a href="https://github.com/dbourdeau/cyphersolver/commits/main" rel="noopener">repository</a>.</p>\n\n'
        f'{items}\n{section}</main>\n<!-- site:footer -->\n</body>\n</html>\n')
    (HERE / 'corrections.html').write_text(page, encoding='utf-8')
    return len(rows)


if __name__ == '__main__':
    print(build_html(), 'corrections')
