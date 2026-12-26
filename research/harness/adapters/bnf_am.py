"""BnF Archives et manuscrits (archivesetmanuscrits.bnf.fr), Oriental fonds: Arabe, Persan, Turc and their supplements.

Route (research/sweep_2026-11-15_arabic/part_C.md, retested 30 Nov 2026): a cookie from the home page, then
    POST /resultatRechercheSimple.html  TEXTE_LIBRE_INPUT=<term>&DOC_NUMERISE_INPUT_RADIO=all_docs
and pages with GET /resultatRechercheSimple.html?nbResultParPage=100&pageEnCours=<n> in the same cookie session.
Each hit gives the fonds breadcrumb (h2), the shelfmark + title, a Gallica flag and the notice `./ark:/12148/cc...`.
Neighbouring hits of one volume or finding aid share a single h2, and a page holds 100 h2 blocks, not 100 hits, so every link in a
block is read (until 25 Dec 2026 only the first was: "écriture inconnue" gave 136 of 172).
Hits outside the Oriental fonds are dropped in code without fetching the notice; for the rest the notice is fetched
and the text around the matched term becomes the description (notices are long, the term may be anywhere).
"""
import http.cookiejar
import re
import time
import urllib.parse
import urllib.request
from html import unescape

from .base import Blocked, Fetcher, UA, log

SOURCE = 'bnf_am'
BASE = 'https://archivesetmanuscrits.bnf.fr/'
DIGITIZED_RELIABLE = False   # the Gallica flag marks digitised notices, but not every digitised volume carries it
ORIENTAL = re.compile(r'>\s*(Arabe|Persan|Turc|Suppl[ée]ment (persan|turc)|Smith-Lesou[ëe]f)\b', re.I)
HIT = re.compile(r'<h2>(?P<crumb>.*?)</h2>(?P<body>.*?)(?=<h2>|<div class="paginationBam basPaginationBam"|\Z)', re.S)
LINK = re.compile(r'href="\./(ark:/12148/[^"]+)"[^>]*>(.*?)</a>', re.S)


def _clean(s):
    s = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
    return re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


class Session:
    """A cookie session for the POST search; notices go through the shared Fetcher (cache, rate, block check)."""

    def __init__(self, fetcher):
        self.f = fetcher
        self.jar = http.cookiejar.CookieJar()
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))
        self.op.addheaders = [('User-Agent', UA)]
        self._open(BASE)

    def _open(self, url, data=None):
        wait = self.f.delay - (time.time() - self.f.last)
        if wait > 0:
            time.sleep(wait)
        self.f.last = time.time()
        self.f.live += 1
        if self.f.live > self.f.cap:
            raise Blocked(f'{SOURCE}: request cap {self.f.cap} reached')
        try:
            with self.op.open(url, data=data, timeout=90) as r:
                return r.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                raise Blocked(f'{SOURCE}: HTTP {e.code} on {url}')
            raise

    def search(self, term, page):
        if page == 1:
            data = urllib.parse.urlencode({'TEXTE_LIBRE_INPUT': term, 'DOC_NUMERISE_INPUT_RADIO': 'all_docs'}).encode()
            self._open(BASE + 'resultatRechercheSimple.html', data)
        return self._open(BASE + f'resultatRechercheSimple.html?nbResultParPage=100&pageEnCours={page}')


def _context(text, term, width=260):
    stem = re.escape(term.strip('"*').split()[0][:5]) if term.strip('"*') else ''
    pats = [p for p in [stem, r'chiffr', r'crypt', r'secr[eè]t', r'convention', r'mu.amm', r'ta.miy', r'rum[uū]z'] if p]
    out = []
    for p in pats:
        for m in re.finditer(p, text, re.I):
            out.append(text[max(0, m.start() - width): m.end() + width])
            if len(out) >= 3:
                break
        if len(out) >= 3:
            break
    return ' … '.join(out)


def parse_page(html):
    """Every hit on a results page, in order: (ark, label, breadcrumb, 1 if it carries the Gallica flag)."""
    if 'class="listeTypeItem"' not in html:
        return []
    out = []
    for h in HIT.finditer(html.split('class="listeTypeItem"', 1)[1]):
        crumb, body, prev = _clean(h.group('crumb')), h.group('body'), 0
        for a in LINK.finditer(body):
            label = _clean(a.group(2))
            if label:
                # the Gallica button stands before the link of its own hit
                out.append((a.group(1), label, crumb, 1 if 'pictoGallica' in body[prev:a.start()] else 0))
                prev = a.end()
    return out


def harvest(terms, fetcher=None, max_per_term=500):
    f = fetcher or Fetcher(SOURCE, delay=2.5)
    s = Session(f)
    for term in terms:
        page, seen, total = 1, set(), None
        while True:
            html = s.search(term, page)
            if page == 1:
                m = re.search(r'(\d[\d\s]*)\s*r[ée]sultats?', html)
                total = int(re.sub(r'\s', '', m.group(1))) if m else None
            new = 0
            for ark, label, crumb, digitized in parse_page(html):
                if ark in seen:
                    continue
                seen.add(ark)
                new += 1
                row = {'source': SOURCE, 'id': ark, 'url': BASE + ark, 'title': label, 'desc': f'fonds: {crumb}',
                       'path': label.split(' . ')[0].strip(), 'institution': 'BnF, Département des Manuscrits',
                       'year_from': None, 'year_to': None, 'date': None,
                       'digitized': digitized, 'level': 'notice', 'term': term}
                if not ORIENTAL.search('>' + crumb.split('>')[1] if '>' in crumb else '>' + crumb):
                    row['rule_drop'] = f'outside the Oriental fonds ({crumb[:60]})'
                elif 'Index Vajda' in crumb:
                    row['rule_drop'] = 'a page of the Vajda index (lists many manuscripts; their own notices are separate hits)'
                yield row
            # a page holds 100 h2 blocks, so the hit count does not say which page is last: the pager does
            if not new or len(seen) >= max_per_term or f'pageEnCours={page + 1}"' not in html:
                break
            page += 1
        log(f'{SOURCE}: {term!r} total {total}, read {len(seen)} on {page} page(s)')
        if total != len(seen):
            why = f'stopped at max_per_term {max_per_term}' if len(seen) >= max_per_term else 'rows lost, check parse_page()'
            log(f'{SOURCE}: WARNING {term!r}: read {len(seen)} but the site shows {total} ({why})')


def enrich(row, fetcher):
    """Fetch the notice of an Oriental-fonds hit; keep the text around the term and any date."""
    if row.get('rule_drop'):
        return row
    t = _clean(fetcher.get(row['url']))
    # the notice body starts after the last "Réserver" (shelfmark, old shelfmark, title, then the date lines);
    # dates are left to triage to read, since a bare 4-digit number may be a Hijri year
    k = t.find('Informations bibliographiques')
    body = t[k + 29:] if k >= 0 else t
    head = body[body.rfind('Réserver') + 8:] if 'Réserver' in body else body
    row['desc'] = f"{row['desc']} | head: {head[:350]} | context: {_context(body, row.get('term') or (row.get('terms') or [''])[0])}"[:1800]
    return row


def counts(terms, fetcher=None):
    f = fetcher or Fetcher(SOURCE, delay=2.5)
    s = Session(f)
    out = {}
    for t in terms:
        html = s.search(t, 1)
        m = re.search(r'(\d[\d\s]*)\s*r[ée]sultats?', html)
        out[t] = int(m.group(1).replace(' ', '')) if m else 0
    return out
