"""Choose more books for the reading-room shelf from the finished write-ups, and describe them for build.py.

    python -I targets/_bookshelf/auto.py --n 5     # keeps auto_books.json and adds up to 5 newly finished write-ups
    python -I targets/_bookshelf/auto.py --fresh   # chooses 45 again from scratch
    then: python -I targets/_bookshelf/build.py <ids it prints>

A book here is made only from what a published write-up already shows: each figure on docs/<slug>.html (its image,
its caption and its own credit line, word for word), behind a title leaf made from the target's profile.json
(shelfmark, date, the outcome in its outcome.method wording). Nothing is downloaded.

Chosen: targets with a page in docs/_manifest.py PAGES and a profile whose outcome.method says how the text was
obtained (not "not solved" or "not applicable"), with at least three figures that carry a credit. Never: the famous
targets, books already on the shelf, withheld targets (fr3029f134, fr3092), T-S NS J479 (held for its decipherer's
review), and the LJS 51 corpus (held). The choice is spread over the centuries: the most-illustrated targets of
each century in turn.
"""
import argparse, html, json, os, re, sys, zlib
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'docs'))
sys.path.insert(0, HERE)
import _manifest  # noqa: E402
import _methods  # noqa: E402
from _check_writeup import FAMOUS  # noqa: E402
from books import SOLVED, UNSOLVED  # noqa: E402

NEVER = {'fr3029f134', 'fr3092', 'tsnsj479', 'qaysarani1350', 'ljs51corpus', 'vindob11016'}
COVERS = ['#5e1b1b', '#4f3b26', '#2c4630', '#4a2c1a', '#2f3f52', '#3b2a45', '#6b2d1f', '#24504f', '#5a3524',
          '#3f3a22', '#702a2a', '#2d3b2c', '#4b3324', '#33304a']
VELLUM = ['#dccaa0', '#e2d3ae', '#d6c39a']


def text(s):
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def figures(slug):
    p = os.path.join(ROOT, 'docs', slug + '.html')
    if not os.path.exists(p):
        return []
    page = open(p, encoding='utf8').read()
    out, seen = [], set()
    for m in re.finditer(r'<figure\b([^>]*)>(.*?)</figure>', page, re.S):
        attrs, body = m.group(1), m.group(2)
        if 'party' in attrs or 'portrait' in attrs:
            continue
        img = re.search(r'<img[^>]*\bsrc="([^"]+)"', body)
        if not img:
            continue
        src = img.group(1)
        if '/' in src or src.startswith('portrait_') or not re.search(r'\.(jpe?g|png)$', src, re.I) or src in seen:
            continue
        if not os.path.exists(os.path.join(ROOT, 'docs', src)):
            continue
        cr = re.search(r'class="credit"[^>]*>(.*?)</', body, re.S)
        credit = text(cr.group(1)) if cr else ''
        credit = re.sub(r'^(Image|Images|Photo|Source)s?:\s*', '', credit)
        if not credit:
            continue
        cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', body, re.S)
        caption = text(re.sub(r'<span class="credit".*?</span>', '', cap.group(1), flags=re.S)) if cap else ''
        caption = caption.replace(credit, '').strip(' .;')
        seen.add(src)
        out.append({'src': src, 'caption': caption, 'credit': credit})
    return out


def century(year):
    m = re.search(r'\d{3,4}', str(year))
    return int(m.group(0)) // 100 + 1 if m else 0


