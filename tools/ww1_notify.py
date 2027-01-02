"""Tell George Lasry about World War I solutions, so that he can update ww1ciphers.com and credit the solvers.

He asked for this by e-mail in December 2026, as the condition for lifting the 50-case limit (research/ww1ciphers_full_cases/).
The notices go by e-mail to ww1.ciphers@gmail.com, one message per run, and nowhere else: on 26 Dec 2026 he asked for that
address for everything on World War I, to keep his own free of it. Never mention his GitHub account for this and post no comment:
GitHub writes to his own address for a mention, and for every later comment in a thread that once mentioned him.

Two notices, each sent once per pull request or issue (claims, attempt notes and his own are left out). The labels
"ww1-emailed-submitted" and "ww1-emailed-accepted" record what was sent; a label notifies nobody:

  submitted   when it is opened (not reviewed yet)
  accepted    when the pull request is merged; it carries the extent, the credits and the write-up of each World War I
              folder, as recorded on main. For an issue: when it is closed as completed, which is not always an
              acceptance, and the notice says so

What counts as World War I: a ww1ciphers.com/m/ or /message/ link in the text, a target folder whose name ends in 1914-1918, a
catalogue number (in the title, or the solution form's Target field) whose entry is dated 1914-1918 or comes from his
repository, or the label "ww1ciphers" put on by hand. An issue needs one of these too.

.github/workflows/ww1-notify.yml runs this every hour over what changed in the last day. It polls because every
pull_request_target run in this repository has ended in startup_failure since 3 Dec 2026 (see rebuild-site.yml). It reads
main only and never checks out or runs a contributor's files.

The mail leaves from a Gmail account: the repository secrets WW1_MAIL_USER (its address) and WW1_MAIL_PASSWORD (an app password).
Without them nothing is sent or labelled and the run fails; once they are set, run it by hand with --hours covering the gap.

    python tools/ww1_notify.py --dry-run             print the notices, send nothing (GH_TOKEN optional)
    python tools/ww1_notify.py --hours 24            send them (needs GH_TOKEN and the two mail variables)
"""
import argparse
import datetime
import json
import os
import pathlib
import re
import smtplib
import subprocess
import sys
import urllib.error
import urllib.request
from email.message import EmailMessage

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = os.environ.get('GITHUB_REPOSITORY') or 'dbourdeau/cyphersolver'
SITE = 'https://cyphersolver.com/'
TO = 'ww1.ciphers@gmail.com'
LOGIN = 'GeorgeLasry'            # only to leave out his own pull requests; never to mention him
LABEL = 'ww1ciphers'
SENT = 'ww1-emailed-{}'
MARK = '<!-- ww1-notify:{} -->'     # in the comments that carried the notices until 26 Dec 2026
YEARS = range(1914, 1919)

MESSAGE = re.compile(r'https?://(?:www\.)?ww1ciphers\.com/(m/\d+|message/[a-z0-9]+(?:-[a-z0-9]+)*)', re.I)
FOLDER = re.compile(r'^targets/([A-Za-z0-9_-]*191[4-8])/')
CAT = re.compile(r'\bcat(?:alogues?)?\b\.?\s*(?:nos?\.?\s*)?(#?\d+(?:\s*(?:,|and|&|to|[-\u2013])\s*#?\d+)*)', re.I)
TARGET_FIELD = re.compile(r'^###\s*Target\s*$(.*?)(?=^###\s|\Z)', re.I | re.M | re.S)


# ---- what an item is about (no network; tests/test_ww1_notify.py) ----

def catalogue_numbers(text):
    """Every number in 'catalogue 7330, 7334' or 'cat. 10799-10814', ranges written out."""
    out = set()
    for run in CAT.findall(text or ''):
        for lo, hi in re.findall(r'(\d+)(?:\s*(?:to|[-\u2013])\s*#?(\d+))?', run):
            lo, hi = int(lo), int(hi or lo)
            out.update(range(lo, hi + 1) if lo <= hi <= lo + 500 else (lo, hi))
    return out


def ww1_entries(entries):
    """{catalogue id: his page or None} for the entries that are his or dated 1914-1918."""
    out = {}
    for e in entries:
        urls = [m.group(0) for l in e.get('links') or [] for m in [MESSAGE.search(str(l.get('href') or ''))] if m]
        if 'ww1' in e or urls or e.get('year') in YEARS:
            out[e['id']] = urls[0] if urls else None
    return out


