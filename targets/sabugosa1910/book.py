"""Decode the four telegrams with the printed code book (joaocpst-code, issue #3315).
    python book.py            print the groups with page, row and entry
    python book.py --check    the same, and exit 1 if book_values.tsv breaks the rule
Rule: label = group // 100, row = group % 100, n = (label + 121) % 236 + 1,
    page = n if n <= 214, else n + 2 (pages 215-216 of the book hold no entries)
Book: Diccionario Cryptographico (Lisbon, 1890), https://books.google.com/books?id=zNuWr_gIfCoC
1738 and 3667 (m0012-13) give Malaquias and Parallelogrammo, which make no sense; they stay open."""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent


def rule(group):
    label, row = divmod(int(group), 100)
    n = (label + 121) % 236 + 1
    return (n if n <= 214 else n + 2), row


BOOK = {r['group']: r for r in csv.DictReader(open(HERE / 'book_values.tsv', encoding='utf-8'), delimiter='\t')}
bad = [g for g, r in BOOK.items() if rule(g) != (int(r['page']), int(r['row']))]
total = done = 0
for doc in ('m0010', 'm0012', 'm0014', 'm0016'):
    text = [l for l in (HERE / f'{doc}_transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
    groups = [t.strip('?') for t in ' '.join(text).split() if t.strip('?').isdigit()]
    for g in groups:
        print(doc, g, '%d.%02d' % rule(g), BOOK[g]['entry'] if g in BOOK else '[open]')
    k = sum(g in BOOK for g in groups)
    print(f'{doc}: {k} of {len(groups)} groups')
    total, done = total + len(groups), done + k
print(f'{done} of {total} groups have a word; {len(BOOK)} different groups; rule broken: {bad or "never"}')
if '--check' in sys.argv:
    sys.exit(bool(bad))
