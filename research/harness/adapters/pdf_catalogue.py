"""Printed or PDF manuscript catalogues: grep the text of each volume and yield one row per matching catalogue entry.

For catalogues that exist only as PDFs (Witkam's Leiden Inventory, recovered from the Wayback Machine after its
domain lapsed; any other inventory a card names). The card gives the volumes and how entries start:

    "catalogue": {
      "volumes": [{"label": "Witkam, Inventory vol. 1", "url": "https://web.archive.org/web/<ts>id_/<original pdf>"}],
      "entry_start": "^\\s*Or\\.\\s*\\d+",        # regex (multiline) that begins a new entry
      "shelfmark": "Or\\.\\s*\\d+[a-z]?",          # regex for the shelfmark inside the entry head
      "institution": "Leiden University Library",
      "record_url": "https://digitalcollections.universiteitleiden.nl/search/{shelfmark}"   # optional, {shelfmark}
    }

Terms are case-insensitive regular expressions (a card term like "cryptogra" matches "cryptographic"). PDFs are
downloaded once through Fetcher (cache, rate, block check) and their text extracted with PyMuPDF; nothing is
written to the repository.
"""
import hashlib
import os
import re
import urllib.parse

from .base import Blocked, Fetcher, UA, log, CACHE_ROOT

SOURCE = 'pdf_catalogue'
DIGITIZED_RELIABLE = False
CARD = {}          # set by funnel.py through configure(card) before harvest


def configure(card):
    CARD.clear()
    CARD.update(card.get('catalogue') or {})


def _pdf_text(fetcher, url):
    import urllib.request
    import pymupdf as fitz
    d = os.path.join(CACHE_ROOT, SOURCE)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, hashlib.sha1(url.encode()).hexdigest() + '.pdf')
    if not os.path.exists(p):
        import time
        wait = max(fetcher.delay, float(CARD.get('delay', 0))) - (time.time() - fetcher.last)
        if wait > 0:
            time.sleep(wait)
        fetcher.last = time.time()
        fetcher.live += 1
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        try:
            data = urllib.request.urlopen(req, timeout=300).read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                raise Blocked(f'{SOURCE}: HTTP {e.code} on {url}')
            raise
        if not data.startswith(b'%PDF'):
            raise Blocked(f'{SOURCE}: not a PDF at {url} (offline page or bot check?)')
        open(p, 'wb').write(data)
    t = os.path.join(d, os.path.basename(p) + '.txt')
    if not os.path.exists(t):
        doc = fitz.open(p)
        with open(t, 'w', encoding='utf-8') as fh:
            for i, page in enumerate(doc, 1):
                fh.write(f'\n[[page {i}]]\n' + page.get_text())
    return open(t, encoding='utf-8').read()


def _entries(text):
    start = re.compile(CARD['entry_start'], re.M)
    cuts = [m.start() for m in start.finditer(text)] + [len(text)]
    for a, b in zip(cuts, cuts[1:]):
        yield text[a:b]


def harvest(terms, fetcher=None, max_per_term=2000):
    f = fetcher or Fetcher(SOURCE, delay=3.0)
    rx = {t: re.compile(t, re.I) for t in terms}
    shelf = re.compile(CARD['shelfmark'])
    for vol in CARD['volumes']:
        text = _pdf_text(f, vol['url'])
        n = 0
        for entry in _entries(text):
            flat = re.sub(r'\s+', ' ', entry)
            hit = [t for t, r in rx.items() if r.search(flat)]
            if not hit:
                continue
            sm = shelf.search(flat)
            sm = re.sub(r'\s+', ' ', sm.group(0)) if sm else flat[:30]
            page = re.findall(r'\[\[page (\d+)\]\]', entry[:2000])
            ctx = []
            for t in hit:
                for m in rx[t].finditer(flat):
                    ctx.append(flat[max(0, m.start() - 300): m.end() + 300])
                    break
            url = CARD.get('record_url', '').format(shelfmark=urllib.parse.quote(sm)) or vol['url']
            for t in hit:
                yield {'source': SOURCE, 'id': f"{vol['label']}|{sm}", 'url': url,
                       'title': f"{sm}: {flat[len(sm):len(sm) + 160].strip()}",
                       'desc': f"{vol['label']}{', p. ' + page[0] if page else ''} | head: {flat[:400]} | context: "
                               + ' … '.join(ctx)[:1200],
                       'path': sm, 'institution': CARD.get('institution'), 'year_from': None, 'year_to': None,
                       'date': None, 'digitized': None, 'level': 'catalogue entry', 'term': t}
                n += 1
        log(f"{SOURCE}: {vol['label']}: {n} matching entries")


def counts(terms, fetcher=None):
    f = fetcher or Fetcher(SOURCE, delay=3.0)
    out = {t: 0 for t in terms}
    for vol in CARD['volumes']:
        flat = re.sub(r'\s+', ' ', _pdf_text(f, vol['url']))
        for t in terms:
            out[t] += len(re.findall(t, flat, re.I))
    return out
