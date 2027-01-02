"""Poll George Lasry's WWI Cipher Repository and compare it with this repository. Two jobs, his request of 31 Dec 2026:

    python tools/ww1_poll.py sync                 twice a week: where are our records behind his (readings, credits)?
    python tools/ww1_poll.py unsolved             once a week: which of his unsolved messages do we not hold?
    python tools/ww1_poll.py report sync|unsolved the same report again from the saved state, no network
    python tools/ww1_poll.py apply sync|unsolved  write catalogue.json in this checkout (never targets/ or docs/)

Permission: https://www.ww1ciphers.com/terms#cyphersolver allows automated retrieval "to compare readings and credits".
It does not allow AI training or republication. So only facts are kept (title, date, archive reference, status, credit
line, how many groups have a reading): never a transcript, a key or a reading.

His Unsolved list (about 700 pages) is walked first. Message pages are opened only for messages we link that are not on
it. Requests are paced (--rate a second, all threads together), and the run stops at the first 403 or 429. The state is
saved as it goes, so an interrupted run resumes: a page checked in the last --fresh hours is not opened again.

State and reports go to --state (default ~/ww1_sync), outside the repository. Our side is read from git (--ref, default
origin/main), so a stale or shared checkout does not matter; `git fetch` first.

Every finding is for a person or an agent to judge. A difference that was looked at and left as it is goes into
research/ww1_sync/decisions.json, {"<his id>": {"credit": his line then, "date", "decision"}}; it stays quiet until his
credit line changes.
"""
import argparse
import collections
import concurrent.futures
import datetime
import html
import json
import os
import pathlib
import re
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'docs')]
import ww1_sync as S  # noqa: E402

BASE = 'https://www.ww1ciphers.com'
LINK = re.compile(r'ww1ciphers\.com/(?:m/(\d+)|message/([a-z0-9]+(?:-[a-z0-9]+)*))')
READ = 0.75         # his bar: a decryption section, and more than 75% of the text read, is "deciphered"
DECISIONS = 'research/ww1_sync/decisions.json'
MONTHS = 'January|February|March|April|May|June|July|August|September|October|November|December'
DATE = re.compile(rf'((?:\d{{1,2}}(?:[–-]\d{{1,2}})? )?(?:{MONTHS}) (?:18|19)\d\d|(?:18|19)\d\d)')


# ---- his pages (no network in this part; tests/test_ww1_poll.py) ----

def clean(s):
    s = re.sub(r'<sup\b.*?</sup>', '', s, flags=re.S)
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', s)).split())


def share_read(h):
    """(groups with a reading, groups) of the group table on a message page; clear-text cells are left out."""
    cells = re.findall(r'<div class="(ig-cell[^"]*)">(.*?)</div>', h, re.S)
    got = [clean(m.group(1)) if (m := re.search(r'class="ig-read">(.*?)</span>', c, re.S)) else ''
           for k, c in cells if 'ig-clair' not in k]
    return sum(bool(re.search(r'[^\s?\[\]().…-]', x)) for x in got), len(got)


