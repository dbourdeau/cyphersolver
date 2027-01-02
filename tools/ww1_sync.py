"""SUPERSEDED on 31 Dec 2026 by tools/ww1_poll.py, which uses the wording functions below. His Undeciphered page and the
/message/<slug> addresses this script reads are gone (pages are /m/<id> now), so running it stops with "only 0 messages found".

Bring the catalogue's WWI Cipher Repository entries into step with George Lasry's site.

His Undeciphered page (https://www.ww1ciphers.com/messages/undeciphered) lists every message he counts as unread, so one
request answers most of it. He invited this by e-mail in December 2026 ("establish a process to poll ww1ciphers.com for new unsolved
ciphers, or to update those solved outside of Cyphersolver"). His terms still ask for written permission before systematic
retrieval of the message pages, so this opens a message page only for an entry of ours that has left the list, at most
--look of them a run, --wait seconds apart, and keeps the status and credit line alone. It never copies a ciphertext, a
key or a reading.

    python tools/ww1_sync.py                    compare and report; nothing is written, no message page is opened
    python tools/ww1_sync.py --write            also date the entries still listed, and record those that left the list
    python tools/ww1_sync.py --look 20 --write  open up to 20 message pages this run (default 0: list them only)

An entry that left the list because its page was renamed keeps its place with the new address. One he now gives as
deciphered gets the outcome "read elsewhere" with his credit line as its status, and is not counted; one read for less than
half (his assignment coverage) stays open and counted, with the credit line in its status. Messages he lists
that the catalogue does not hold are reported by group, never added: check them for duplicates first (known.py).
Afterwards: python docs/_check_catalogue.py must print "result: valid".
"""
import argparse
import collections
import datetime
import html
import html.parser
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAT = ROOT / 'catalogue.json'
BASE = 'https://www.ww1ciphers.com'
HALF = 50           # per cent of the groups: a modern reading below this leaves the entry open
STOCK = re.compile(r'(Read in part, less than half:|Listed as undeciphered|Undeciphered according|The individual source|Individual source)')
PAGE = re.compile(r'ww1ciphers\.com/message/([a-z0-9]+(?:-[a-z0-9]+)*)')


class Index(html.parser.HTMLParser):
    """The nested <details> of the Undeciphered page: {slug: [category, family, code, series]}."""
    def __init__(self):
        super().__init__()
        self.path, self.found, self.summary, self.count = [], {}, None, 0

    def handle_starttag(self, tag, attrs):
        href = dict(attrs).get('href') or ''
        if tag == 'details':
            self.path.append('')
        elif tag == 'summary':
            self.summary, self.count = '', 0
        elif tag == 'span' and self.summary is not None:      # the message counts after the name
            self.count += 1
        elif tag == 'a' and href.startswith('/message/') and self.path:
            self.found.setdefault(href.split('/')[2], list(self.path))

    def handle_endtag(self, tag):
        if tag == 'details' and self.path:
            self.path.pop()
        elif tag == 'span' and self.summary is not None:
            self.count -= 1
        elif tag == 'summary' and self.path:
            self.path[-1], self.summary = ' '.join(self.summary.split()), None

    def handle_data(self, data):
        if self.summary is not None and not self.count:
            self.summary += data


def read_index(text):
    p = Index()
    p.feed(text)
    return p.found


def credit_line(text):
    """The value of the 'Decryption' field of a message page, or ''."""
    main = text[text.find('<main'):text.find('</main>')]
    parts = [' '.join(html.unescape(re.sub(r'<[^>]+>', '', p)).split())
             for p in re.sub(r'<(?!/?(?:a|i|em|b|strong|span)\b)[^>]+>', '\n', main).split('\n')]
    parts = [p for p in parts if p]
    return next((b for a, b in zip(parts, parts[1:]) if a == 'Decryption'), '')


def is_unread(line):
    return not line or bool(re.match(r'(not |un)deciphered|not (yet )?(read|decrypted)|none\b', line, re.I))


def outcome_of(line):
    """The catalogue outcome for his credit line, in the words the earlier records use."""
    cover = re.search(r'coverage (\d+)%', line)
    part = ', in part' if (cover and int(cover.group(1)) < 100) or line.lower().startswith('partial') else ''
    if re.match(r'(contemporary|plaintext)\b', line, re.I):      # the whole text is on record; coverage is of the alignment
        what, part = 'a contemporary decryption on record', ''
    else:
        who = re.search(r'\bby ((?:[A-Z][\w.\u2019\'-]*)(?: (?:and |von |van |de )?[A-Z][\w.\u2019\'-]*)*)', line)
        what = 'a modern decryption' + (f' by {who.group(1)}' if who else '')
    return f"read elsewhere: {what}{part}, in George Lasry's WWI Cipher Repository (read from existing decipherment)"


