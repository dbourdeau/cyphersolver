"""BnF Archives et manuscrits (archivesetmanuscrits.bnf.fr), Oriental fonds: Arabe, Persan, Turc and their supplements.

Route (research/sweep_2026-11-15_arabic/part_C.md, retested 30 Nov 2026): a cookie from the home page, then
    POST /resultatRechercheSimple.html  TEXTE_LIBRE_INPUT=<term>&DOC_NUMERISE_INPUT_RADIO=all_docs
and pages with GET /resultatRechercheSimple.html?nbResultParPage=100&pageEnCours=<n> in the same cookie session.
Each hit gives the fonds breadcrumb (h2), the shelfmark + title, a Gallica flag and the notice `./ark:/12148/cc...`.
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


def harvest(terms, fetcher=None, max_per_term=500):
    f = fetcher or Fetcher(SOURCE, delay=2.5)
    s = Session(f)
    for term in terms:
        page, seen = 1, 0
        while True:
            html = s.search(term, page)
            m = re.search(r'(\d[\d\s]*)\s*r[ée]sultats?', html)
            total = int(m.group(1).replace(' ', '')) if m else 0
            hits = list(HIT.finditer(html.split('class="listeTypeItem"', 1)[-1]))
            for h in hits:
                a = re.search(r'href="\./(ark:/12148/[^"]+)"[^>]*>(.*?)</a>', h.group('body'), re.S)
                if not a:
                    continue
                ark, label = a.group(1), _clean(a.group(2))
                crumb = _clean(h.group('crumb'))
                row = {'source': SOURCE, 'id': ark, 'url': BASE + ark, 'title': label, 'desc': f'fonds: {crumb}',
                       'path': label.split(' . ')[0].strip(), 'institution': 'BnF, Département des Manuscrits',
                       'year_from': None, 'year_to': None, 'date': None,
                       'digitized': 1 if 'pictoGallica' in h.group('body') else 0, 'level': 'notice', 'term': term}
                if not ORIENTAL.search('>' + crumb.split('>')[1] if '>' in crumb else '>' + crumb):
                    row['rule_drop'] = f'outside the Oriental fonds ({crumb[:60]})'
                elif 'Index Vajda' in crumb:
                    row['rule_drop'] = 'a page of the Vajda index (lists many manuscripts; their own notices are separate hits)'
                yield row
                seen += 1
            if not hits or seen >= min(total, max_per_term) or page * 100 >= total:
                break
            page += 1
        log(f'{SOURCE}: {term!r} total {total}, read {seen}')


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