def parse_message(h):
    fields = {clean(a): clean(b) for a, b in re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', h, re.S)}
    label = re.search(r'title="Message readable">(.*?)</span>', h, re.S)
    title = re.search(r'<h1>(.*?)</h1>', h, re.S)
    credit = fields.get('Decryption', '')
    read, total = share_read(h)
    m = re.search(r'coverage \d+% \((\d+)/(\d+)\)', credit)
    if m:
        read, total = int(m.group(1)), int(m.group(2))
    return {'title': clean(title.group(1)) if title else '', 'label': clean(label.group(1)) if label else '',
            'date': fields.get('Date', ''), 'ref': fields.get('Archive reference', ''), 'credit': credit,
            'read': read, 'groups': total}


def parse_list(h):
    """{his id: title}, the breadcrumb, the stated total and the number of pages, for a series page of the Unsolved list."""
    crumbs = re.search(r'<div class="breadcrumb">(.*?)</div>', h, re.S)
    path = [x for x in (clean(p) for p in re.split(r'<span>/</span>', crumbs.group(1))) if x][2:] if crumbs else []
    found = {}
    for i, a in re.findall(r'<a href="/m/(\d+)">\s*<span class="tile-title">(.*?)</a>', h, re.S):
        found[i] = clean(re.split(r'<span class="(?:msg-status|tile-preview)', a)[0])
    total = re.search(r'<p>([\d,]+) (?:unsolved )?message', h)
    more = max([1, *map(int, re.findall(r'class="list-page" href="[^"]*[?]page=(\d+)"', h))])
    return found, path, int(total.group(1).replace(',', '')) if total else None, more


def deciphered(p):
    """'read', 'part', 'unmeasured' (he gives a decryption, no group table to count) or 'unsolved'."""
    if not p or not p['label'] or p['label'].lower().startswith('unsolved'):
        return 'unsolved'
    if re.match(r'(contemporary|plaintext)\b', p['label'], re.I):
        return 'read'
    if not p['groups']:
        return 'part' if p['credit'].lower().startswith('partial') else 'unmeasured'
    return 'read' if p['read'] / p['groups'] >= READ else 'part'


# ---- network ----

class Refused(Exception):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


class Site:
    def __init__(self, rate):
        self.gap, self.next, self.lock, self.stop, self.n = 1 / rate, 0.0, threading.Lock(), False, 0

    def _open(self, url, opener=None):
        for attempt in (0, 1):
            with self.lock:
                if self.stop:
                    raise Refused('stopped')
                now = time.monotonic()
                wait = max(0, self.next - now)
                self.next = max(now, self.next) + self.gap
                self.n += 1
            time.sleep(wait)
            req = urllib.request.Request(url, headers={'User-Agent': 'cyphersolver-sync/1.0'})
            try:
                return (opener or urllib.request.build_opener()).open(req, timeout=40)
            except urllib.error.HTTPError as err:
                if err.code in (403, 429):
                    self.stop = True
                    raise Refused(f'HTTP {err.code} at {url}') from err
                if err.code < 500 or attempt:
                    raise
            except (urllib.error.URLError, TimeoutError):
                if attempt:
                    raise
            time.sleep(5)

    def page(self, route, n=1):
        """The html of a page, or None when it is gone."""
        try:
            with self._open(f'{BASE}/api/page?route={urllib.parse.quote(route, safe="")}' + (f'&page={n}' if n > 1 else '')) as r:
                return json.load(r)['html']
        except urllib.error.HTTPError as err:
            if err.code in (404, 410):
                return None
            raise

    def resolve(self, slug):
        """The id behind an old /message/<slug> address (one redirect, no page), or None."""
        try:
            self._open(f'{BASE}/message/{slug}', urllib.request.build_opener(NoRedirect)).close()
        except urllib.error.HTTPError as err:
            m = re.search(r'/m/(\d+)', err.headers.get('Location') or '')
            if m or err.code in (301, 302, 307, 308, 404, 410):
                return m.group(1) if m else None
            raise
        return None

    def sitemap(self):
        with self._open(BASE + '/sitemap.xml') as r:
            return r.read().decode('utf-8')


def run(jobs, work, done, what, save):
    """work(job) in a few threads (the pace is set by Site), done(job, result) here; saves now and then."""
    t0, failed = time.time(), []
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        waiting = {pool.submit(work, j): j for j in jobs}
        for n, f in enumerate(concurrent.futures.as_completed(waiting), 1):
            try:
                done(waiting[f], f.result())
            except Refused as err:
                pool.shutdown(cancel_futures=True)
                save()
                sys.exit(f'{what}: stopped by the site ({err}). State saved; try again later, with a lower --rate.')
            except Exception as err:
                failed.append((waiting[f], repr(err)[:120]))
            if n % 100 == 0:
                save()
                print(f'  {what}: {n}/{len(jobs)}, {time.time() - t0:.0f} s', flush=True)
    save()
    if jobs:
        print(f'  {what}: {len(jobs)} done, {len(failed)} failed, {time.time() - t0:.0f} s', flush=True)
    for j, e in failed[:10]:
        print('   failed', j, e)
    return failed


# ---- our side ----

class Repo:
    def __init__(self, ref):
        self.ref = ref
        self.catalogue = json.loads(self.show('catalogue.json'))['entries']
        self.leads = json.loads(self.show('research/leads.json'))['leads']
        self.people = json.loads(self.show('contributors.json'))['contributors']
        try:
            self.decisions = json.loads(self.show(DECISIONS))
        except subprocess.CalledProcessError:
            self.decisions = {}
        # links in targets/: {folder: {(kind, value)}}, and the profiles of those folders
        self.links, self.notes = collections.defaultdict(set), collections.defaultdict(set)
        out = self.git('grep', '-oE', r'ww1ciphers\.com/(m|message)/[a-z0-9-]+', ref, '--', 'targets/')
        for line in out.splitlines():
            path, link = line.split(':', 1)[1].rsplit(':', 1)
            self.links[path.split('/')[1]] |= links_in(link)
            if path.endswith('/ww1ciphers_lasry.md'):       # his records for messages of this target, not citations
                self.notes[path.split('/')[1]] |= links_in(link)
        self.profiles = {}
        for f in self.links:
            try:
                self.profiles[f] = json.loads(self.show(f'targets/{f}/profile.json'))
            except subprocess.CalledProcessError:
                pass
        self.pages = {p[5:-5] for p in self.git('ls-tree', '--name-only', ref, 'docs/').splitlines() if p.endswith('.html')}

    def git(self, *a):
        return subprocess.run(['git', '-C', str(ROOT), *a], check=True, capture_output=True, encoding='utf-8').stdout

    def show(self, path):
        return self.git('show', f'{self.ref}:{path}')


def links_in(x):
    """{('id', '10316'), ('slug', 'nara-...')} in a string or a record."""
    return {('id', i) if i else ('slug', s) for i, s in LINK.findall(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))}


