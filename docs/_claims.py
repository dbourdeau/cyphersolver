"""Which Unsolved Catalogue entries a target folder has taken up, read from the head of targets/<folder>/NOTES.md.

The catalogue's "attempted, open" tag is only set by the /writeup skill when a target closes, so an entry worked on
for days still showed as open (no. 450, duben1764, 27 Oct 2026). The catalogue build and the write-up audit read the
claims here instead.

A folder claims catalogue number N when the first twenty lines of its notes name it in the title line, or at the
start of a line or sentence: "Catalogue 450.", "Catalogue item 213 (class C)", "Unsolved Catalogue no. 450",
"Target: catalogue 217". A number named mid-sentence ("then test Fernando Teles de Faro (catalogue 385) as the
writer", "from `targets/kaa4591/` (catalogue 161)") points at someone else's entry and is not a claim.

The folder's state is its Status line in the first forty lines (CLAUDE.md): 'in progress', 'no write-up', or
'closed' for anything else, including no Status line (a finished target).
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NUMS = r'(\d{1,4}(?:\s*(?:\+|,|and|&)\s*\d{1,4})*)\b'      # ids passed 999 in Oct 2026
IN_TITLE = re.compile(r'(?i)\b(?:catalogue(?: entry| items?| nos?\.?)?|cat\.) ?\**' + NUMS)
AT_START = re.compile(r'(?:^[-*>\s]*|[.:;]\**\s+)(?:\**\s*)(?:Unsolved Catalogue|Catalogue|Target: catalogue)'
                      r'(?: entry| items?| nos?\.?)? ?\**' + NUMS, re.M)      # the number may be bold: "Catalogue **2393**" (2393 missed, 25 Nov 2026)
STATUS = re.compile(r'^\**Status(?::\**|\**:)\s*\**\s*(.*)$', re.I | re.M)


def state(head):
    m = STATUS.search(head)
    s = (m.group(1) if m else '').lower()
    return 'in progress' if s.startswith('in progress') else 'no write-up' if s.startswith('no write') else 'closed'


def claims():
    """{catalogue id: [(folder, state, status line)]}, folders in name order."""
    out = {}
    for notes in sorted((ROOT / 'targets').glob('*/NOTES.md')):
        try: lines = notes.read_text(encoding='utf-8').splitlines()
        except (OSError, UnicodeDecodeError): continue
        head = '\n'.join(lines[:40])
        m = STATUS.search(head)
        st, line = state(head), (m.group(1).strip() if m else '')
        title = next((l for l in lines[:5] if l.startswith('#')), lines[0] if lines else '')   # Status may come first (hm64)
        found = [x for mm in IN_TITLE.finditer(title) for x in re.findall(r'\d+', mm.group(1))]
        found += [x for mm in AT_START.finditer('\n'.join(lines[1:20])) for x in re.findall(r'\d+', mm.group(1))]
        for n in dict.fromkeys(int(x) for x in found):
            out.setdefault(n, []).append((notes.parent.name, st, line))
    return out


LOOSE = re.compile(r'(?i)\b(?:catalogue|cat\.)(?: entry| items?| nos?\.?)? ?\**(\d{3,4})\b')


def unclaimed():
    """In-progress folders whose head names a catalogue number that claims() does not pick up: a missed claim leaves
    the entry showing Open while someone works on it (George Lasry, 25 Nov 2026, catalogue 2393). [(folder, [ids])]"""
    got = {f for cl in claims().values() for f, _, _ in cl}
    out = []
    for notes in sorted((ROOT / 'targets').glob('*/NOTES.md')):
        if notes.parent.name in got: continue
        try: head = '\n'.join(notes.read_text(encoding='utf-8').splitlines()[:20])
        except (OSError, UnicodeDecodeError): continue
        if state(head) != 'in progress': continue
        ids = list(dict.fromkeys(LOOSE.findall(head)))
        if ids: out.append((notes.parent.name, ids))
    return out


def in_progress(claimants):
    """The claimants still being worked: 'in progress' first, the rule the catalogue tag follows."""
    return [c for c in claimants if c[1] == 'in progress']


# ---- claims announced on GitHub (8 Dec 2026) --------------------------------------------------------------------------
# A target folder claims an entry only once its work is merged. Someone working outside the repository announces it with
# the "Working on it" issue form (.github/ISSUE_TEMPLATE/claim.yml, label "claim"), and an open pull request that names
# a catalogue number in its title claims it too. The build lists both with gh (the rebuild workflow has a token) and
# keeps the last list in docs/_claims_remote.json, so a build without gh or network shows the claims it last saw.
# A claim is soft: it asks others to coordinate, it reserves nothing. One with no activity for STALE_DAYS stops counting.
import json, datetime

CACHE = ROOT / 'docs' / '_claims_remote.json'
STALE_DAYS = 14
FIELD = re.compile(r'^###\s+(.+?)\s*$\n+(.*?)(?=^###\s|\Z)', re.M | re.S)
CAT_IN_TEXT = re.compile(r'(?i)\b(?:catalogue|cat\.|solve/)\s*(?:no\.?\s*|entry\s*|#\s*)?(\d{1,4}(?:\s*(?:,|and|&|\+)\s*\d{1,4})*)\b')
WORKING_ON = re.compile(r'(?i)^\s*working on:?\s*(?:catalogue\s*|cat\.\s*)?(?:no\.?\s*)?#?(\d{1,4}(?:\s*(?:,|and|&|\+)\s*#?\d{1,4})*)\b')


def cat_ids(text):
    """Catalogue numbers named in a title or field: "catalogue 4135 and 4137", "solve/450", a claim's "Working on #2575"."""
    out = [x for m in CAT_IN_TEXT.finditer(text or '') for x in re.findall(r'\d{1,4}', m.group(1))]
    m = WORKING_ON.match(text or '')
    if m: out += re.findall(r'\d{1,4}', m.group(1))
    return out


