"""Decode both telegrams with the printed code book (joaocpst-code, issue #3314).
    python book.py            print the groups with page, row and entry
    python book.py --check    the same, and exit 1 if a group has no entry or book_values.tsv breaks the rule
Rule: label = group // 100, row = group % 100. The label is always 1 more than a multiple of 3.
    n = (358 - label) // 3 if label <= 355, else (label + 2) // 3
    page = n if n <= 214, else n + 2 (pages 215-216 of the book hold no entries)
Book: Diccionario Cryptographico (Lisbon, 1890), https://books.google.com/books?id=zNuWr_gIfCoC"""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent


def rule(group):
    label, row = divmod(group, 100)
    assert label % 3 == 1, group
    n = (358 - label) // 3 if label <= 355 else (label + 2) // 3
    return (n if n <= 214 else n + 2), row


BOOK = {int(r['group']): r for r in csv.DictReader(open(HERE / 'book_values.tsv', encoding='utf-8'), delimiter='\t')}
bad = [g for g, r in BOOK.items() if rule(g) != (int(r['page']), int(r['row']))]
total = done = 0
for doc in ('m0001', 'm0003'):
    text = [l for l in (HERE / f'{doc}_transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
    for t in ' '.join(text).split():
        if not t.isdigit():
            continue
        g = int(t)
        total += 1
        done += g in BOOK
        print(doc, t, '%d.%02d' % rule(g), BOOK[g]['entry'] if g in BOOK else '?')
print(f'{done} of {total} groups have an entry; {len(BOOK)} different groups; rule broken: {bad or "never"}')
if '--check' in sys.argv:
    sys.exit(bool(bad) or done != total)