def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower()


def named(line, people):
    """Ids of the contributors named in his credit line (full name or alias of two words or more)."""
    t, out = fold(line), set()
    for p in people:
        if p.get('kind', 'person') != 'person' and p['id'] != 'lasry':      # archives, databases, earlier scholars
            continue
        for n in [p['name'], *(p.get('aliases') or []), *(p.get('github') or [])]:
            if (' ' in n or len(n) >= 6) and re.search(rf'(?<!\w){re.escape(fold(n))}(?!\w)', t):
                out.add(p['id'])
    return out


# ---- comparing ----

def ids_of(links, slugs):
    return {v if k == 'id' else slugs.get(v) for k, v in links} - {None}


def share(p):
    return f'{p["read"]} of {p["groups"]} groups' if p.get('groups') else 'not measured'


def compare(repo, st):
    """Findings of the sync job, each a dict with 'kind' and his id."""
    slugs, pages, unsolved = st['slugs'], st['pages'], st['unsolved']
    quiet = {i for i, d in repo.decisions.items() if i in pages and d.get('credit') == pages[i]['credit']}
    out = []

    def add(kind, i, **more):
        if i not in quiet:
            p = pages.get(i) or {}
            out.append({'kind': kind, 'his': i, 'state': 'unsolved' if i in unsolved else deciphered(p), **more})

    for e in repo.catalogue:
        ids = ids_of(links_in(e), slugs)
        if len(ids) != 1:
            for i in sorted(ids, key=int):       # a group entry: named, never changed by script
                if not e.get('outcome') and i in pages and i not in unsolved and deciphered(pages[i]) != 'unsolved' \
                        and pages[i]['credit'] not in (e.get('status') or ''):
                    add('group entry', i, entry=e['id'])
            continue
        i = ids.pop()
        outcome = e.get('outcome') or ''
        if i in unsolved:
            if outcome.startswith('read elsewhere'):
                add('unsolved again', i, entry=e['id'], ours=outcome)
        elif i in pages:
            p, how = pages[i], deciphered(pages[i])
            if how == 'unsolved':
                add('off his list, page not clear', i, entry=e['id'])
            elif not outcome and p['credit'] not in (e.get('status') or ''):
                add('catalogue open', i, entry=e['id'], ours=e.get('status', '')[:120])
            elif outcome.startswith('read elsewhere') and p['credit'] and p['credit'] not in (e.get('status') or ''):
                add('catalogue credit', i, entry=e['id'], ours=e.get('status', '')[:300])

    for f, prof in sorted(repo.profiles.items()):
        docs, seen = prof.get('documents') or [], set()
        credits = {c.get('who') for c in (prof.get('outcome') or {}).get('credits') or []}
        for d in docs:
            ids = ids_of(links_in(d), slugs)
            seen |= ids if len(ids) == 1 else set()
            if len(ids) != 1:       # none, or it only cites his pages: not a one-to-one pair
                continue
            i = next(iter(ids))
            if i in pages and i not in unsolved and d.get('read') in ('not read', 'read in part') \
                    and deciphered(pages[i]) in ('read', 'unmeasured'):
                add('target behind', i, target=f, doc=d.get('id'), ours=d['read'])
        for i in sorted((seen | ids_of(repo.notes.get(f, ()), slugs)) & set(pages), key=int):
            missing = named(pages[i]['credit'], repo.people) - credits - {'bourdeau'}
            if missing and i not in unsolved:
                add('target credit', i, target=f, missing=sorted(missing))
    return out


