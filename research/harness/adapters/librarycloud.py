"""Harvard LibraryCloud (HOLLIS catalogue as MODS JSON): Houghton Library and Harvard manuscripts.

Route found 30 Nov 2026: `https://api.lib.harvard.edu/v2/items.json?q=<term>&<filter>&limit=<=250&start=<n>` answers
with a browser User-Agent (Python's default UA gets 403; earlier sweeps found every Harvard host 403). Filters used:
`repository=Houghton%20Library` (Houghton) and `isManuscript=true` (manuscripts anywhere at Harvard). Record link:
the HOLLIS URL in relatedItem (id.lib.harvard.edu/alma/<id>/catalog). Digitised items carry a location url with
@access "raw object" (NRS/IIIF).
"""
import urllib.parse

from .base import Fetcher, log

SOURCE = 'librarycloud'
DIGITIZED_RELIABLE = False   # EAD components carry no raw-object url even when the folder is scanned
API = 'https://api.lib.harvard.edu/v2/items.json?q={q}&{flt}&limit={s}&start={f}'
FILTERS = ['repository=Houghton%20Library', 'isManuscript=true']
PAGE = 100


def _as_list(x):
    return x if isinstance(x, list) else [] if x is None else [x]


def _text(x):
    """Plain text of a MODS value: a string, {"#text": ...}, or lists of either, at any depth."""
    if isinstance(x, str):
        return x
    if isinstance(x, (int, float)):
        return str(x)
    if isinstance(x, dict):
        return _text(x.get('#text'))
    if isinstance(x, list):
        return ' '.join(t for t in (_text(i) for i in x) if t)
    return ''


def _merge(x):
    """MODS elements come as a dict or a list of dicts; merge a list into one dict of lists."""
    if isinstance(x, dict) or x is None:
        return x or {}
    out = {}
    for d in x:
        if isinstance(d, dict):
            for k, v in d.items():
                out.setdefault(k, []).extend(_as_list(v))
    return out


def _year(oi):
    oi = _merge(oi)
    for k in ('dateCreated', 'dateIssued', 'copyrightDate'):
        for v in _as_list((oi or {}).get(k)):
            if isinstance(v, dict) and v.get('@encoding') == 'marc':
                t = ''.join(ch for ch in v.get('#text', '') if ch.isdigit())
                if len(t) >= 4:
                    return int(t[:4]), (int(t[4:8]) if len(t) >= 8 else None)
    for k in ('dateCreated', 'dateIssued'):
        t = ''.join(ch for ch in _text((oi or {}).get(k))[:12] if ch.isdigit())
        if len(t) >= 4:
            return int(t[:4]), None
    return None, None


def _row(m, term):
    rid = _text((m.get('recordInfo') or {}).get('recordIdentifier'))
    t = _as_list(m.get('titleInfo'))
    title = ' '.join(filter(None, [_text(t[0].get('title')) if t else '', _text(t[0].get('subTitle')) if t else '']))
    names = '; '.join(_text(n.get('namePart')) for n in _as_list(m.get('name')) if isinstance(n, dict))
    notes = ' '.join(_text(n) for n in _as_list(m.get('note')))
    abstract = _text(m.get('abstract'))
    subj = '; '.join(_text(s.get('topic')) for s in _as_list(m.get('subject')) if isinstance(s, dict) and s.get('topic'))
    pd = _merge(m.get('physicalDescription'))
    form = ' '.join(_text(f) for f in _as_list(pd.get('form'))).lower()
    shelf, raw = [], 0
    for loc in _as_list(m.get('location')):
        if not isinstance(loc, dict):
            continue
        if loc.get('shelfLocator'):
            shelf.append(_text(loc['shelfLocator']))
        for u in _as_list(loc.get('url')):
            if isinstance(u, dict) and u.get('@access') == 'raw object':
                raw += 1
    y0, y1 = _year(m.get('originInfo'))
    rel = [_text((r.get('location') or {}).get('url')) for r in _as_list(m.get('relatedItem')) if isinstance(r, dict)]
    url = next((u for u in rel if 'id.lib.harvard.edu' in u), f'https://id.lib.harvard.edu/alma/{rid}/catalog')
    row = {
        'source': SOURCE, 'id': rid, 'url': url, 'title': title or '(untitled)',
        'desc': ' | '.join(x for x in [names and f'names: {names}', abstract, notes[:600], subj and f'subjects: {subj}',
                                        _text(pd.get('extent')) and f'extent: {_text(pd.get("extent"))}'] if x),
        'path': '; '.join(shelf) or None, 'institution': 'Houghton Library / Harvard',
        'year_from': y0, 'year_to': y1, 'date': _text(_merge(m.get('originInfo')).get('dateCreated')) or
        _text(_merge(m.get('originInfo')).get('dateIssued')) or None,
        'digitized': raw, 'level': form or _text(m.get('typeOfResource')), 'term': term,
    }
    # rules settled by the metadata (funnel.py honours rule_drop before any model sees the row)
    if 'print' in form and 'manuscript' not in form:
        row['rule_drop'] = 'printed item (physicalDescription.form = print)'
    return row


def harvest(terms, fetcher=None, max_per_term=1000):
    f = fetcher or Fetcher(SOURCE, delay=2.0)
    for term in terms:
        for flt in FILTERS:
            start, total = 0, None
            while total is None or start < min(total, max_per_term):
                d = f.get_json(API.format(q=urllib.parse.quote(term), flt=flt, s=PAGE, f=start))
                total = int(d['pagination']['numFound'])
                mods = _as_list((d.get('items') or {}).get('mods'))
                if not mods:
                    break
                for m in mods:
                    yield _row(m, term)
                start += PAGE
            log(f'{SOURCE}: {term!r} [{flt}] total {total}')


def counts(terms, fetcher=None):
    f = fetcher or Fetcher(SOURCE, delay=2.0)
    out = {}
    for t in terms:
        n = 0
        for flt in FILTERS:
            d = f.get_json(API.format(q=urllib.parse.quote(t), flt=flt, s=1, f=0))
            n += int(d['pagination']['numFound'])
        out[t] = n
    return out
