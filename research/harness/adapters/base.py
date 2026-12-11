"""Shared plumbing for harvest adapters (research/harness/PLAN.md, stage 1).

An adapter turns a sweep card's search terms into hit rows. It never decides anything about a hit: triage does that.

    from adapters.base import Fetcher, Blocked
    f = Fetcher('arkivportalen', delay=2.5)
    text = f.get(url)          # cached on disk, rate-limited, raises Blocked on a bot wall / 403 / 429

Rules from research/SWEEP.md: one request every 2-3 s per host, stop at the first 403 or 429, never get round a bot
check. A Blocked host goes to the Chrome lane (a person clears the check), not to a retry loop.

Hit row fields (every adapter emits these; unknown values are None):
    source, id, url, title, desc, path, institution, year_from, year_to, date, digitized (int pages or None),
    level (fonds / series / file / item ...), term
"""
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
CACHE_ROOT = os.environ.get('HARNESS_CACHE') or os.path.join(
    os.environ.get('TEMP', '/tmp'), 'cyphersolver_harness_cache')
WALL_MARKS = ('just a moment', 'captcha', 'verify you are human', 'incapsula', 'anubis', 'cf-challenge',
              'firewall captcha', 'access denied')


class Blocked(Exception):
    """The host refused us (403/429) or served a bot check. Record it; do not retry around it."""


class Fetcher:
    def __init__(self, host_label, delay=2.5, cap=300, headers=None):
        self.label = host_label
        self.delay = delay
        self.cap = cap                      # live requests per run (SWEEP.md: about 300 per host)
        self.live = 0
        self.last = 0.0
        self.headers = {'User-Agent': UA, **(headers or {})}
        self.dir = os.path.join(CACHE_ROOT, host_label)
        os.makedirs(self.dir, exist_ok=True)

    def _path(self, url):
        return os.path.join(self.dir, hashlib.sha1(url.encode()).hexdigest() + '.cache')

    def get(self, url, cached=True):
        p = self._path(url)
        if cached and os.path.exists(p):
            with open(p, encoding='utf-8') as fh:
                return fh.read()
        if self.live >= self.cap:
            raise Blocked(f'{self.label}: request cap {self.cap} reached this run')
        wait = self.delay - (time.time() - self.last)
        if wait > 0:
            time.sleep(wait)
        self.last = time.time()
        self.live += 1
        req = urllib.request.Request(url, headers=self.headers)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                text = r.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                raise Blocked(f'{self.label}: HTTP {e.code} on {url}')
            raise
        low = text[:20000].lower()
        if any(m in low for m in WALL_MARKS) and not text.lstrip().startswith(('{', '[')):
            raise Blocked(f'{self.label}: bot check on {url}')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(text)
        return text

    def get_json(self, url, cached=True):
        return json.loads(self.get(url, cached))


def log(*a):
    print(*a, file=sys.stderr, flush=True)