def held_ids(repo, st):
    links = links_in(repo.catalogue) | links_in(repo.leads)
    for x in repo.links.values():
        links |= x
    return ids_of(links, st['slugs']), links


# ---- reports ----

KINDS = (('catalogue open', 'Catalogue entries still open here, deciphered (or read further) there', '`apply sync` updates these.'),
         ('target behind', 'Target documents he gives as deciphered and we do not', 'By his bar (more than 75% of the text). Ours is 95% of the words, measured, so each needs a look: say on the page that it is deciphered there, and by whom, next to what our own key reads.'),
         ('target credit', 'Names in his credit line that our target does not credit', 'A contributor may only have supplied the key, or be named for another message: check before crediting.'),
         ('catalogue credit', 'Credit line changed since our entry was written', '`apply sync` updates these.'),
         ('group entry', 'Messages inside grouped catalogue entries, deciphered there', 'By hand.'),
         ('unsolved again', 'We say "read elsewhere", he lists it as unsolved', 'By hand.'),
         ('off his list, page not clear', 'Off his unsolved list, but the page shows no decryption', 'By hand.'))


def cell(s):
    return str(s).replace('|', '\\|').replace('\n', ' ')


def report_sync(repo, st, found):
    out = [f'# WWI Cipher Repository against cyphersolver ({repo.ref}), {datetime.date.today()}', '',
           f'His list crawled {st.get("unsolved_at", "never")}: {len(st["unsolved"])} unsolved. {len(st["pages"])} of his message pages on file.', '']
    out += [f'- {len([f for f in found if f["kind"] == k])}: {t}' for k, t, _ in KINDS]
    changed = [(i, p) for i, p in st['pages'].items() if p.get('changed') == st.get('run')]
    out += [f'- {len(changed)}: pages of his that changed since the last run', '']
    for k, t, how in KINDS:
        rows = [f for f in found if f['kind'] == k]
        if rows:
            out += [f'## {t}', '', how, '', '| His page | Ours | State there | Read there | Our record | His credit line |', '|---|---|---|---|---|---|']
            for f in rows:
                p = st['pages'].get(f['his']) or {}
                ours = f'#{f["entry"]}' if 'entry' in f else f['target'] + (f' ({f["doc"]})' if f.get('doc') else '')
                if 'target' in f and f['target'] in repo.pages:
                    ours += ', has a page'
                note = f.get('ours') or ('missing: ' + ', '.join(f['missing']) if f.get('missing') else '')
                out.append(f'| [m/{f["his"]}]({BASE}/m/{f["his"]}) | {cell(ours)} | {f["state"]} | {share(p)} | {cell(note)} | {cell(p.get("credit", ""))} |')
            out.append('')
    if changed:
        out += ['## Changed on his side since the last run', '']
        out += [f'- [m/{i}]({BASE}/m/{i}) {p["title"]}: {p.get("was", "")!r} is now {p["credit"]!r}, {share(p)}' for i, p in changed] + ['']
    return '\n'.join(out)


def new_messages(repo, st):
    held, links = held_ids(repo, st)
    blind = sorted(v for k, v in links if k == 'slug' and v not in st['slugs'])
    return {i: m for i, m in st['unsolved'].items() if i not in held}, blind


