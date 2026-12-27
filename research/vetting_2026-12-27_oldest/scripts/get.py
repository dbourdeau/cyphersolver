"""One polite request under the honest name: robots.txt is read first and obeyed; any refusal is printed and nothing is retried.

    python get.py <url> <file>
"""
import sys, urllib.parse, urllib.request, urllib.error, urllib.robotparser
UA = 'ClaudeBot/1.0'


def raw(url, t=50):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=t)


def allowed(url):
    p = urllib.parse.urlsplit(url)
    rp = urllib.robotparser.RobotFileParser()
    try:
        txt = raw(f'{p.scheme}://{p.netloc}/robots.txt', 20).read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code in (400, 404, 410), f'robots.txt HTTP {e.code}'
    except Exception as e:
        return False, f'robots.txt: {e}'
    if '<html' in txt[:500].lower():
        return True, 'no robots.txt (html page)'
    rp.parse(txt.splitlines())
    return rp.can_fetch(UA, url), 'robots.txt read'


if __name__ == '__main__':
    url, out = sys.argv[1:3]
    ok, why = allowed(url)
    if not ok:
        sys.exit(f'NOT FETCHED {url}: {why}')
    try:
        r = raw(url); b = r.read()
    except Exception as e:
        sys.exit(f'REFUSED {url}: {e}')
    open(out, 'wb').write(b)
    print('OK', r.status, len(b), r.headers.get('Content-Type'), why, url)