def reports_a_result(item):
    """A pull request or issue that may carry a result: not a claim, not notes of a failed attempt, not George's own."""
    names = {l['name'] for l in item.get('labels') or []}
    return ('claim' not in names and (item.get('user') or {}).get('login') != LOGIN
            and not re.match(r'\s*(working on|attempt)\b', item.get('title') or '', re.I))


def match(item, files, ww1):
    """What ties an item to World War I: {'pages', 'folders', 'catalogue'}; all empty when nothing does."""
    title, body = item.get('title') or '', item.get('body') or ''
    field = ' '.join(TARGET_FIELD.findall(body))
    ids = sorted(n for n in catalogue_numbers(title + '\n' + field) if n in ww1)
    pages = {'https://www.ww1ciphers.com/' + s.lower() for s in MESSAGE.findall(title + '\n' + body)}
    pages |= {ww1[n] for n in ids if ww1[n]}
    folders = {m.group(1) for f in files for m in [FOLDER.match(f)] if m}
    return {'pages': sorted(pages), 'folders': sorted(folders), 'catalogue': ids}


def stage(item):
    """'submitted', 'accepted', or None for something closed without being accepted."""
    if item.get('state') == 'open':
        return 'submitted'
    if 'pull_request' in item:
        return 'accepted' if item['pull_request'].get('merged_at') else None
    return 'accepted' if item.get('state_reason') == 'completed' else None


# ---- the notice ----

def capped(items, n=15):
    return items[:n] + ([f'and {len(items) - n} more'] if len(items) > n else [])


def folder_line(folder, prof, names, has_page):
    out = (prof or {}).get('outcome') or {}
    bits = [f'targets/{folder}']
    if out.get('class'):
        share = out.get('fraction_read')
        bits.append(str(out['class']) + (f' ({share:.1%} of the text)' if isinstance(share, (int, float)) else ''))
    if out.get('method'):
        bits.append(str(out['method']))
    who = dict.fromkeys(names.get(c.get('who'), c.get('who')) for c in out.get('credits') or [] if c.get('role') in
                        ('solution', 'new cipher with solution', 'key corrected', 'identification'))
    who = [w for w in who if w]
    if who:
        bits.append('credit: ' + ', '.join(who))
    if has_page:
        bits.append(f'write-up: {SITE}{folder}.html')
    return ' · '.join(bits)


def notice(kind, item, found, describe=lambda f: f'targets/{f}'):
    is_pr = 'pull_request' in item
    author = (item.get('user') or {}).get('login') or 'unknown'
    if kind == 'submitted':
        head = (f'A World War I {"pull request" if is_pr else "report"} was sent by {author}. '
                'It has NOT been reviewed yet; a second notice follows ' + ('if it is merged.' if is_pr else 'when it is closed.'))
    elif is_pr:
        head = (f'This World War I pull request by {author} was reviewed and merged. '
                'What is recorded for it on main is below, for your site and the credit there.')
    else:
        head = (f'This World War I report by {author} was reviewed and closed. '
                'Closing it does not mean the solution was accepted: the last comments say what was, if anything.')
    out = [f'https://github.com/{REPO}/{"pull" if is_pr else "issues"}/{item["number"]}', head]
    out += [f'- On ww1ciphers.com: {p}' for p in capped(found['pages'])]
    out += [f'- {describe(f) if not f.startswith("and ") else f}' for f in capped(found['folders'])]
    if found['catalogue']:
        out.append('- Catalogue: ' + ', '.join(
            f'{n} ({SITE}solve/{n}.html)' if isinstance(n, int) else n for n in capped(found['catalogue'])))
    if not found['pages']:
        out.append('- No ww1ciphers.com page was given. If you know one for this message, please reply with it.')
    return '\n'.join(out) + '\n'


def compose(notices, sender):
    """One message for a run: [(kind, text)], what was accepted first."""
    done, new = ([t for k, t in notices if k == kind] for kind in ('accepted', 'submitted'))
    msg = EmailMessage()
    msg['From'], msg['To'] = sender, TO
    msg['Subject'] = 'World War I ciphers on cyphersolver: ' + ', '.join(
        f'{len(x)} {word}' for x, word in ((done, 'merged or closed'), (new, 'new, not reviewed')) if x)
    msg.set_content('\n\n'.join(done + new) + '\n\n-- \nSent automatically by cyphersolver.com. Reply to reach Daniel Bourdeau.\n')
    return msg