def short_label(caption, i):
    s = re.split(r'(?<=[.:;])\s', caption)[0] if caption else ''
    s = s.rstrip(':;')
    return (s[:70] + '…') if len(s) > 72 else (s or f'Figure {i + 1}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=45, help='books to choose (with an existing list: books to add)')
    ap.add_argument('--fresh', action='store_true', help='choose again from scratch instead of keeping the list')
    a = ap.parse_args()
    have = {b['id'] for b in SOLVED + UNSOLVED} | {b.get('slug') for b in SOLVED}
    cands = []
    for pg in _manifest.PAGES:
        slug = pg['slug']
        if slug in FAMOUS or slug in NEVER or slug in have:
            continue
        prof = os.path.join(ROOT, 'targets', slug, 'profile.json')
        if not os.path.exists(prof):
            continue
        pr = json.load(open(prof, encoding='utf8'))
        oc = pr.get('outcome') or {}
        method = oc.get('method')
        if method not in _methods.LABEL or method in (_methods.NOT, _methods.NA):
            continue
        figs = figures(slug)
        if len(figs) < 3:
            continue
        docs = pr.get('documents') or []
        def mark(sm):                                   # the shelfmark itself: no viewer, canvas or image numbers
            sm = re.split(r'\s*[;(]|,?\s+(?:via|Gallica|images?|canvas(?:es)?|views?)', sm)[0]
            return sm.strip(' ,.')
        marks = list(dict.fromkeys(mark(d['shelfmark']) for d in docs if d.get('shelfmark')))
        shelf = '; '.join(marks[:2]) + ('; …' if len(marks) > 2 else '') if marks else 'unknown'
        cls = oc.get('class', '')
        if cls == 'not read':
            continue                                    # a key without a reading: not a book to read yet
        label = _methods.LABEL[method]
        outcome = label[:1].upper() + label[1:] + (' · deciphered in part' if cls == 'read in part' else '')
        year = text(str(pg.get('year', '')))
        cands.append(dict(slug=slug, year=year, c=century(year), place=text(pg.get('place', '')).replace(' → ', ' to '),
                          title=text(pg.get('title') or pg.get('label') or slug), label=text(pg.get('label') or slug),
                          shelf=shelf, outcome=outcome, figs=figs))
    # keep the books already on the shelf (still eligible), refreshed from their pages; add new ones up to --n more
    out = os.path.join(HERE, 'auto_books.json')
    kept_ids = [] if a.fresh or not os.path.exists(out) else [b['id'] for b in json.load(open(out, encoding='utf8'))]
    kept = [c for c in cands if c['slug'] in kept_ids]
    cands = [c for c in cands if c['slug'] not in kept_ids]
    by = defaultdict(list)
    for c in cands:
        by[c['c']].append(c)
    for v in by.values():
        v.sort(key=lambda c: (-min(len(c['figs']), 10), c['slug']))
    chosen, round_ = list(kept), 0
    target = len(kept) + a.n if kept_ids else a.n
    while len(chosen) < target and any(by.values()):
        for cen in sorted(by):
            if by[cen] and len(chosen) < target:
                chosen.append(by[cen].pop(0))
    books = []
    for c in sorted(chosen, key=lambda c: (c['c'], c['slug'])):
        h = zlib.crc32(c['slug'].encode())
        vellum = c['c'] and c['c'] <= 15 and h % 3 == 0
        figs = c['figs'][:12]
        books.append(dict(
            id=c['slug'], slug=c['slug'], title=c['title'], shortTitle=c['label'][:40], date=str(c['year']),
            place=c['place'] or 'unknown', shelf=c['shelf'], outcome=c['outcome'],
            cover=dict(style='vellum', color=VELLUM[h % 3], gilt=False) if vellum else
                  dict(style='leather', color=COVERS[h % len(COVERS)], gilt=True),
            paper='vellum' if vellum else 'paper', heightMm=260 + h % 70,
            credit='; '.join(dict.fromkeys(f['credit'].rstrip('. ') for f in figs))[:300],
            pages=[dict(path='docs/' + f['src'], label=short_label(f['caption'], i), credit=f['credit'],
                        opts={'caption': f['caption'][:600]}) for i, f in enumerate(figs)],
            century=c['c']))
    json.dump(books, open(os.path.join(HERE, 'auto_books.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    cnt = defaultdict(int)
    for b in books:
        cnt[b['century']] += 1
    added = [b['id'] for b in books if b['id'] not in kept_ids]
    print(len(cands) + len(kept), 'candidates;', len(books), 'books; by century', dict(sorted(cnt.items())))
    if kept_ids: print('kept', len(kept), '; dropped', sorted(set(kept_ids) - {b['id'] for b in books}), '; added', added)
    print('next: python -I targets/_bookshelf/build.py', ' '.join(added) or '--index')


if __name__ == '__main__':
    main()