def report_unsolved(repo, st):
    new, blind = new_messages(repo, st)
    groups = collections.defaultdict(list)
    for i, m in new.items():
        groups[tuple(m['path'])].append(i)
    out = [f'# Unsolved on the WWI Cipher Repository and not held here ({repo.ref}), {datetime.date.today()}', '',
           f'{len(st["unsolved"])} unsolved there, {len(new)} with no link in our catalogue, leads or targets, in {len(groups)} series.',
           'Not linked does not mean not held: compare archive reference, date and groups with our targets and research/ first.', '']
    if blind:
        out += [f'**Not reliable yet:** {len(blind)} old addresses in our files are not resolved to his new ids. Run `sync` first.', '']
    for path, ids in sorted(groups.items(), key=lambda g: -len(g[1])):
        out += [f'## {" > ".join(path)} ({len(ids)})', '']
        out += [f'- [m/{i}]({BASE}/m/{i}) {new[i]["title"]} (first seen {new[i]["seen"]})' for i in sorted(ids, key=int)] + ['']
    return '\n'.join(out)


# ---- writing catalogue.json ----

def apply_sync(entries, found, pages, today):
    """Update single-message entries. Returns [(entry id, what)]."""
    by_id, done = {e['id']: e for e in entries}, []
    for f in found:
        if f['kind'] not in ('catalogue open', 'catalogue credit'):
            continue
        e, p = by_id.get(f['entry']), pages[f['his']]
        if not e or 'ww1' not in e or not p['credit']:
            continue
        how, line = deciphered(p), p['credit']
        if 'coverage' not in line and p['groups']:
            line = f'{line.rstrip(".")} – {p["read"]} of {p["groups"]} groups read'
        status = f'{line.rstrip(".")} (WWI Cipher Repository, checked {S.day(today)}).'
        old = e.get('status') or ''
        ours = not (S.STOCK.match(old) or '(WWI Cipher Repository, checked' in old)
        if ours and old:            # keep what was written here by hand
            status += ' Earlier: ' + old
        e['ww1'] = {**e['ww1'], 'checked': today.isoformat()}
        if f['kind'] == 'catalogue open' and how == 'part' and p['groups'] and p['read'] / p['groups'] < S.HALF / 100:
            e['status'] = f'Read in part, less than half: {status} The rest is open.'
            done.append((e['id'], 'part'))
            continue
        outcome = S.outcome_of(p['credit'])
        if how == 'read':           # his bar, for a statement about his site
            outcome = outcome.replace(', in part, in George', ', in George')
        elif how == 'part' and ', in part' not in outcome:
            outcome = outcome.replace(", in George Lasry's", ", in part, in George Lasry's")
        if f['kind'] == 'catalogue open':
            add = f"Off George Lasry's unsolved list when checked on {S.day(today)}. Not counted; the reading is linked, not copied."
            e['note'] = f'{e["note"].rstrip()} {add}' if e.get('note') else add
        e['counted'], e['outcome'], e['status'] = False, outcome, status
        done.append((e['id'], how))
    return done


def new_entry(nid, i, m, p, today):
    """A catalogue entry for one unsolved message: citation, series and link, as in the intake of 26 Dec 2026."""
    d = DATE.search(p.get('date') or '') or DATE.search(m['title'])
    year = re.search(r'(?:18|19)\d\d', d.group(1) if d else ' '.join(m['path'][-1:]))
    if not year:
        return None
    ref = p['ref'] or m['title']
    repo = next((r for x, r in (('PAAA', 'paaa'), ('NARA', 'nara'), ('TNA', 'tna')) if ref.startswith(x)), 'unidentified')
    return {'id': nid, 'counted': True, 'year': int(year.group(0)), 'date': d.group(1) if d else year.group(0),
            'title': f'{m["title"]} ({ref})' if p['ref'] else m['title'], 'correspondents': '', 'place': '', 'language': 'unknown',
            'region': 'Other', 'shelfmark': ref, 'cls': '', 'seen': 'catalogue', 'source': 'WWI Cipher Repository', 'access': 'online',
            'status': 'Listed as undeciphered by the WWI Cipher Repository.', 'why': m['path'][-1] if m['path'] else '',
            'repository': repo, 'links': [{'label': 'WWI Cipher Repository', 'href': f'{BASE}/m/{i}'}],
            'ww1': {'listing': 'unidentified' if any('nidentified' in x for x in m['path']) else 'undeciphered', 'checked': today.isoformat()},
            'importance': 3, 'solvability': 2, 'difficulty': 4, 'scored': 'rule',
            'score_note': 'Provisional score by rule from the source listing (tools/ww1_poll.py). The message was not viewed.'}