def send(msg, user, password):
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, timeout=60) as s:
        s.login(user, password)
        s.send_message(msg)


# ---- GitHub ----

def api(path, data=None):
    req = urllib.request.Request('https://api.github.com' + path, data=None if data is None else json.dumps(data).encode(),
                                 headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'ww1-notify'})
    if os.environ.get('GH_TOKEN'):
        req.add_header('Authorization', 'Bearer ' + os.environ['GH_TOKEN'])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def pages_of(path, most=10):
    sep = '&' if '?' in path else '?'
    for n in range(1, most + 1):
        got = api(f'{path}{sep}per_page=100&page={n}')
        yield from got
        if len(got) < 100:
            return


def tracked(path):
    r = subprocess.run(['git', 'ls-tree', 'HEAD', '--', path], cwd=ROOT, capture_output=True, text=True)
    return bool(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--hours', type=float, default=24, help='look at what changed in the last N hours')
    ap.add_argument('--dry-run', action='store_true', help='print the notices, send nothing')
    ap.add_argument('--only', type=int, nargs='*', help='only these numbers')
    a = ap.parse_args()
    user, password = os.environ.get('WW1_MAIL_USER'), os.environ.get('WW1_MAIL_PASSWORD')
    if not a.dry_run and not (user and password):
        print('WW1_MAIL_USER and WW1_MAIL_PASSWORD are not set: nothing sent, nothing labelled', file=sys.stderr)
        return 1

    ww1 = ww1_entries(json.loads((ROOT / 'catalogue.json').read_text(encoding='utf-8'))['entries'])
    names = {c['id']: c['name'] for c in json.loads((ROOT / 'contributors.json').read_text(encoding='utf-8'))['contributors']}

    def describe(folder):
        p = ROOT / 'targets' / folder / 'profile.json'
        prof = json.loads(p.read_text(encoding='utf-8')) if p.is_file() else None
        return folder_line(folder, prof, names, tracked(f'docs/{folder}.html'))

    since = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=a.hours)).strftime('%Y-%m-%dT%H:%M:%SZ')
    items = ([api(f'/repos/{REPO}/issues/{n}') for n in a.only] if a.only else
             pages_of(f'/repos/{REPO}/issues?state=all&sort=updated&direction=desc&since={since}'))
    failed, ready = 0, []             # ready: (number, kind, text)
    for item in items:
        num, kind = item['number'], stage(item)
        labels = {l['name'] for l in item.get('labels') or []}
        by_hand = LABEL in labels
        if not kind or SENT.format(kind) in labels or not (by_hand or reports_a_result(item)):
            continue
        try:
            files = [f['filename'] for f in pages_of(f'/repos/{REPO}/pulls/{num}/files', 30)] if 'pull_request' in item else []
            found = match(item, files, ww1)
            if not (by_hand or any(found.values())):
                continue
            seen = '' if a.dry_run else '\n'.join(c.get('body') or '' for c in pages_of(f'/repos/{REPO}/issues/{num}/comments'))
            if MARK.format(kind) in seen:
                continue
            text = notice(kind, item, found, describe if kind == 'accepted' else lambda f: f'targets/{f}')
            if a.dry_run:
                print(f'--- #{num} {kind}\n{text}')
            ready.append((num, kind, text))
        except urllib.error.HTTPError as e:      # one item must not stop the rest; the next hour tries it again
            print(f'#{num}: {e}', file=sys.stderr); failed += 1
            if e.code in (403, 429):
                break
    if ready and not a.dry_run:
        send(compose([(kind, text) for _, kind, text in ready], user), user, password)   # if this fails nothing is labelled
        for num, kind, _ in ready:
            try:
                api(f'/repos/{REPO}/issues/{num}/labels', {'labels': [LABEL, SENT.format(kind)]})
                print(f'#{num}: {kind} notice sent')
            except urllib.error.HTTPError as e:
                print(f'#{num}: sent but not labelled, so it will be sent again: {e}', file=sys.stderr); failed += 1
    print(f'{len(ready)} notice(s){" (dry run)" if a.dry_run else ""}, {failed} failure(s)')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