def mostly_unread(line):
    """A modern reading of less than half of the message. A contemporary text on record is never one."""
    cover = re.search(r'coverage (\d+)%', line)
    return bool(cover and int(cover.group(1)) < HALF and not re.match(r'(contemporary|plaintext)\b', line, re.I))


def slug_of(e):
    m = PAGE.search(str((e.get('links') or [{}])[0].get('href') or ''))
    return m.group(1) if m else None


def day(d):
    return f'{d.day} {d:%b %Y}'


def date_listed(e, path, today):
    e['ww1'] = {**e['ww1'], 'listing': 'unidentified' if path[0] == 'Unidentified' else 'undeciphered', 'checked': today.isoformat()}


def record_left(e, final, line, listed, today, held=()):
    """Apply what the page of an entry that left the list says; returns 'renamed', 'read', 'partial', 'unclear' or 'duplicate'."""
    if final != slug_of(e):
        if final in held:       # another entry already has the new address: a person decides which one stays
            return 'duplicate'
        e['links'][0]['href'] = f'{BASE}/message/{final}'
    if final in listed:
        date_listed(e, listed[final], today)
        return 'renamed'
    if is_unread(line):
        return 'unclear'
    e['ww1'] = {**e['ww1'], 'checked': today.isoformat()}
    status = f"{line.rstrip('.')} (WWI Cipher Repository, checked {day(today)})."
    if not STOCK.match(e.get('status') or ''):          # keep what was written here by hand
        status += ' Earlier: ' + e['status']
    if mostly_unread(line):
        e['status'] = f'Read in part, less than half: {status} The rest is open.'
        return 'partial'
    e['counted'], e['outcome'], e['status'] = False, outcome_of(line), status
    add = (f"Off George Lasry's undeciphered list when checked on {day(today)}. Not counted; the reading is his, the named "
           "solver's or the record's, and is linked, not copied.")
    e['note'] = f"{e['note'].rstrip()} {add}" if e.get('note') else add
    return 'read'


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'ww1-index-check/1.0'})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.url.rstrip('/').rsplit('/', 1)[-1], r.read().decode('utf-8')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--write', action='store_true', help='write catalogue.json')
    ap.add_argument('--look', type=int, default=0, help='open at most N message pages, for entries that left the list')
    ap.add_argument('--wait', type=float, default=5, help='seconds between message pages')
    a = ap.parse_args()
    today = datetime.date.today()

    raw = CAT.read_bytes()
    data = json.loads(raw.decode('utf-8'))
    listed = read_index(fetch(BASE + '/messages/undeciphered')[1])
    if len(listed) < 200:
        sys.exit(f'only {len(listed)} messages found on the Undeciphered page: its layout has changed, nothing done')
    held = set(PAGE.findall(json.dumps(data['entries'])))
    ours = [e for e in data['entries'] if 'ww1' in e and not e.get('outcome') and slug_of(e)]
    left = [e for e in ours if slug_of(e) not in listed]
    left.sort(key=lambda e: (e['status'].startswith('Read in part'), e['ww1']['checked']))      # known partial readings last
    for e in ours:
        if slug_of(e) in listed:
            date_listed(e, listed[slug_of(e)], today)
    print(f'{len(listed)} messages on his list; {len(ours)} open entries here, {len(ours) - len(left)} still listed, {len(left)} not')

    for n, e in enumerate(left[:a.look]):
        time.sleep(a.wait if n else 0)
        old = slug_of(e)
        try:
            final, text = fetch(f'{BASE}/message/{old}')
        except urllib.error.HTTPError as err:
            print(f'#{e["id"]} {old}: HTTP {err.code}')
            if err.code in (403, 429):
                print('stopped: the site refused the request'); break
            continue
        line = credit_line(text)
        print(f'#{e["id"]} {old}: {record_left(e, final, line, listed, today, held)}' + (f' -> {final}' if final != old else '') + (f' | {line}' if line else ''))
    for e in left[a.look:]:
        known = f', read in part when checked on {e["ww1"]["checked"]}' if e['status'].startswith('Read in part') else ''
        print(f'#{e["id"]} {slug_of(e)}: left the list, page not opened{known}')

    new = collections.Counter(' > '.join(p[:3]) for s, p in listed.items() if s not in held)
    print(f'\n{sum(new.values())} listed messages have no link in the catalogue (duplicates under grouped entries not checked):')
    for k, v in new.most_common():
        print(f'  {v:4} {k}')

    if a.write:
        text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
        CAT.write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw[:200] else text).encode('utf-8'))
        print('\ncatalogue.json written; now run python docs/_check_catalogue.py')


if __name__ == '__main__':
    main()