# ---- commands ----

def load_state(folder):
    f = folder / 'state.json'
    return json.loads(f.read_text(encoding='utf-8')) if f.exists() else {'unsolved': {}, 'slugs': {}, 'pages': {}, 'lists': {}}


def crawl_unsolved(site, st, save, fresh):
    """Replace st['unsolved'] with his list as it is now. Nothing is replaced if any page of it failed."""
    today, now = datetime.date.today().isoformat(), time.time()
    if now - st.get('unsolved_time', 0) < fresh * 3600:
        print(f'  unsolved list: crawled {st["unsolved_at"]}, not repeated'); return
    # The series pages, the German messages not identified, and the family, country and code pages, which list a message
    # directly when it has no series. "with-plaintext" is not unsolved.
    routes = sorted(set(re.findall(r'<loc>[^<]*?\.com/(unsolved/(?:messages|family|country|code|unidentified/without-plaintext)/[^<]+)</loc>', site.sitemap())),
                    key=lambda r: ('/messages/' in r or '/without-plaintext/' in r, r))        # series last: their path is the full one
    stated = re.search(r'<p>([\d,]+) unsolved messages', site.page('unsolved') or '')
    if not stated:
        sys.exit('his Unsolved page no longer states a total: check by eye')
    stated = int(stated.group(1).replace(',', ''))
    if len(routes) < 100:
        sys.exit(f'only {len(routes)} pages of the Unsolved list in his sitemap: its layout has changed, nothing done')
    lists, short = st.setdefault('lists', {}), []

    def done(r, h):
        if h is None:
            lists[r] = {'t': now, 'found': {}, 'path': []}
            return
        found, path, total = h
        if total != len(found) and re.match(r'unsolved/(messages|unidentified)/', r):
            short.append((r, total, len(found)))
        lists[r] = {'t': now, 'found': found, 'path': path}
    todo = [r for r in routes if now - lists.get(r, {}).get('t', 0) > fresh * 3600]

    def series(r):
        h = site.page(r)
        if h is None:
            return None
        found, path, total, more = parse_list(h)
        for n in range(2, more + 1):
            found.update(parse_list(site.page(r, n) or '')[0])
        return found, path, total
    failed = run(todo, series, done, 'unsolved list', save)
    if failed or len(short) > 5:
        sys.exit(f'unsolved list incomplete ({len(failed)} pages failed, {len(short)} do not add up: {short[:3]}): not used. Run again.')
    old, new = st['unsolved'], {}
    for r in routes:
        for i, t in lists[r]['found'].items():
            new[i] = {'title': t, 'path': lists[r]['path'], 'seen': old.get(i, {}).get('seen', today)}
    if abs(len(new) - stated) > stated * 0.01:
        sys.exit(f'{len(new)} unsolved messages collected, his site states {stated}: the list is incomplete, not used')
    if old and len(new) < len(old) * 0.7:
        sys.exit(f'his list went from {len(old)} to {len(new)} messages: check by eye before using it')
    st.update(unsolved=new, unsolved_at=today, unsolved_time=now, lists={r: lists[r] for r in routes})
    save()
    print(f'  {len(new)} unsolved messages, {stated} stated ({len(set(old) - set(new))} left the list, {len(set(new) - set(old))} new on it); {len(short)} pages do not add up {short}')


