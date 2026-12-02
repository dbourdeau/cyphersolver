"""Arkivportalen (Norway: Nasjonalarkivet, the regional state archives, IKA and private archives).

Route found 30 Nov 2026: the Angular front end calls a public JSON search, which answers curl with no session:
    https://www.arkivportalen.no/api/search?text=<term>&from=<n>&size=<<=100>
It returns Elasticsearch hits for archive units at every level (ARKIV, SERIE, STYKKE, MAPPE, ...), with path, name,
contents, period, digitizedDocumentsCount and the holding institution. Record page: /entity/<urn>.
"""
import urllib.parse

from .base import Fetcher, log

SOURCE = 'arkivportalen'
API = 'https://www.arkivportalen.no/api/search?text={q}&from={f}&size={s}'
PAGE = 100


def _row(src, term):
    period = src.get('period') or {}
    parents = src.get('parents') or []
    parent_names = ' > '.join(p.get('name', '') for p in parents if isinstance(p, dict) and p.get('name'))
    creator = (src.get('creator') or src.get('inheritedCreator') or {}).get('name')
    return {
        'source': SOURCE,
        'id': src['urn'],
        'url': f"https://www.arkivportalen.no/entity/{src['urn']}",
        'title': src.get('name'),
        'desc': ' | '.join(x for x in [src.get('contents'), parent_names and f'in: {parent_names}',
                                        creator and f'creator: {creator}'] if x),
        'path': src.get('path'),
        'institution': (src.get('institute') or {}).get('name'),
        'year_from': period.get('startYear'),
        'year_to': period.get('endYear'),
        'date': ' - '.join(str(x) for x in [period.get('start'), period.get('end')] if x) or None,
        'digitized': src.get('digitizedDocumentsCount'),
        'level': (src.get('unitType') or {}).get('name'),
        'restricted': src.get('restricted'),
        'parent_ids': [p['id'] for p in parents if isinstance(p, dict) and p.get('id')],
        'term': term,
    }


ENTITY = 'https://www.arkivportalen.no/api/entity/{id}'


def enrich(row, fetcher):
    """Undated unit: take the period of its nearest dated parent (parents are listed nearest first).

    Most undated files are folders whose box or series carries the dates; without this a 1990s Home Guard
    "crypto security" folder looks undated and reaches triage (lesson of 30 Nov 2026)."""
    if row.get('year_from') or row.get('year_to'):
        return row
    for pid in row.get('parent_ids', []):
        e = fetcher.get_json(ENTITY.format(id=pid))
        per = e.get('period') or {}
        if per.get('startYear') or per.get('endYear'):
            row['year_from'], row['year_to'] = per.get('startYear'), per.get('endYear')
            row['dates_from'] = f"parent {e.get('identifier')} {e.get('name', '')[:60]}"
            break
    return row


def harvest(terms, fetcher=None, max_per_term=2000):
    """Yield hit rows for every term, paging to the end (or max_per_term)."""
    f = fetcher or Fetcher(SOURCE, delay=2.0)
    for term in terms:
        start, total = 0, None
        while total is None or start < min(total, max_per_term):
            d = f.get_json(API.format(q=urllib.parse.quote(term), f=start, s=PAGE))
            total = d['hits']['total']['value']
            hits = d['hits']['hits']
            if not hits:
                break
            for h in hits:
                yield _row(h['_source'], term)
            start += PAGE
        log(f'{SOURCE}: {term!r} total {total}, read {min(start, total or 0)}')


def counts(terms, fetcher=None):
    f = fetcher or Fetcher(SOURCE, delay=2.0)
    out = {}
    for t in terms:
        d = f.get_json(API.format(q=urllib.parse.quote(t), f=0, s=1))
        out[t] = d['hits']['total']['value']
    return out