def _gh(args):
    import subprocess
    r = subprocess.run(['gh', *args], capture_output=True, text=True, encoding='utf-8', timeout=40, cwd=ROOT)
    if r.returncode != 0: raise RuntimeError(r.stderr[:200])
    return json.loads(r.stdout)


def fields(body):
    """{label: value} of an issue form's body ("### Label" then the answer); '_No response_' is empty."""
    out = {}
    for m in FIELD.finditer(body or ''):
        v = m.group(2).strip()
        out[m.group(1).strip().lower()] = '' if v == '_No response_' else v
    return out


def fetch():
    """Open claim issues and open pull requests, from gh; None when gh is unavailable."""
    cols = 'number,title,body,author,createdAt,updatedAt,url'
    try:
        # by the form's label, and by its title (a claim opened without the form). A token that cannot read issues makes
        # the label query fail, while the title search would quietly come back empty: treat that as no answer, keep the cache
        issues = _gh(['issue', 'list', '--state', 'open', '--label', 'claim', '--limit', '200', '--json', cols])
        seen = {i['number'] for i in issues}
        issues += [i for i in _gh(['issue', 'list', '--state', 'open', '--search', 'in:title "Working on"', '--limit', '200', '--json', cols])
                   if i['number'] not in seen and (i.get('title') or '').lower().startswith('working on')]
        prs = _gh(['pr', 'list', '--state', 'open', '--limit', '200', '--json', 'number,title,author,createdAt,updatedAt,url,isDraft'])
    except Exception:
        return None
    return {'issues': issues, 'prs': prs}


def remote_raw():
    data = fetch()
    if data is not None:
        CACHE.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')
        return data
    try: return json.loads(CACHE.read_text(encoding='utf-8'))
    except (OSError, ValueError): return {'issues': [], 'prs': []}


def remote(today=None):
    """{catalogue id: [claim]} from GitHub, newest activity first. A claim is a dict: kind ('issue' or 'pr'), number,
    url, login, who (the name given in the form, else the login), model, plan, since, updated, stale."""
    today = today or datetime.date.today().isoformat()
    cutoff = (datetime.date.fromisoformat(today) - datetime.timedelta(STALE_DAYS)).isoformat()
    out = {}
    raw = remote_raw()
    for it in raw.get('issues') or []:
        f = fields(it.get('body'))
        ids = re.findall(r'\d{1,4}', f.get('catalogue number', '') or f.get('catalogue number(s)', ''))
        ids += cat_ids(f.get('or a page on the site', ''))
        ids += cat_ids(it.get('title'))
        login = (it.get('author') or {}).get('login') or ''
        c = dict(kind='issue', number=it['number'], url=it['url'], login=login, who=f.get('who is working on it') or (f'@{login}' if login else 'someone'),
                 model=f.get('agent and model') or '', plan=f.get('plan') or '', since=(it.get('createdAt') or '')[:10],
                 updated=(it.get('updatedAt') or '')[:10])
        c['stale'] = c['updated'] < cutoff
        for n in dict.fromkeys(int(x) for x in ids): out.setdefault(n, []).append(c)
    for pr in raw.get('prs') or []:
        ids = cat_ids(pr.get('title'))
        if not ids: continue
        login = (pr.get('author') or {}).get('login') or ''
        c = dict(kind='pr', number=pr['number'], url=pr['url'], login=login, who=f'@{login}' if login else 'someone', model='', plan=pr.get('title') or '',
                 since=(pr.get('createdAt') or '')[:10], updated=(pr.get('updatedAt') or '')[:10], draft=bool(pr.get('isDraft')))
        c['stale'] = c['updated'] < cutoff
        for n in dict.fromkeys(int(x) for x in ids): out.setdefault(n, []).append(c)
    for n in out: out[n].sort(key=lambda c: c['updated'], reverse=True)
    return out


def active(cl):
    return [c for c in cl if not c['stale']]