def fetch_pages(site, st, ids, save, fresh):
    now, stamp = time.time(), datetime.date.today().isoformat()

    def done(i, h):
        p, was = parse_message(h) if h else {'title': '', 'label': '', 'date': '', 'ref': '', 'credit': '', 'read': 0, 'groups': 0, 'gone': True}, st['pages'].get(i)
        p.update(t=now, checked=stamp)
        if was and (was['credit'], was['label'], was['read'], was['groups']) != (p['credit'], p['label'], p['read'], p['groups']):
            p.update(changed=st['run'], was=was['credit'] or was['label'])
        elif was and 'changed' in was:
            p.update(changed=was['changed'], was=was.get('was', ''))
        st['pages'][i] = p
    todo = [i for i in ids if now - st['pages'].get(i, {}).get('t', 0) > fresh * 3600]
    return run(todo, lambda i: site.page(f'm/{i}'), done, 'message pages', save)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('command', choices=('sync', 'unsolved', 'report', 'apply'))
    ap.add_argument('job', nargs='?', choices=('sync', 'unsolved'))
    ap.add_argument('--ref', default='origin/main', help='our side, read from git (default origin/main)')
    ap.add_argument('--state', type=pathlib.Path, default=pathlib.Path.home() / 'ww1_sync')
    ap.add_argument('--rate', type=float, default=1.5, help='requests a second, all threads together (default and most: 1.5; he refused 2.5)')
    ap.add_argument('--fresh', type=float, default=24, help='hours a page stays good (default 24)')
    ap.add_argument('--only', help='apply unsolved: the ids to add, comma separated, after checking them for duplicates')
    a = ap.parse_args()
    job = a.job or a.command
    if job not in ('sync', 'unsolved'):
        ap.error(f'{a.command} sync or {a.command} unsolved?')
    sys.stdout.reconfigure(encoding='utf-8')
    a.state.mkdir(parents=True, exist_ok=True)
    st, today = load_state(a.state), datetime.date.today()

    def save():
        tmp = a.state / 'state.tmp'
        tmp.write_text(json.dumps(st, ensure_ascii=False), encoding='utf-8')
        os.replace(tmp, a.state / 'state.json')

    repo, site = Repo(a.ref), Site(min(a.rate, 1.5))
    if a.command in ('sync', 'unsolved'):
        st['run'] = datetime.datetime.now().isoformat(timespec='seconds')
        crawl_unsolved(site, st, save, a.fresh if a.command == 'sync' else min(a.fresh, 24))
        _, links = held_ids(repo, st)
        run(sorted(v for k, v in links if k == 'slug' and v not in st['slugs']), site.resolve,
            lambda s, i: st['slugs'].__setitem__(s, i), 'old addresses', save)
        if a.command == 'sync':
            ours = ids_of({l for x in repo.links.values() for l in x} | links_in(repo.catalogue), st['slugs'])
            fetch_pages(site, st, sorted(ours - set(st['unsolved']), key=int), save, a.fresh)
        print(f'  {site.n} requests')

    if not st['unsolved']:
        sys.exit('no state yet: run sync or unsolved first')
    if a.command != 'apply':
        text = report_sync(repo, st, compare(repo, st)) if job == 'sync' else report_unsolved(repo, st)
        f = a.state / f'{job}_{today}.md'
        f.write_text(text + '\n', encoding='utf-8')
        print('\n'.join(text.split('\n## ')[0].splitlines()))
        print(f'report: {f}')
        return

    import _check_catalogue as K
    raw = K.CAT.read_bytes()
    data = json.loads(raw.decode('utf-8'))
    if job == 'sync':
        done = apply_sync(data['entries'], compare(repo, st), st['pages'], today)
        print(f'{len(done)} entries updated: {dict(collections.Counter(w for _, w in done))}')
    else:
        new, blind = new_messages(repo, st)
        want = [i for i in (a.only or '').split(',') if i]
        if blind or not want or set(want) - set(new):
            sys.exit(f'nothing written: {len(blind)} addresses unresolved; ids not new: {sorted(set(want) - set(new))}; give --only ids checked for duplicates')
        fetch_pages(site, st, want, save, a.fresh)
        nid = max(x['id'] for x in data['entries'] + repo.catalogue + repo.leads) + 1
        added = []
        for i in want:
            p = st['pages'].get(i)
            e = new_entry(nid, i, new[i], p, today) if p and deciphered(p) == 'unsolved' and not p.get('gone') else None
            if not e or K.entry_problems(e):
                print(f'm/{i}: not added ({"no longer unsolved, or no year" if not e else K.entry_problems(e)})'); continue
            added.append(e); nid += 1
        data['entries'].extend(added)
        print(f'{len(added)} entries added: {[e["id"] for e in added]}')
    text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
    K.CAT.write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw[:200] else text).encode('utf-8'))
    print('catalogue.json written; now run python docs/_check_catalogue.py')


if __name__ == '__main__':
    main()
